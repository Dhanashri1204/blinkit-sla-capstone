# Part C Findings — Drivers, Fix Sizing, and Recommendation

All figures below come directly from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, and `outputs/part_c_residual_by_cluster.csv`.

## (a) Three Fixes in Recommended Priority Order

Across the four-week clean sample (`model_n = 8734` orders), the pure minutes-saved ranking from the final OLS model is:
1. `shorter_radius_0_5km`: `9028.5037` minutes saved (`2.0674 × 0.5 × 8734`)
2. `evening_peak_capacity`: `7017.7456` minutes saved (`2.5454 × 2757`)
3. `fruits_veg_picking`: `2960.5123` minutes saved (`1.5656 × 1891`)

**Recommended operational priority order** (differs on #1 vs. #2):

1. **Priority 1 — `evening_peak_capacity` (`7017.7456` minutes saved):** Ranked #2 by total minutes saved, yet it belongs **first** operationally because adding or shifting rider capacity for hours 19–22 is much faster to execute than redrawing delivery zones or opening dark stores, and it directly targets the two worst bottlenecks from Part B: `Andheri | Evening` (`8.2627%` on time) and `Koramangala | Evening` (`30.5785%` on time), plus the worst band overall (`Evening` at `54.2256%`).
2. **Priority 2 — `shorter_radius_0_5km` (`9028.5037` minutes saved):** Ranked #1 on raw minutes saved (`2010.7581` more minutes than `evening_peak_capacity`, from `9028.5037 - 7017.7456`), because distance is the single strongest continuous driver (`coef_distance_km = 2.0674` min/km, `p = 0.0000`) affecting every order. It moves to **second** in execution order because shrinking delivery radii across dark stores requires slower network planning or new micro-fulfillment capacity rather than immediate shift scheduling.
3. **Priority 3 — `fruits_veg_picking` (`2960.5123` minutes saved):** Ranked #3 on both minutes saved and priority. It directly addresses the slowest category from Part B (`Fruits & Vegetables` at `62.8239%` on time, `fruits_veg_orders = 1891`), where each order adds `1.5656` minutes (`coef_fruits_veg = 1.5656`, `p = 0.0000`).

*(Note: none of these three fixes alone explains the `Whitefield | Lunch` bottleneck at `51.4986%` on time, which requires a separate lunch-shift staffing review outside the evening-peak dummy.)*

## (b) Full Model vs. Final Model (Multicollinearity Check)

In the correlation matrix of the five candidate predictors, `corr_items_distance = -0.0158` (no overlap), but **`corr_riders_evening_peak = -0.9607`**, which far exceeds the `0.70` absolute threshold. Because `riders_per_open_order` falls sharply during evening peak hours (19–22), the two variables carry nearly the same information.

- **Full model (5 predictors):** `full_model_r2 = 0.6792`, `full_model_coef_evening_peak = 2.7852`, and **`full_model_coef_riders = 0.2662`**. A **positive** coefficient on riders per open order is counterintuitive—it makes more riders look like they *slow down* deliveries—a classic symptom of multicollinearity destabilizing the regression coefficients.
- **Final model (4 predictors, dropping `riders_per_open_order`):** `model_r2 = 0.6790` (only `0.0002` lower than `0.6792`, from `0.6792 - 0.6790`), while every remaining predictor is statistically significant (`p = 0.0000` for `intercept`, `items`, `distance_km`, `evening_peak`, and `fruits_veg`) with sensible signs: `coef_items = 0.3472`, `coef_distance_km = 2.0674`, `coef_evening_peak = 2.5454`, and `coef_fruits_veg = 1.5656`. Dropping `riders_per_open_order` is reasonable because it duplicates `evening_peak`, follows demand rather than being a direct operational lever set independently, and sacrifices virtually zero explanatory power.

## (c) Flagged Cluster Residual and Model Limits

Evaluating residuals (`delivery_min - prediction`) by cluster flags **`Andheri`** as the only cluster above the `+0.5`-minute threshold (`clusters_flagged_residual_gt_0_5 = Andheri`, `top_residual_cluster = Andheri`, `top_residual_cluster_mean = 0.9345` min). For comparison, `Koramangala` is `0.3145` min and `Whitefield` is `0.1895` min (both below `+0.5`), while `Powai` (`-0.4657`), `HSR Layout` (`-0.4916`), and `Thane` (`-0.4986`) are faster than the model predicts.

This tells us the final model (`model_r2 = 0.6790`, leaving `1 - 0.6790 = 0.3210` or `32.10%` of variance unexplained) systematically under-predicts delivery times in Andheri by nearly a full minute per order. Something cluster-specific—such as localized evening congestion, dark-store layout limits, or a worsening time trend within the four-week window—is missing from the model.

## (d) Testing the First Fix as a Randomised A/B Experiment

To test Priority 1 (`evening_peak_capacity`) before a full rollout:

- **Unit of randomisation:** Dark-store evening-shift **date × store** blocks (hours 19–22) across `Andheri` and `Koramangala`, stratified by day of week so demand patterns stay balanced.
- **Control group:** Standard existing evening rider staffing during hours 19–22.
- **Test (treatment) group:** Increased evening rider capacity during hours 19–22 aimed at eliminating peak queue buildup.
- **Primary metric:** Order-level `delivery_min` (with `on_time_pct` as a secondary SLA readout and `on_time_pct_strict` and `median_delivery_min` as guardrails).
- **Hypotheses (one-tailed Welch's t-test, `alpha = 0.05`):**
  - **H0:** mean(`delivery_min` in Test) ≥ mean(`delivery_min` in Control) (added capacity does not speed up evening deliveries).
  - **H1:** mean(`delivery_min` in Test) < mean(`delivery_min` in Control) (added capacity lowers average evening delivery time).
- **Correlation vs. causation caveat:** Even though `evening_peak` has a `2.5454`-minute coefficient in the observational regression, correlation is not causation—the historical evening slowdown could be partly driven by unmeasured factors (such as road traffic or dark-store picking queues), so actual minutes saved from adding riders may differ from `7017.7456` until measured in this controlled experiment.
