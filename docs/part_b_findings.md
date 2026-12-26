# Part B Findings: Where the 10-Minute Promise Breaks

All numbers here come from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, and the four CSV files in `outputs/`.

## (a) Three Bottlenecks vs. the Fourth-Lowest Cell

There are `24` cluster and time-band cells with at least 150 orders (`cells_with_150_or_more = 24`; none were dropped). The three worst cells account for `1323` clean orders (`bottleneck_orders = 1323`, or `1323 / 8734 = 0.1515`, about `15.1477%` of all clean orders):

1. `Andheri | Evening`: `8.2627%` on time (`472` orders, mean `13.6377` min).
2. `Koramangala | Evening`: `30.5785%` on time (`484` orders, mean `11.8079` min).
3. `Whitefield | Lunch`: `51.4986%` on time (`367` orders, mean `10.4741` min).

The fourth-lowest cell is `Powai | Evening` at `70.1717%` on time (`466` orders, mean `9.4871` min). That is a clear jump. `Whitefield | Lunch` is `18.6731` percentage points lower than `Powai | Evening` (`70.1717 - 51.4986 = 18.6731`). `Koramangala | Evening` is `39.5932` points lower (`70.1717 - 30.5785 = 39.5932`), and `Andheri | Evening` is `61.9090` points lower (`70.1717 - 8.2627 = 61.9090`).

## (b) Lowest Band, Category, and Cluster

- Lowest band: `Evening` at `54.2256%` on time (`2757` orders, mean `10.4918` min).
- Lowest category: `Fruits & Vegetables` at `62.8239%` on time (`1891` orders, mean `9.9476` min), well below the other four categories (`81.8526%` to `82.6462%`).
- Lowest cluster: `Andheri` at `64.9351%` on time (`1463` orders, mean `9.6446` min).

Looking only at cluster averages hides where the actual trouble is. `Andheri` averages `64.9351%` overall, yet its Morning (`91.9192%`), Lunch (`92.0424%`), and Afternoon (`91.7981%`) orders are all above `91.7%`. It falls apart only in the Evening (`8.2627%`). `Whitefield` is an even clearer example: its cluster average is `76.5722%` (close to the `77.9025%` company average), which hides a drop to `51.4986%` during Lunch while Evening stays at `75.5294%`.

## (c) Boundary Note: `on_time_pct` vs. `on_time_pct_strict`

`on_time_pct` (`delivery_min <= 10`) is `77.9025%`, while `on_time_pct_strict` (`delivery_min < 10`) is `65.0905%`. The gap between them is `12.8120` percentage points (`77.9025 - 65.0905 = 12.8120`). Because delivery times are whole minutes, more than one in eight orders finish at exactly 10 minutes. Any report has to state clearly whether "within 10 minutes" means `<= 10` or `< 10`, otherwise two teams can quote very different numbers from the same data.

## (d) Test 1: Other Orders vs. Bottleneck Orders

Using Welch's one-tailed t-test (`welch_test(a, b)`) at `alpha = 0.05`, with `a` = orders outside the three bottleneck cells (mean `8.1374` min) and `b` = orders inside them (mean `12.0907` min):

- H0: mean(`a`) >= mean(`b`) (the other orders are not faster than the bottleneck orders).
- H1: mean(`a`) < mean(`b`) (the other orders are faster on average).
- Result: `t = -52.8482`, `df = 1676.2445`, `p_one_tail = 0.0000`.
- Decision: Reject H0 (`test1_reject_h0 = yes`) since `0.0000 < 0.05`.

A Type I error here would mean deciding the three bottleneck cells are slower when they actually are not, so operations would waste riders, time, and budget fixing shifts that are fine. Also, the p-value overstates the evidence because these three cells were picked *after* looking at the same data simply because they looked worst. That is not the same as testing a fresh, pre-planned hypothesis.

## (e) Test 2: Thane vs. Powai (Control Check)

Using Welch's one-tailed t-test at `alpha = 0.05`, with `a` = `Thane` orders (mean `8.2602` min) and `b` = `Powai` orders (mean `8.3104` min):

- H0: mean(`Thane`) >= mean(`Powai`) (Thane is not faster than Powai).
- H1: mean(`Thane`) < mean(`Powai`) (Thane is faster on average).
- Result: `t = -0.6139`, `df = 2882.7790`, `p_one_tail = 0.2697`.
- Decision: Fail to reject H0 (`test2_reject_h0 = no`) since `0.2697 >= 0.05`.

Failing to reject H0 does not prove Thane and Powai are equal. It only shows this four-week sample does not give enough evidence that Thane is faster. A Type II error here would mean missing a real speed advantage in Thane and losing the chance to learn from what Thane is doing better than Powai.

## (f) Correlation Is Not Causation

A cell-level pattern like `Andheri | Evening` tells us *where* deliveries are late, not *why*. It shows correlation, not cause. One possible lurking variable is rider supply or evening traffic congestion: fewer riders per open order or heavier roads between 7 PM and 11 PM happen at the same time as the Evening band and could be the real driver of the delay.
