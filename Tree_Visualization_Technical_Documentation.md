# Fractal Kindness Tree Visualization - Technical Documentation

## Project Overview
This document explains the mathematical and conceptual foundations of an interactive tree visualization that represents YouTube kindness data. Each element of the tree corresponds to real engagement data, with visual properties mathematically derived from content metrics like sentiment, engagement, and temporal patterns.

---

## 1. Tree Structure Architecture

### 1.1 Overall Hierarchy
The tree follows a natural branching hierarchy that mirrors temporal and content relationships:

```
Trunk (Foundation)
  └── Year Branches (2020, 2021, 2023, 2024)
      └── Support Branches (Structural scaffolding)
          └── Video Cluster Sub-branches (50 videos per cluster)
              └── Leaves (Individual comments/replies)
              └── Flowers (High positive sentiment indicators)
```

---

## 2. Trunk: Foundation and Content-Based Scaling

### 2.1 Purpose
The trunk represents the entire dataset's foundation, providing structural support for all temporal branches.

### 2.2 Dimensional Mathematics

**Height Calculation:**
```
Trunk Height = max(200px, min(380px, Total Tree Height × 0.70))
```
- The trunk occupies 70% of the combined tree height
- Minimum 200px ensures visibility
- Maximum 380px prevents over-domination

**Width Calculation (Content-Based):**
```
Content Score = Videos + Comments + Replies + Total Likes
Trunk Bottom Width = max(20px, min(50px, 15 + 8 × log₁₀(Content Score + 1)))
```
- Logarithmic scaling prevents extreme widths with large datasets
- Width directly correlates with total content volume
- Typical medium datasets produce 25-35px width

**Tapering:**
```
Trunk Top Width = Trunk Bottom Width × 0.72
```
- 72% taper creates natural tree shape
- Mimics real tree trunk tapering toward crown

**Base Flare:**
```
Flare Height = min(40px, Trunk Height × 0.12)
Flare Width = Trunk Bottom Width × 1.15
```
- Bottom 12% of trunk has 15% wider base
- Represents root-trunk transition zone

### 2.3 Visual Depth (Gradient)
A horizontal gradient simulates cylindrical depth:
- Left side: Darker brown (#654321)
- Center: Mid-brown (#8B5A2B)
- Right side: Lighter brown (#A0826D)

This creates the illusion of a 3D rounded trunk surface.

---

## 3. Root System: Proportional Support Structure

### 3.1 Purpose
Roots anchor the tree and visually balance the canopy, scaled to content volume.

### 3.2 Mathematics

**Root Count:**
```
Content Score = Videos + Comments + Replies + Total Likes
Number of Roots = min(12, max(5, floor(√(Content Score / 100)) + 3))
```
- Square root scaling provides moderate growth
- Range: 5-12 roots based on dataset size

**Root Length:**
```
Root Height = max(20px, Trunk Height × 0.25)
```
- Roots extend ~25% of trunk height
- Proportional to trunk ensures visual balance

**Root Distribution:**
```
Angular Spread = 180° (semicircle below trunk)
Root Angle = 90° + (i / (n-1)) × 180° - 90°
```
- Roots distributed evenly in downward semicircle
- First root: 0° (right horizontal)
- Last root: 180° (left horizontal)

**Branching Depth:**
```
Root Branching Depth = min(5, floor(3 + Content Score / 100,000))
```
- More content → deeper root branching
- Creates fractal-like root structure

---

## 4. Year Branches: Temporal Distribution

### 4.1 Purpose
Each year branch represents one year of data, emanating from the trunk top with adaptive angular spacing.

### 4.2 Angular Distribution Mathematics

**Adaptive Spread (Prevents Horizontal Branches):**
```
Year Count → Total Spread Angle
   2 years → 120° (±60° from vertical)
   3 years → 150° (±75°)
   4 years → 170° (±85°)
   5+ years → 175° (±87.5°)
```

This adaptive system ensures:
- Upward growth appearance maintained
- No perfectly horizontal branches
- Natural canopy spread

**Individual Year Angle:**
```
Base Angle = -90° (upward)
Start Angle = Base Angle - (Spread / 2)
Year Angle(i) = Start Angle + (i / (n-1)) × Spread
```

Where:
- i = year index (0, 1, 2, ...)
- n = total number of years

### 4.3 Year Branch Dimensions

**Length Calculation:**
```
Target Length = Trunk Height × 0.43
Year Length = max(60px, min(100px, Target Length))
```
- ~30% of combined tree height (43% of trunk)
- Clamped between 60-100px for consistency

**Width Calculation:**
```
Year Proportion = Year Entries / Total Entries
Year Width = max(8px, min(16px, (6 + 10 × Year Proportion) × 2.8))
```
- Width reflects year's data proportion
- 2.8x scaling factor creates substantial branches
- Range: 8-16px

### 4.4 Curved Path Generation

Year branches are not straight lines but natural curves:

**Control Point Calculation:**
```
Midpoint = Start + Direction × (Length / 2)
Perpendicular Offset = Length × Curve Bend × 0.35
Control Point = Midpoint + Perpendicular × Offset
```

This creates gentle arcs that:
- Avoid mechanical straight-line appearance
- Simulate natural branch curvature
- Maintain biological authenticity

---

## 5. Support Branch System: Hierarchical Scaffolding

### 5.1 Purpose
For years with many videos (>100), support branches provide intermediate structure between year branches and video sub-branches.

### 5.2 Branching Factor Calculation

**Target Endpoints Formula:**
```
T = round(V^0.7)
```

Where:
- V = number of videos in year
- 0.7 exponent = sublinear growth (prevents explosion)

**Example:**
- 50 videos → T = 50^0.7 ≈ 16 endpoints
- 100 videos → T = 100^0.7 ≈ 25 endpoints
- 200 videos → T = 200^0.7 ≈ 39 endpoints

**Layer Generation:**
Factors are chosen between 2-5 per layer:
```
Layer 1: Factor f₁ (2-5 branches)
Layer 2: Factor f₂ (each of f₁ splits into f₂)
...
Endpoints = f₁ × f₂ × ... × fₙ ≈ T
```

The algorithm iteratively selects factors to reach target T within ±20% tolerance.

### 5.3 Support Branch Geometry

**Length Tapering:**
```
Layer Length = Previous Length × 0.65
```
- Each layer is 65% of parent length
- Creates natural diminishing pattern

**Width Tapering:**
```
Layer Width = Previous Width × 0.70
```
- Width reduces faster than length (70% vs 65%)
- Creates elegant thinning effect

**Angular Spread:**
```
Branch Spread = 60° per node
Child Angles = Parent Angle ± (30° × side)
```
- Symmetric spreading
- Creates natural fan pattern

---

## 6. Video Cluster Sub-Branches: Content Groupings

### 6.1 Clustering Strategy

**Cluster Size:**
```
Videos per Cluster = 50
Number of Clusters = ceil(Total Videos / 50)
```

**Range Control:**
```
Min Clusters = 1
Max Clusters = 8
Actual Clusters = max(1, min(8, Calculated Clusters))
```

### 6.2 Sub-Branch Dimensions

**Length (Content-Proportional):**
```
Length Factor = Cluster Video Count / 50
Sub-branch Length = 240px + (Length Factor × 300px)
```
- Range: 240-540px
- More videos → longer branches

**Width (Engagement-Proportional):**
```
Engagement Factor = Cluster Engagement / Max Cluster Engagement
Sub-branch Width = 3px + (Engagement Factor × 5px)
```
- Range: 3-8px
- Higher engagement → thicker branches

**Angular Distribution:**
```
Side = (Cluster Index % 2 == 0) ? 1 : -1
Spread Angle = (20° to 40°) × Side
Sub-branch Angle = Parent Angle + Spread Angle
```
- Alternating left/right placement
- Randomized spread creates natural variation

---

## 7. Leaf System: Individual Comment/Reply Representation

### 7.1 Leaf Quota System

**Global Quota:**
```
Total Leaves = floor(Total Entries / 100)
```
- 1 leaf per 100 comments/replies
- Prevents visual overcrowding

**Proportional Allocation:**
```
Cluster Share = Cluster Entries / Total Entries
Cluster Leaves = floor(Total Leaves × Cluster Share)
```
- Each cluster receives proportional share
- Ensures fair representation

### 7.2 Leaf Placement Mathematics

**Distribution Along Branch:**
```
Position Parameter t = 0.05 + (i / (n-1)) × 0.90
Leaf Position = Branch Start + Branch Direction × t × Branch Length
```
- Leaves distributed from 5% to 95% of branch length
- Evenly spaced along entire branch

**Perpendicular Offset:**
```
Perpendicular Direction = rotate(Branch Direction, ±90°)
Side = alternating (left/right)
Offset = Branch Half-Width + Minimal Gap
Leaf Position = Base Position + Perpendicular × Side × Offset
```
- Leaves placed at branch edge
- Alternating sides creates bilateral symmetry

**Leaf Orientation:**
```
Perpendicular Angle = Branch Angle ± 90°
Leaf Angle = Perpendicular Angle - 90°
```

The -90° adjustment accounts for SVG coordinate system where:
- Leaf SVG naturally points downward (base at origin, tip at +Y)
- Rotation compensation points tip perpendicular to branch

### 7.3 Leaf Color Mapping (Sentiment Visualization)

**VADER Sentiment Scale (-1.0 to +1.0):**

| Sentiment Range | Color | Hex Code | Meaning |
|----------------|-------|----------|---------|
| s < -0.5 | Very Yellow | #FFFF00 | Very Negative |
| -0.5 ≤ s < -0.05 | Yellow | #FFFF99 | Negative |
| -0.05 ≤ s ≤ 0.05 | Light Green | #90EE90 | Neutral |
| 0.05 < s ≤ 0.5 | Green | #228B22 | Positive |
| s > 0.5 | Very Green | #006400 | Very Positive |

**Size Calculation:**
```
Leaf Size = (5px + random(0, 4px)) × Inverse Scale Factor
```
- Base range: 5-9px
- Adjusted for current zoom level

### 7.4 Interior Leaves (8% Rule)

**Placement:**
```
Interior Leaf Count = floor(Total Leaves × 0.08)
```
- 8% of leaves placed on support branches
- Provides visual interest in interior structure
- Uses same orientation math as edge leaves

---

## 8. Flower System: Positive Sentiment Indicators

### 8.1 Bloom Criteria

**Per-Video Sentiment Check:**
```
Video Average Sentiment = Sum(Video Entry Sentiments) / Count(Video Entries)

IF Video Average Sentiment > 0.7:
    Flower Blooms
```

Key: Individual video sentiment checked, not cluster average (prevents dilution effect)

### 8.2 Flower Count Mathematics

**Bloom Intensity:**
```
Sentiment Strength = (Avg Sentiment - 0.7) / 0.1
Flower Count = min(3, floor(Sentiment Strength) + 1)
```

**Examples:**
- Sentiment 0.7-0.8 → 1 flower
- Sentiment 0.8-0.9 → 2 flowers
- Sentiment 0.9-1.0 → 3 flowers

### 8.3 Flower Placement

**Position (Branch Tip Clustering):**
```
Flower Position t = 0.98 + (flower_index × 0.007)
```
- Flowers cluster at 98%-100% of branch length
- Tight grouping at tips (0.7% spacing)

**Size Calculation:**
```
Sentiment Strength = (Sentiment - 0.7) / 0.3
Flower Size = (3px + Sentiment Strength × 3px) × Inverse Scale
```
- Range: 3-6px (3x smaller than original design)
- Higher sentiment → larger flowers

### 8.4 Flower Geometry (5-Petal Design)

**Petal Arrangement:**
```
Petal Count = 5
Angular Spacing = 360° / 5 = 72°
Petal Angle(i) = i × 72°
```

**Teardrop Petal Shape:**
Each petal is a curved path using Bézier control points:
```
Petal Length = Flower Size
Petal Width = Flower Size × 0.6

Path:
  Start: (0, 0) - petal base at flower center
  Control Point 1: (-width, length × 0.4) - left curve
  Control Point 2: (+width, length × 0.4) - right curve
  End: (0, length) - pointed tip
```

This creates heart-shaped/teardrop petals that:
- Widen in the middle
- Taper to a point at the tip
- Curve gracefully like real flower petals

**Color:**
```
Petal Color = Pink (#FF69B4)
Opacity = 0.85
```
- Consistent pink across all flowers
- Slight transparency for layering effect

---

## 9. Scaling and Viewport Adaptation

### 9.1 Tree Dimension Calculation

**Height:**
```
Data Complexity = log₁₀(Videos + Comments + Replies)
Tree Height = max(280px, min(520px, 180px + Complexity × 80px))
```

**Width (Simulated Bounds):**
```
Horizontal Spread = Function of:
  - Year angular distribution
  - Support branch spread
  - Sub-branch lengths
```
Calculated via recursive simulation before rendering.

### 9.2 Adaptive Scaling

**Scale Factor Calculation:**
```
Available Width = Viewport Width - 80px
Available Height = Viewport Height - 160px

Width Scale = Available Width / Tree Width
Height Scale = Available Height / Tree Height
Final Scale = min(Width Scale, Height Scale, 1.5)
```

Maximum 1.5x scale prevents over-magnification.

### 9.3 Inverse Scale Factor

For maintaining visual consistency at different zoom levels:
```
Inverse Scale = 1 / max(0.6, Current Scale)
Element Size = Base Size × Inverse Scale
```

This ensures:
- Leaves remain visible when zoomed out
- Flowers don't become too large when zoomed in
- Text and details maintain readability

---

## 10. Interactive Features

### 10.1 Zoom and Pan

**D3 Zoom Behavior:**
```
Scale Range: [0.5, 5.0]
```
- 0.5x = zoomed out (overview)
- 5.0x = zoomed in (detail view)

**Transform Application:**
```
Transform = translate(x, y) scale(k)
```
All tree elements transformed as a group.

### 10.2 Animation System

**Growth Animation:**
```
Frames per Year = 100 / Speed
Speed Range = [1, 10]
```

**Progress Calculation:**
```
Year Index = floor(Current Frame / Frames per Year)
Progress = (Current Frame % Frames per Year) / Frames per Year
```

**Data Slicing:**
```
Displayed Entries = All Entries[0 : floor(Total × Progress)]
```

This creates:
- Gradual appearance of branches
- Smooth leaf emergence
- Progressive flower blooming

---

## 11. Performance Optimizations

### 11.1 Data Processing

**Single-Pass Aggregation:**
Instead of multiple array iterations, metrics calculated in one loop:
```
For each entry:
  Update: sentiment sum, engagement sum, type counts
Result: All metrics in O(n) time instead of O(3n)
```

**Map-Based Grouping:**
Video grouping uses hash maps (O(1) lookup) instead of repeated filtering (O(n²)).

### 11.2 Rendering Optimizations

**CSS Performance Hints:**
```
will-change: transform
shape-rendering: geometricPrecision
```

**DOM Batching:**
All tree elements added to group, then group added to DOM (single reflow).

### 11.3 Leaf Quota System

Without quota: 6,520 entries × 50% = 3,260 leaves (browser overload)
With quota (1/100): 6,520 / 100 = 65 leaves (smooth rendering)

**Performance Impact:**
- 98% reduction in DOM elements
- 3-5x faster rendering
- Smooth pan/zoom even on large datasets

---

## 12. Mathematical Summary

### Key Formulas Reference

1. **Trunk Width:** `20-50px = 15 + 8×log₁₀(Content+1)`
2. **Root Count:** `5-12 = floor(√(Content/100)) + 3`
3. **Year Angle:** `θᵢ = -90° - Spread/2 + (i/(n-1))×Spread`
4. **Year Width:** `8-16px = (6 + 10×Proportion)×2.8`
5. **Support Endpoints:** `T = round(V^0.7)`
6. **Sub-branch Length:** `240-540px = 240 + Factor×300`
7. **Leaf Quota:** `Total/100, allocated proportionally`
8. **Leaf Angle:** `Branch Angle ± 90° - 90° (SVG correction)`
9. **Flower Threshold:** `Sentiment > 0.7`
10. **Flower Count:** `min(3, floor((S-0.7)/0.1) + 1)`

---

## 13. Design Principles Applied

### 13.1 Biological Authenticity
- Logarithmic scaling mimics natural growth
- Tapering follows real tree proportions
- Curved paths simulate organic growth patterns

### 13.2 Information Hierarchy
- Temporal data (years) → primary branches
- Content volume → structural complexity
- Engagement → visual emphasis (width, flowers)
- Sentiment → color differentiation

### 13.3 Perceptual Optimization
- 1:100 leaf ratio prevents overcrowding
- Color palette chosen for sentiment clarity
- Size ranges optimized for human perception
- Angular spreads prevent visual ambiguity

### 13.4 Computational Efficiency
- O(n) data processing
- Proportional rendering (not exponential)
- Graceful degradation with large datasets
- Batched DOM operations

---

## Conclusion

This visualization transforms abstract engagement data into an intuitive, organic representation. Every visual property—from trunk width to leaf color—is mathematically derived from real metrics, creating a data-driven "tree of kindness" that grows naturally with content volume, spreads according to temporal distribution, and blooms when positivity thrives.

The system balances biological realism with computational practicality, using logarithmic scaling, proportional allocation, and intelligent quotas to handle datasets ranging from hundreds to tens of thousands of entries while maintaining smooth interactive performance.
