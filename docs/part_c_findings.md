# Part C Findings: Drivers, Fix Sizing, and Recommendation

All numbers below come from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, and `outputs/part_c_residual_by_cluster.csv`.

## (a) Three Fixes in Priority Order

Using the final regression coefficients across `model_n = 8734` clean orders, the pure minutes-saved ranking over four weeks is:
1. `shorter_radius_0_5km`: `9028.5037` minutes saved (`2.0674 * 0.5 * 8734`)
2. `evening_peak_capacity`: `7017.7456` minutes saved (`2.5454 * 2757`)
3. `fruits_veg_picking`: `2960.5123` minutes saved (`1.5656 * 1891`)

My recommended priority order flips #1 and #2:

1. **First: `evening_peak_capacity` (`7017.7456` minutes saved).** Even though it ranks second by raw minutes saved, it is the best move to make first. Adding or shifting rider supply for hours 19 to 22 is much faster than changing store zones, and it directly targets the two worst bottlenecks from Part B: `Andheri | Evening` (`8.2627%` on time) and `Koramangala | Evening` (`30.5785%` on time), along with the slowest band overall (`Evening` at `54.2256%`).
2. **Second: `shorter_radius_0_5km` (`9028.5037` minutes saved).** This saves the most total minutes (`2010.7581` more than `evening_peak_capacity`, from `9028.5037 - 7017.7456`) because `distance_km` is the strongest driver per unit (`coef_distance_km = 2.0674` min/km, `p = 0.0000`) and applies to all `8734` orders. It sits second because shrinking delivery radii or opening new dark stores takes longer and costs more upfront.
3. **Third: `fruits_veg_picking` (`2960.5123` minutes saved).** This ranks third on both minutes saved and priority. It focuses on the slowest category from Part B (`Fruits & Vegetables` at `62.8239%` on time, `fruits_veg_orders = 1891`), where each order adds `1.5656` minutes (`coef_fruits_veg = 1.5656`, `p = 0.0000`).

Note that none of these three fixes directly covers `Whitefield | Lunch` (`51.4986%` on time), so Whitefield's lunch shift needs a separate staffing check.

## (b) Full Model vs. Final Model

In the correlation check across all five predictors, `corr_items_distance = -0.0158` is basically zero, while `corr_riders_evening_peak = -0.9607` is far past the `0.70` limit. Because `riders_per_open_order` falls sharply during evening peak hours (19 to 22), those two columns tell nearly the same story.

In the full model with all five predictors, `full_model_r2 = 0.6792`, `full_model_coef_evening_peak = 2.7852`, and `full_model_coef_riders = 0.2662`. That positive sign on `riders_per_open_order` makes no operational sense (it suggests having more riders online makes deliveries slower). That happens because of multicollinearity with `evening_peak`.

After dropping `riders_per_open_order`, the final four-predictor model gives `model_r2 = 0.6790`, down only `0.0002` from `0.6792` (`0.6792 - 0.6790`). Every remaining term is significant (`p = 0.0000`) and points in the right direction: `coef_items = 0.3472`, `coef_distance_km = 2.0674`, `coef_evening_peak = 2.5454`, and `coef_fruits_veg = 1.5656`. Dropping `riders_per_open_order` is reasonable because it duplicates `evening_peak`, reacts to demand rather than being set independently, and costs almost nothing in R².

## (c) Flagged Cluster Residual and Model Limits

After calculating residuals (`delivery_min - prediction`) by cluster, only `Andheri` crosses the `+0.5`-minute flag (`clusters_flagged_residual_gt_0_5 = Andheri`, `top_residual_cluster = Andheri`, `top_residual_cluster_mean = 0.9345` min). The other clusters are `Koramangala` (`0.3145`), `Whitefield` (`0.1895`), `Powai` (`-0.4657`), `HSR Layout` (`-0.4916`), and `Thane` (`-0.4986`).

The final model explains `67.90%` of variance (`model_r2 = 0.6790`), leaving `32.10%` (`1 - 0.6790 = 0.3210`) unexplained. In Andheri, orders still arrive almost a full minute slower than the model predicts. Something specific to Andheri is missing from our four predictors, such as heavier local traffic, store-level bottlenecks, or a trend worsening over the four weeks.

## (d) Randomised A/B Test for the First Fix

To test `evening_peak_capacity` before rolling it out everywhere:

- What is randomised: Evening shift `date x store` blocks (hours 19 to 22) in `Andheri` and `Koramangala`, balanced by day of week.
- Control group: Current evening rider staffing during hours 19 to 22.
- Test group: Extra evening rider capacity during hours 19 to 22 to keep queues down.
- Metric: Order-level `delivery_min` as the primary metric, with `on_time_pct` as the SLA readout and `on_time_pct_strict` and `median_delivery_min` as guardrails.
- Hypotheses (one-tailed Welch's t-test, `alpha = 0.05`):
  - H0: mean(`delivery_min` in Test) >= mean(`delivery_min` in Control). Extra riders do not make evening deliveries faster.
  - H1: mean(`delivery_min` in Test) < mean(`delivery_min` in Control). Extra riders reduce average evening delivery time.
- Caveat: Our regression found a `2.5454`-minute link with `evening_peak`, but correlation is not causation. Unmeasured factors like road traffic or picking queues could be driving part of that gap, so real savings may not equal `7017.7456` minutes until the A/B test measures it directly.
