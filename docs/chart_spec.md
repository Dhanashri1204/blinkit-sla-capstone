# Chart Specification: Blinkit Delivery SLA Diagnostic

Three charts that carry the decision (specified as tables and design rules only; no images committed).

## Chart 1: On-Time SLA Rate by Cluster and Time Band

- **Question it answers:** Which cluster and time-band combinations break the 10-minute delivery promise most severely?
- **Chart type and rule:** Horizontal bar chart sorted ascending (worst cell at the top). Justified by the **comparison** rule: we are comparing discrete categories (`24` cluster | band cells) on one quantitative metric.
- **Axes and units:** X-axis = `on_time_pct` in percent (`%`, `0` to `100`). Y-axis = `cell` (`cluster | band`, 24 categorical labels).
- **Baseline:** Zero (`0%`) is mandatory because bar length encodes value; starting above zero would create a lie factor above `1` and exaggerate the visual gap between cells.
- **Colour use:** Single hue with saturation scaled by severity (colour-blind-friendly dark orange/amber for the three bottleneck cells below `60%`, muted slate blue for the remaining cells). No rainbow palette.
- **Data table (from `outputs/part_b_cell_table.csv`):**

| cell | orders | on_time_pct | mean_delivery_min |
| :--- | ---: | ---: | ---: |
| Andheri \| Evening | 472 | 8.2627 | 13.6377 |
| Koramangala \| Evening | 484 | 30.5785 | 11.8079 |
| Whitefield \| Lunch | 367 | 51.4986 | 10.4741 |
| Powai \| Evening | 466 | 70.1717 | 9.4871 |
| HSR Layout \| Evening | 458 | 72.0524 | 9.3166 |
| Thane \| Evening | 452 | 73.0088 | 9.2854 |
| Whitefield \| Evening | 425 | 75.5294 | 9.1506 |
| HSR Layout \| Morning | 306 | 89.5425 | 7.7614 |
| Thane \| Morning | 338 | 89.9408 | 7.7751 |
| Thane \| Lunch | 379 | 90.2375 | 7.8971 |
| Powai \| Afternoon | 278 | 90.2878 | 7.7266 |
| Powai \| Lunch | 378 | 90.4762 | 7.7169 |
| Koramangala \| Lunch | 397 | 90.9320 | 7.8942 |
| Whitefield \| Afternoon | 314 | 91.0828 | 7.7006 |
| HSR Layout \| Lunch | 374 | 91.4439 | 7.8824 |
| Whitefield \| Morning | 341 | 91.4956 | 7.7801 |
| Thane \| Afternoon | 280 | 91.7857 | 7.6821 |
| Andheri \| Afternoon | 317 | 91.7981 | 7.6877 |
| HSR Layout \| Afternoon | 318 | 91.8239 | 7.7327 |
| Andheri \| Morning | 297 | 91.9192 | 7.7576 |
| Andheri \| Lunch | 377 | 92.0424 | 7.7772 |
| Powai \| Morning | 315 | 92.0635 | 7.7968 |
| Koramangala \| Morning | 317 | 92.4290 | 7.6120 |
| Koramangala \| Afternoon | 284 | 92.6056 | 7.6268 |

## Chart 2: Estimated Four-Week Minutes Saved by Candidate Fix

- **Question it answers:** How many total delivery minutes over four weeks could each of the three candidate fixes save?
- **Chart type and rule:** Vertical bar chart sorted largest to smallest. Justified by the **comparison** rule across three discrete operational levers.
- **Axes and units:** X-axis = candidate fix name (categorical). Y-axis = estimated minutes saved over four weeks (`minutes`).
- **Baseline:** Zero (`0` minutes) is mandatory so bar heights are directly proportional to minutes saved (preventing a lie factor above `1`).
- **Colour use:** Distinct colour-blind-friendly hues per fix category (for example blue for `shorter_radius_0_5km`, orange for `evening_peak_capacity`, teal for `fruits_veg_picking`), with an annotation marking `evening_peak_capacity` as Priority 1 to deploy. No rainbow palette.
- **Data table (from `outputs/part_c_results.txt`):**

| fix | estimated_minutes_saved | recommended_priority |
| :--- | ---: | ---: |
| shorter_radius_0_5km | 9028.5037 | 2 |
| evening_peak_capacity | 7017.7456 | 1 |
| fruits_veg_picking | 2960.5123 | 3 |

## Chart 3: Mean Delivery-Time Residual by Cluster

- **Question it answers:** Which clusters are still slower than the final four-predictor regression model predicts?
- **Chart type and rule:** Diverging horizontal bar chart with a vertical reference line at `0.0000` and a dashed flag line at `+0.5000` minutes. Justified by the **comparison** rule showing signed deviations (`actual - predicted`) across the six clusters.
- **Axes and units:** X-axis = mean residual (`minutes`, `delivery_min - prediction`, ranging from `-0.6` to `+1.0`). Y-axis = `cluster` (6 categorical labels sorted descending).
- **Baseline:** Zero (`0.0000` minutes) is mandatory because positive and negative bars measure over- or under-prediction relative to no bias; shifting the baseline would distort the direction and size of error (lie factor above `1`).
- **Colour use:** Colour-blind-friendly diverging pair: vermilion/orange for positive residuals above `+0.5` (`Andheri`), light amber for positive residuals below `+0.5` (`Koramangala`, `Whitefield`), and muted blue for negative residuals (`Powai`, `HSR Layout`, `Thane`). No rainbow palette.
- **Data table (from `outputs/part_c_residual_by_cluster.csv`):**

| cluster | residual | flagged_gt_0_5 |
| :--- | ---: | :--- |
| Andheri | 0.9345 | yes |
| Koramangala | 0.3145 | no |
| Whitefield | 0.1895 | no |
| Powai | -0.4657 | no |
| HSR Layout | -0.4916 | no |
| Thane | -0.4986 | no |

## Dashboard Layout

The three charts would sit in a clean **tiled layout** (no floating overlapping boxes) on a single 16:9 screen: Chart 1 spans the left half so all 24 `cluster | band` cells stay readable without scrolling, while Chart 2 sits top-right and Chart 3 sits bottom-right. **Chart 1 acts as the primary interactive filter**: clicking a cluster or bottleneck cell filters the summary view to highlight that cluster's residual bar in Chart 3 and its order-level impact. The reader also gets a simple **City (`Mumbai` / `Bengaluru`)** and **Time Band (`Morning` / `Lunch` / `Afternoon` / `Evening`)** dropdown filter bar across the top of the tiled canvas.
