#!/usr/bin/env python3
"""
sentiment_frequency.py

Generate a sentiment frequency distribution from youtube_growth_tree_upd.json
and save the histogram as sentiment_frequency.png.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable, List

import matplotlib.pyplot as plt
import numpy as np


def extract_sentiments(data: dict) -> List[float]:
    """Flatten all sentiment values from the nested year â†’ video â†’ entries structure."""
    sentiments: List[float] = []

    for year_data in data.values():
        if not isinstance(year_data, dict):
            continue

        for video_entries in year_data.values():
            if not isinstance(video_entries, Iterable):
                continue

            for entry in video_entries:
                if not isinstance(entry, dict):
                    continue
                value = entry.get("sentiment")
                if isinstance(value, (int, float)):
                    sentiments.append(float(value))

    return sentiments


def build_histogram(sentiments: List[float], bin_count: int = 24):
    """Create histogram plot for the sentiment list."""
    if not sentiments:
        raise ValueError("No numeric sentiment values were found in the dataset.")

    sentiments_array = np.clip(np.array(sentiments, dtype=float), -1.0, 1.0)

    fig, ax = plt.subplots(figsize=(9, 4.5), constrained_layout=True)
    counts, bins, patches = ax.hist(
        sentiments_array,
        bins=bin_count,
        range=(-1.0, 1.0),
        color="#6f93ff",
        edgecolor="#1b2d4f",
        alpha=0.85,
    )

    # Color bins by sentiment polarity
    for count, bin_left, patch in zip(counts, bins, patches):
        mid = bin_left + (bins[1] - bins[0]) / 2
        if mid >= 0:
            patch.set_facecolor("#4ad5b8")
        else:
            patch.set_facecolor("#8456d7")

    ax.axvline(0, color="#ffffff", alpha=0.4, linestyle="--", linewidth=1)
    ax.set_title("Sentiment Frequency Distribution", fontsize=14, color="#1b2d4f")
    ax.set_xlabel("Sentiment Score", fontsize=12)
    ax.set_ylabel("Entry Count", fontsize=12)
    ax.grid(axis="y", linestyle=":", linewidth=0.7, alpha=0.5)
    ax.text(
        0.98,
        0.92,
        f"Total entries: {len(sentiments_array):,}",
        transform=ax.transAxes,
        ha="right",
        color="#1b2d4f",
        fontsize=10,
    )

    fig.savefig("sentiment_frequency.png", dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a sentiment frequency histogram from the dataset."
    )
    parser.add_argument(
        "json_path",
        nargs="?",
        type=Path,
        default=Path("youtube_growth_tree_upd.json"),
        help="Path to youtube_growth_tree_upd.json (default: youtube_growth_tree_upd.json)",
    )
    parser.add_argument(
        "--bins",
        type=int,
        default=24,
        help="Number of histogram bins (default: 24)",
    )
    args = parser.parse_args()

    json_path = args.json_path.expanduser()
    if not json_path.is_file():
        parser.error(f"File not found: {json_path}")

    with json_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    sentiments = extract_sentiments(data)
    build_histogram(sentiments, bin_count=args.bins)
    print(f"Histogram saved to sentiment_frequency.png (entries: {len(sentiments):,})")


if __name__ == "__main__":
    main()


