#!/usr/bin/env python3
"""
comment_cluster_frequency.py

Compute sentiment frequency distribution at the level of "comment clusters"
(one top-level comment plus its replies) from youtube_growth_tree_upd.json.

Outputs:
- cluster_sentiment_distribution.csv: bin table with counts and total sizes
- cluster_hist_by_cluster.png: histogram of cluster mean sentiments (by cluster)
- cluster_hist_weighted_by_size.png: histogram weighted by cluster size (comments+replies)
- cluster_details.csv: raw cluster records (video_id, year, cluster_index, size, mean_sentiment)

Heuristic note:
- The dataset lacks explicit parent IDs for replies. We assume replies that
  appear immediately after a comment (within the same video) belong to that
  comment until the next comment appears. Orphan replies (before any comment)
  are grouped into the most recent comment if possible, else treated as
  a single-reply cluster.
"""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Optional, Tuple

import numpy as np
import matplotlib.pyplot as plt


@dataclass
class Cluster:
    year: str
    video_id: str
    index: int  # cluster index per video
    size: int   # comment + replies
    mean_sentiment: float


def iter_clusters(data: Dict) -> Iterator[Cluster]:
    """Yield clusters per video using an adjacency heuristic.

    For each video, we walk entries in order. A 'comment' starts a new cluster.
    Consecutive 'reply' entries are attached to the most recent comment until
    a new 'comment' appears. If a 'reply' appears before any 'comment', it's
    treated as its own single-item cluster.
    """
    for year, videos in data.items():
        if not isinstance(videos, dict):
            continue
        for video_id, entries in videos.items():
            if not isinstance(entries, Iterable):
                continue

            cluster_idx = 0
            current_vals: List[float] = []
            current_size = 0
            have_comment = False

            def flush():
                nonlocal cluster_idx, current_vals, current_size, have_comment
                if current_size > 0 and len(current_vals) > 0:
                    mean_s = float(np.mean(current_vals))
                    yield Cluster(year=str(year), video_id=str(video_id), index=cluster_idx,
                                  size=current_size, mean_sentiment=float(np.clip(mean_s, -1.0, 1.0)))
                    cluster_idx += 1
                # reset
                current_vals = []
                current_size = 0
                have_comment = False

            for entry in entries:
                if not isinstance(entry, dict):
                    continue
                etype = entry.get("type")
                s_raw = entry.get("sentiment")
                s = float(s_raw) if isinstance(s_raw, (int, float)) else None

                if etype == "comment":
                    # finalize previous cluster
                    for c in flush():
                        yield c
                    # start new cluster
                    current_vals = [s] if s is not None else []
                    current_size = 1
                    have_comment = True
                elif etype == "reply":
                    if have_comment:
                        # attach to current cluster
                        if s is not None:
                            current_vals.append(s)
                        current_size += 1
                    else:
                        # Orphan reply: treat as its own cluster
                        for c in flush():
                            yield c
                        current_vals = [s] if s is not None else []
                        current_size = 1
                        have_comment = False
                else:
                    # Unknown type: ignore or start/continue cluster if we had one
                    pass

            # flush remainder
            for c in flush():
                yield c


def build_histogram(values: np.ndarray, weights: Optional[np.ndarray], bins: int = 20,
                    out_path: Optional[Path] = None, title: str = "") -> Tuple[np.ndarray, np.ndarray]:
    counts, edges = np.histogram(values, bins=bins, range=(-1.0, 1.0), weights=weights)
    fig, ax = plt.subplots(figsize=(9, 4.5), constrained_layout=True)
    ax.hist(values, bins=bins, range=(-1.0, 1.0), weights=weights,
            color="#6f93ff", edgecolor="#1b2d4f", alpha=0.88)
    # Recolor: negative vs positive halves
    ax.axvline(0, color="#ffffff", alpha=0.5, linestyle="--", linewidth=1)
    ax.set_title(title or "Cluster Sentiment Frequency", fontsize=14, color="#1b2d4f")
    ax.set_xlabel("Mean Sentiment per Comment Cluster", fontsize=12)
    ax.set_ylabel("Weighted Count" if weights is not None else "Cluster Count", fontsize=12)
    ax.grid(axis="y", linestyle=":", linewidth=0.7, alpha=0.5)
    if out_path is not None:
        fig.savefig(str(out_path), dpi=150)
    plt.close(fig)
    return counts, edges


def write_bin_table(edges: np.ndarray, counts_clusters: np.ndarray, counts_weighted: np.ndarray, out_csv: Path) -> None:
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["bin_left", "bin_right", "cluster_count", "total_comments_plus_replies"])  # weighted by size
        for i in range(len(counts_clusters)):
            w.writerow([
                f"{edges[i]:.4f}", f"{edges[i+1]:.4f}",
                int(counts_clusters[i]), int(counts_weighted[i])
            ])


def main():
    ap = argparse.ArgumentParser(description="Compute comment-cluster sentiment distribution.")
    ap.add_argument("json_path", nargs="?", default="youtube_growth_tree_upd.json",
                    help="Path to youtube_growth_tree_upd.json")
    ap.add_argument("--bins", type=int, default=20, help="Number of bins for histograms")
    args = ap.parse_args()

    src = Path(args.json_path)
    if not src.is_file():
        raise SystemExit(f"File not found: {src}")

    with src.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Build clusters
    clusters: List[Cluster] = list(iter_clusters(data))
    if not clusters:
        raise SystemExit("No clusters could be computed from the dataset.")

    values = np.array([c.mean_sentiment for c in clusters], dtype=float)
    sizes = np.array([c.size for c in clusters], dtype=float)

    # Save raw cluster details
    with open("cluster_details.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "video_id", "cluster_index", "cluster_size", "mean_sentiment"])
        for c in clusters:
            w.writerow([c.year, c.video_id, c.index, c.size, f"{c.mean_sentiment:.6f}"])

    # Histograms
    counts_c, edges = build_histogram(values, None, bins=args.bins, out_path=Path("cluster_hist_by_cluster.png"),
                                      title="Cluster Sentiment Frequency (by Cluster)")
    counts_w, _ = build_histogram(values, sizes, bins=args.bins, out_path=Path("cluster_hist_weighted_by_size.png"),
                                  title="Cluster Sentiment Frequency (weighted by Comments+Replies)")

    # Bin table
    write_bin_table(edges, counts_c, counts_w, Path("cluster_sentiment_distribution.csv"))

    # Quick console summary
    print("Computed comment clusters:")
    print(f"  Total clusters: {len(clusters):,}")
    print(f"  Avg cluster size: {sizes.mean():.2f} (+/- {sizes.std():.2f})")
    print(f"  Mean of mean sentiments: {values.mean():.4f}")
    print(f"  Median of mean sentiments: {np.median(values):.4f}")
    q1, q2, q3 = np.quantile(values, [0.25, 0.5, 0.75])
    print(f"  Quartiles: Q1={q1:.4f}, Q2={q2:.4f}, Q3={q3:.4f}")
    print("Outputs:")
    print("  - cluster_sentiment_distribution.csv")
    print("  - cluster_hist_by_cluster.png")
    print("  - cluster_hist_weighted_by_size.png")
    print("  - cluster_details.csv")


if __name__ == "__main__":
    main()
