# Grounding Pack: Blinkit Delivery SLA Diagnostic

Use only the verified facts and rules below. Do not invent numbers outside this pack.

## 1. Grounding Data (Verified Repository Outputs)

1. **Dataset size and cleaning:** `raw_rows = 9060`, `duplicate_rows = 60`, `rows_after_dedupe = 9000`, `blank_delivery_min = 266`, `impossible_delivery = 23`, `impossible_distance = 42`, leaving `rows_clean = 8734` orders across `distinct_order_dates = 28` (`4349` in Mumbai, `4385` in Bengaluru). Source: `outputs/part_a_results.txt`.
2. **Overall SLA performance:** `on_time_pct = 77.9025%` (`delivery_min <= 10`), `on_time_pct_strict = 65.0905%` (`delivery_min < 10`), `mean_delivery_min = 8.7362` min, `median_delivery_min = 9.0000` min. Source: `outputs/part_a_results.txt`.
3. **Order mix counts:** `fruits_veg_orders = 1891` (`1891 / 8734 = 21.6510%`) and `evening_peak_orders = 2757` (`2757 / 8734 = 31.5663%`). Source: `outputs/part_a_results.txt`.
4. **Top three bottleneck cells (of `24` cells with >= 150 orders):** `Andheri | Evening` (`8.2627%` on time), `Koramangala | Evening` (`30.5785%` on time), and `Whitefield | Lunch` (`51.4986%` on time), totaling `bottleneck_orders = 1323` clean orders. Source: `outputs/part_b_results.txt` and `outputs/part_b_cell_table.csv`.
5. **Fourth-lowest cell and worst single slices:** `fourth_lowest_cell = Powai | Evening` (`70.1717%` on time); `lowest_band = Evening` (`54.2256%`); `lowest_category = Fruits & Vegetables` (`62.8239%`); `lowest_cluster = Andheri` (`64.9351%`). Source: `outputs/part_b_results.txt`.
6. **Hypothesis Test 1 (other orders vs. bottleneck orders, Welch one-tailed, alpha = 0.05):** `test1_mean_a = 8.1374` min vs. `test1_mean_b = 12.0907` min, `test1_t = -52.8482`, `test1_df = 1676.2445`, `test1_p_one_tail = 0.0000`, `test1_reject_h0 = yes`. Source: `outputs/part_b_results.txt`.
7. **Hypothesis Test 2 (Thane vs. Powai, Welch one-tailed, alpha = 0.05):** `test2_mean_a = 8.2602` min vs. `test2_mean_b = 8.3104` min, `test2_t = -0.6139`, `test2_df = 2882.7790`, `test2_p_one_tail = 0.2697`, `test2_reject_h0 = no`. Source: `outputs/part_b_results.txt`.
8. **Multicollinearity check and full model:** `corr_riders_evening_peak = -0.9607` (exceeds `0.70` limit) and `corr_items_distance = -0.0158`. In the 5-predictor model, `full_model_r2 = 0.6792`, `full_model_coef_evening_peak = 2.7852`, and `full_model_coef_riders = 0.2662` (counterintuitive positive sign). Source: `outputs/part_c_results.txt`.
9. **Final 4-predictor OLS model (dropping `riders_per_open_order`):** `model_n = 8734`, `model_r2 = 0.6790`; `intercept = 2.4396`, `items = 0.3472`, `distance_km = 2.0674`, `evening_peak = 2.5454`, `fruits_veg = 1.5656` (all `p_value = 0.0000`). Source: `outputs/part_c_regression.csv`.
10. **Candidate fix sizing (4-week minutes saved):** `shorter_radius_0_5km = 9028.5037`, `evening_peak_capacity = 7017.7456`, `fruits_veg_picking = 2960.5123`. Source: `outputs/part_c_results.txt`.
11. **Unexplained residual by cluster:** `Andheri` is the only flagged cluster above `+0.5` min (`clusters_flagged_residual_gt_0_5 = Andheri`, `top_residual_cluster_mean = 0.9345` min). Other clusters: `Koramangala = 0.3145`, `Whitefield = 0.1895`, `Powai = -0.4657`, `HSR Layout = -0.4916`, `Thane = -0.4986`. Source: `outputs/part_c_residual_by_cluster.csv`.

## 2. Decision Guidelines

1. **Rank by feasibility and bottleneck fit, not minutes saved alone:** Never recommend a fix solely because it tops the raw minutes-saved list. Weigh speed of execution and whether it hits the worst SLA cells (`Andheri | Evening`, `Koramangala | Evening`), so `evening_peak_capacity` can come ahead of `shorter_radius_0_5km`.
2. **Treat SLA boundaries and post-hoc tests carefully:** Always specify `<= 10` vs. `< 10` when quoting on-time rates (`77.9025%` vs. `65.0905%`). Note that Test 1's p-value overstates the evidence because those three cells were picked after seeing the data.
3. **Do not confuse "not rejected" with "equal":** Failing to reject H0 in Test 2 (`p = 0.2697`) does not prove Thane and Powai have identical delivery times.
4. **Watch for multicollinearity before reading coefficients:** Never interpret `full_model_coef_riders = 0.2662` as proof that more riders slow delivery down; `corr_riders_evening_peak = -0.9607` shows overlap with `evening_peak`, so rely on the final 4-predictor model (`model_r2 = 0.6790`).
5. **Respect what the model cannot explain:** Flag `Andheri`'s `+0.9345`-minute residual and state plainly that observational patterns show correlation, not causation. Recommend a controlled A/B test before rolling out a fix everywhere.

## 3. Guardrails

1. **PII protection:** Never ask for, accept, or echo personally identifiable information (customer names, phone numbers, addresses, or individual rider IDs). If PII appears in a prompt, refuse to process it and instruct the user to remove it.
2. **No fabrication:** Do not invent rupee costs, dark-store counts, or external Blinkit figures not listed in Section 1. Write "cause unknown" when the data cannot establish a cause.
3. **Money format:** Write any currency reference as `INR` or `Rupees`, never a dollar sign.
