# Kindness Tree Visualization — YouTube Kindness Data

## What This Project Is About

This project visualizes kindness-related content on YouTube using an interactive tree metaphor. The idea is simple: what if we could see how kindness spreads on YouTube as a growing tree? Each year of data becomes a branch, comments and replies become leaves, and when a video has overwhelmingly positive sentiment, flowers bloom at the branch tips.

We built this as part of a research collaboration with Prof. Lu Xiao, exploring how people express kindness in YouTube comments and how that engagement pattern changes over time. The visualization went through 8+ iterations before landing on the final version (`visual_8.html`).

---

## The Dataset

### Where the Data Comes From

We collected data from multiple YouTube scrapes focused on kindness-related videos. The raw datasets include:

- `dataset_youtube-kindact-2021_*.json` — Videos tagged with kindness/kind acts from 2021
- `dataset_youtube-kindness-shortvideos_*.json` — Short-form kindness videos
- `dataset_youtube-2024_*.json` — 2024 YouTube video metadata
- `dataset_youtube-comments-2024_*.json` and `dataset_youtube-comments_*.json` — Comment threads
- `dataset_youtube-commentcount_*.json` — Videos sorted by comment counts
- `dataset_grateful_*.json` — Gratitude-themed content

These were merged and processed (see `YT_merging.ipynb` and `Youtube_EDA.ipynb`) into a single structured file: **`youtube_growth_tree_upd.json`** (~49 MB). This is the main data file that powers the visualization.

### Data Structure

The JSON is organized as:

```
{
  "2020": {
    "video_id_1": [
      { "type": "comment", "sentiment": 0.65, "likes": 120, "votes": 5, "comment": "..." },
      { "type": "reply", "sentiment": 0.42, "likes": 3, "votes": 1, "comment": "..." },
      ...
    ],
    "video_id_2": [ ... ]
  },
  "2021": { ... },
  "2023": { ... },
  "2024": { ... }
}
```

Each entry has:
- **type** — either `comment` (top-level) or `reply` (response to a comment)
- **sentiment** — VADER compound score ranging from -1.0 (very negative) to +1.0 (very positive)
- **likes** — number of likes on that comment/reply
- **votes** — vote count (where available)
- **comment** — the actual text content

### Dataset Scale

The dataset covers **4 years** (2020, 2021, 2023, 2024) across hundreds of kindness-related videos, with tens of thousands of comments and replies. Note there's a gap in 2022 — that year simply didn't have enough kindness-tagged content meeting our collection criteria.

---

## What We Found in the Data

### Sentiment Patterns

We ran sentiment frequency analysis across the entire dataset (see `frequenccy_distribution.py` and the generated `sentiment_frequency.png`). Here's what stood out:

- **The data skews heavily positive.** The biggest bin in the histogram is the 0.0–0.1 range (around the neutral-to-slightly-positive mark), which makes sense because a lot of comments are neutral in tone ("nice video", "thanks for sharing") that VADER scores as mildly positive.
- **Strong positivity is common.** There's a solid spread of comments in the 0.4–0.9 range, meaning people regularly leave genuinely positive comments on kindness content.
- **Negativity exists but is much rarer.** The left tail (below -0.5) is small but present. These tend to be sarcastic comments, trolling, or people criticizing the videos.

### Comment Cluster Analysis

We also analyzed "comment clusters" — a top-level comment grouped with all its replies (see `comment_cluster_frequency.py`). This gives a better picture than individual comment-level sentiment because it captures the *conversation* around a comment.

Key findings from `cluster_sentiment_distribution.csv`:
- **Over 54,000 clusters** fall in the 0.0–0.1 neutral-positive range
- Clusters in the 0.3–0.5 range (moderately positive conversations) are very common (~21,000 combined)
- High-sentiment clusters (0.7–1.0) account for about 30,000 clusters — these are the ones that trigger flowers in our visualization
- Negative clusters (below -0.5) total roughly 12,000 — present but clearly a minority

### Year-by-Year Trends

- **2024** has the most data by far (most videos, most comments)
- **2020 and 2021** have smaller but still meaningful datasets, representing early kindness content
- The tree grows visibly thicker and more complex as you move through years, which directly reflects the increase in kindness-related content on YouTube over time

---

## How the Visualization Works

### The Tree Metaphor

Every visual element maps to real data:

| Tree Element | What It Represents |
|---|---|
| **Trunk** | The entire dataset's foundation — its width scales with total content volume (videos + comments + replies + likes) |
| **Year Branches** | One branch per year (2020, 2021, 2023, 2024), thickness proportional to that year's share of data |
| **Sentiment Subbranches** | Each year splits into 3 branches: negative, neutral, and positive sentiment groups |
| **Quartile Subbranches** | Each sentiment group splits into 4 further branches based on engagement quartiles (likes/votes) |
| **Leaves** | Individual comments and replies — color-coded by sentiment |
| **Flowers** | Appear on videos with average sentiment above 0.7 — the stronger the positivity, the more flowers bloom (1–3 per video) |
| **Roots** | Fractal root system scaled by content volume — more data = more visible root structure |

### Leaf Color Legend

| Color | Sentiment Range | Meaning |
|---|---|---|
| Bright Yellow (#FFFF00) | Below -0.5 | Very Negative |
| Light Yellow (#FFFF99) | -0.5 to -0.05 | Negative |
| Light Green (#90EE90) | -0.05 to 0.05 | Neutral |
| Forest Green (#228B22) | 0.05 to 0.5 | Positive |
| Dark Green (#006400) | Above 0.5 | Very Positive |

### Flower System

Flowers only appear on the positive sentiment branches. When a video's average sentiment score exceeds 0.7:
- Sentiment 0.7–0.8 → 1 flower
- Sentiment 0.8–0.9 → 2 flowers
- Sentiment 0.9–1.0 → 3 flowers

Flowers have 5 teardrop-shaped petals — pink for most, hot pink for very high sentiment — with a gold or orange center.

---

## Interactive Features

The final visualization (`visual_8.html`) supports:

- **Year Selection** — Pick any year from the dropdown to see the tree up to that point (data is cumulative)
- **Growth Animation** — Hit "Start Animation" and watch the tree grow from 2020 through 2024. It pre-computes all frames first for smooth playback.
- **Speed Control** — Adjust the slider to speed up or slow down the animation
- **Pan and Zoom** — Click and drag to pan, scroll to zoom in/out (0.5x to 6x). When you zoom in past 1.8x, leaf veins become visible (level-of-detail system).
- **Reset** — Clears everything back to the starting state
- **Live Stats** — The top-left corner shows real-time counts of videos, comments, replies, and average sentiment

---

## Final Version — `visual_8.html`

The visualization is built as a single self-contained HTML file (`visual_8.html`). Here's what's in it:

- **Pre-computed animation frames** — All frames (20 per year) are rendered upfront and cached, so the growth animation plays back smoothly with no stutter. A loading progress bar shows while frames are being generated.
- **Curved Bézier branch paths** — Branches use cubic Bézier curves instead of straight lines, giving the tree an organic, natural look.
- **Petioles on leaves** — Each leaf has a tiny stalk connecting it to the branch, just like real leaves.
- **Year-specific trunk attachment points** — Years 2020 and 2021 attach on the left side of the trunk, 2023/2024 on the right, giving the tree an asymmetric, natural shape.
- **Content-driven trunk** — The trunk width scales logarithmically with total content volume (videos + comments + replies + likes). It's drawn as two stacked trapezoids with a base flare, and has subtle bark texture lines for depth.
- **Fractal root system** — Roots spread in a downward semicircle, with depth and count scaling based on content volume. They use recursive branching to create a natural fractal pattern.
- **Sentiment-based branching** — Each year branch splits into 3 sentiment subbranches (negative, neutral, positive), which then each split into 4 engagement quartile subbranches — giving 12 endpoint branches per year.
- **Leaf quota system** — Instead of drawing one leaf per comment (which would be tens of thousands of SVG elements), it uses a ratio of 1 leaf per 15 entries, distributed evenly across all subbranches.
- **5-color sentiment palette** — Leaves are colored from bright yellow (very negative) through light green (neutral) to dark green (very positive).
- **Flower blooms** — Videos with average sentiment above 0.7 produce 1–3 pink flowers at the branch tips, with teardrop petals and gold centers.
- **Frame caching** — After the first animation run, switching between years is instant because all frames stay in memory.
- **Level-of-detail zoom** — Leaf veins are hidden by default and only appear when zoomed in past 1.8x.

---

## Final Visualization Screenshots

<!-- 
    ADD YOUR SCREENSHOTS HERE
    
    Suggested screenshots to include:
    
    1. Full tree at 2024 (all data loaded) — overview shot
    2. Zoomed-in view showing leaf colors and flowers
    3. Animation in progress (mid-growth, maybe at 2021)
    4. Early tree (2020 only) vs full tree (2024) — side by side comparison
    5. Close-up of the trunk, roots, and bark texture
    6. Close-up of flowers at branch tips
    7. The legend/stats panel
    
    Format:
    ![Description of screenshot](path/to/screenshot.png)
-->

*Screenshots to be added*

---

## File Guide

### Core Files

| File | What It Does |
|---|---|
| `visual_8.html` | **Final visualization** — open this in a browser to see the tree |
| `youtube_growth_tree_upd.json` | The main dataset (~49 MB) that powers the visualization |
| `style.css` | Basic stylesheet (used by the early `index_last.html` iteration only) |

### Data Collection & Analysis

| File | What It Does |
|---|---|
| `YT_merging.ipynb` | Merges the separate YouTube scrape JSON files into one unified dataset |
| `Youtube_EDA.ipynb` | Exploratory data analysis on the YouTube dataset |
| `Youtube_EDA_vM.ipynb` | Extended/modified version of the EDA notebook |
| `YT_EDA.xlsx` | Excel export of some EDA results |
| `analysis.py` | Generates a comprehensive statistics report — year-by-year breakdowns, sentiment distribution, flower analysis, scaling implications |
| `frequenccy_distribution.py` | Builds a histogram of raw sentiment scores across all entries, saves as `sentiment_frequency.png` |
| `comment_cluster_frequency.py` | Groups comments with their replies into clusters, computes cluster-level sentiment distribution, and generates histograms + CSV outputs |

### Analysis Outputs

| File | What It Does |
|---|---|
| `sentiment_frequency.png` | Histogram of individual comment/reply sentiment scores |
| `cluster_hist_by_cluster.png` | Histogram of mean sentiment per comment cluster |
| `cluster_hist_weighted_by_size.png` | Same histogram but weighted by cluster size (larger clusters count more) |
| `cluster_sentiment_distribution.csv` | Binned sentiment distribution table (20 bins from -1.0 to 1.0) |
| `cluster_details.csv` | Raw cluster-level data — every comment cluster with its year, video ID, size, and mean sentiment |


### Other Files

| File | What It Does |
|---|---|
| `Structure.docx` | Early project structure notes |
| `Tree_Visualization_Technical_Documentation.md` | Detailed technical documentation of all the math behind the tree — formulas for trunk width, branch angles, leaf placement, flower thresholds, etc. |
| `drive-download-*.zip` | Archived data download |
| Raw dataset JSONs (`dataset_*.json`) | Original scraped data files before merging |

---

## Tech Stack

- **D3.js v7** — All SVG rendering, zoom/pan behavior, and data loading
- **Vanilla HTML/CSS/JS** — No build tools, no frameworks. Just open `visual_8.html` in a browser.
- **Python (pandas, numpy, matplotlib)** — Used for data processing, merging, and analysis scripts
- **VADER Sentiment Analysis** — Used upstream to compute sentiment scores for each comment/reply (the scores come pre-computed in the JSON)

---

## How to Run

1. Clone or download this repository
2. Make sure `youtube_growth_tree_upd.json` is in the same folder as `visual_8.html`
3. Serve the folder with any local HTTP server (needed because the visualization loads JSON via fetch):
   ```
   # Python
   python -m http.server 8000
   
   # Node
   npx serve .
   
   # VS Code
   # Just use the Live Server extension
   ```
4. Open `http://localhost:8000/visual_8.html` in your browser
5. Pick a year, watch it grow, zoom in and explore

**Note:** The JSON file is ~49 MB. Give it a second to load on first open. The animation pre-computation also takes a few seconds (you'll see a progress bar).

---

## Performance Notes

The visualization handles large datasets gracefully through a few strategies:
- **Leaf quota system** — Instead of drawing one leaf per comment (which would be tens of thousands of SVG elements), it uses a ratio of 1 leaf per 15 entries. This keeps DOM element count manageable.
- **Pre-computed animation frames** — All 80+ animation frames (20 per year × 4 years) are rendered once and cached as hidden SVG groups. Playing the animation just toggles visibility.
- **Single-pass data aggregation** — Sentiment, engagement, and type counting happens in O(n) instead of multiple filter passes.
- **Level-of-detail** — Leaf veins are hidden by default and only revealed when zoomed in past 1.8x.
- **Batched DOM operations** — All elements are added to a group node first, then the group is attached to the DOM (minimizes reflow).

---

## Credits

Built as part of a research project with **Prof. Lu Xiao**.

Data sourced from YouTube's public API, focused on kindness-related content across 2020–2024.
