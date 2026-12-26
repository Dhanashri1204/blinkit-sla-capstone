# Part B Findings — Where the 10-Minute Promise Breaks

All figures below come directly from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, and the four CSV tables in `outputs/`.

## (a) Three Bottleneck Patterns vs. the Fourth-Lowest Cell

Across all `24` cluster × time-band cells (`cells_with_150_or_more = 24`; none were dropped by the 150-order guard), the three worst cells hold `1323` clean orders (`bottleneck_orders = 1323`, or `1323 / 8734 = 0.1515`, about `15.1477%` of all clean orders):

1. **`Andheri | Evening`** — `8.2627%` on time (`472` orders, mean `13.6377` min).
2. **`Koramangala | Evening`** — `30.5785%` on time (`484` orders, mean `11.8079` min).
3. **`Whitefield | Lunch`** — `51.4986%` on time (`367` orders, mean `10.4741` min).

The fourth-lowest cell is **`Powai | Evening`** at `70.1717%` on time (`466` orders, mean `9.4871` min). Even the least-severe bottleneck (`Whitefield | Lunch`) is `18.6731` percentage points worse than `Powai | Evening` (`70.1717 - 51.4986 = 18.6731`), while `Koramangala | Evening` is `39.5932` points worse (`70.1717 - 30.5785 = 39.5932`) and `Andheri | Evening` is `61.9090` points worse (`70.1717 - 8.2627 = 61.9090`).

## (b) Lowest Band, Category, and Cluster — Why Cluster Averages Hide Patterns

- **Lowest band:** `Evening` at `54.2256%` on time (`2757` orders, mean `10.4918` min).
- **Lowest category:** `Fruits & Vegetables` at `62.8239%` on time (`1891` orders, mean `9.9476` min), roughly `19.0287` to `19.8223` percentage points below the other four categories (`81.8526%` to `82.6462%`).
- **Lowest cluster:** `Andheri` at `64.9351%` on time (`1463` orders, mean `9.6446` min).

A cluster-level average alone would have hidden sharp time-band spikes: `Andheri` looks mediocre overall at `64.9351%`, yet it runs above `91.7%` in Morning (`91.9192%`), Lunch (`92.0424%`), and Afternoon (`91.7981%`) and collapses only in Evening (`8.2627%`). Similarly, `Whitefield` averages `76.5722%` overall—close to the `77.9025%` company-wide rate—which masks the fact that its Lunch SLA drops to `51.4986%` while its Evening SLA stays at `75.5294%`.

## (c) Boundary Note: `on_time_pct` vs. `on_time_pct_strict`

On the clean dataset, `on_time_pct` (`delivery_min <= 10`) is `77.9025%`, whereas `on_time_pct_strict` (`delivery_min < 10`) is `65.0905%`—a gap of `12.8120` percentage points (`77.9025 - 65.0905 = 12.8120`). Because delivery times are recorded as whole minutes, more than one in eight orders finish at exactly `10` minutes, so any SLA report must explicitly state whether "within 10 minutes" means `<= 10` or `< 10` to avoid inconsistent tracking or unfair comparisons.

## (d) Test 1 — Non-Bottleneck Orders vs. Bottleneck Orders

Using Welch's one-tailed two-sample t-test (`welch_test(a, b)`) at `alpha = 0.05`, where `a` = orders outside the three bottleneck cells (`mean = 8.1374` min) and `b` = orders inside them (`mean = 12.0907` min):

- **H0:** mean(`a`) ≥ mean(`b`) (non-bottleneck orders are not faster than bottleneck orders).
- **H1:** mean(`a`) < mean(`b`) (non-bottleneck orders are faster on average).
- **Result:** `t = -52.8482`, `df = 1676.2445`, `p_one_tail = 0.0000`.
- **Decision:** Reject H0 (`test1_reject_h0 = yes`) because `0.0000 < 0.05`.
- **Type I error in this business:** Falsely concluding that the three bottleneck cells are slower than the rest when they actually are not, leading operations to waste budget, riders, and engineering effort fixing clusters and shifts that do not have a real delay problem.
- **Why the p-value overstates the evidence:** The three bottleneck cells were selected *after* looking at this same dataset *because* they had the lowest on-time rates, so running a t-test on them against the remaining orders is a post-hoc comparison rather than an independent pre-specified test, which inflates apparent significance.

## (e) Test 2 — Control Comparison: Thane vs. Powai

Using Welch's one-tailed two-sample t-test at `alpha = 0.05`, where `a` = `Thane` orders (`mean = 8.2602` min) and `b` = `Powai` orders (`mean = 8.3104` min):

- **H0:** mean(`Thane`) ≥ mean(`Powai`) (Thane is not faster than Powai).
- **H1:** mean(`Thane`) < mean(`Powai`) (Thane is faster on average).
- **Result:** `t = -0.6139`, `df = 2882.7790`, `p_one_tail = 0.2697`.
- **Decision:** Fail to reject H0 (`test2_reject_h0 = no`) because `0.2697 >= 0.05`.
- **Why this is not proof of equality:** Failing to reject H0 only means this four-week sample does not provide enough evidence that Thane is faster than Powai; it does not prove that the true mean delivery times of the two clusters are identical.
- **Type II error in this business:** Concluding there is no real speed advantage for Thane when Thane truly is faster than Powai, which could cause operations to miss a real gap or overlook practices in Thane worth copying in Powai.

## (f) Correlation, Not Causation

A cell-level pattern such as `Andheri | Evening` shows **where** the 10-minute promise breaks, not **why** it breaks—it establishes a statistical association rather than a causal mechanism. A possible lurking variable is **rider availability or local traffic congestion** (for example, fewer riders online per open order or heavier evening road traffic during peak hours, which coincide with `Evening` and could drive delays independently of the cluster label itself).
