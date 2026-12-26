# KPI Tree: Blinkit 10-Minute Delivery SLA

North Star: On-time delivery rate (`on_time_pct` = `mean(on_time) * 100`, where `on_time = 1` when `delivery_min <= 10`, else `0`).
- Current value: `77.9025%` (from `outputs/part_a_results.txt`)
- Owning team: Regional Operations Director

## KPI Tree

- **On-time delivery rate (`on_time_pct`)**: `77.9025%` (Owner: Regional Operations Director)
  - **Influencing metrics**
    - Evening peak order share (`evening_peak_orders / rows_clean`): `2757 / 8734 = 0.3157` (`31.5663%`). Owner: Fleet Planning & Dispatch Lead. When more orders land between 7 PM and 11 PM (hours 19 to 22), fewer riders are free per order, queues grow, and `on_time_pct` drops.
    - Fruits & Vegetables order share (`fruits_veg_orders / rows_clean`): `1891 / 8734 = 0.2165` (`21.6510%`). Owner: Dark-Store Picking Operations Lead. Fresh produce takes longer to pick and pack than packaged items, which pushes more orders over 10 minutes.
    - Mean delivery time (`mean_delivery_min`): `8.7362` minutes. Owner: Last-Mile Operations Manager. Bringing down average total delivery time moves more orders under the 10-minute cutoff and lifts `on_time_pct`.
    - Daily order volume (`rows_clean / distinct_order_dates`): `8734 / 28 = 311.9286` orders/day. Owner: Demand & Growth Operations Manager. If daily volume grows faster than store packing capacity or rider supply, queues build up and pull `on_time_pct` down.
  - **Guardrail metrics**
    - Strict on-time delivery rate (`on_time_pct_strict` = `mean(delivery_min < 10) * 100`): `65.0905%`. Owner: Customer Experience & SLA Quality Lead. If teams rush just to finish at 10 minutes on the dot, `on_time_pct` can stay high while `on_time_pct_strict` drops and the safety margin disappears.
    - Median delivery time (`median_delivery_min`): `9.0000` minutes. Owner: Fulfillment Reliability Lead. Focusing only on orders close to 10 minutes while letting already-late orders wait longer can improve `on_time_pct` even while typical wait times get worse.
    - Blank delivery-time share (`blank_delivery_min / rows_after_dedupe`): `266 / 9000 = 0.0296` (`2.9556%`). Owner: Data Engineering & Telemetry Lead. Strong SLA pressure can lead to missing or unlogged timestamps on late orders, pushing the blank share up and making reported `on_time_pct` look artificially better.

## Summary Table

| Role | Metric | Formula / Source Key | Value | Owning Team |
| :--- | :--- | :--- | :--- | :--- |
| North Star | On-time delivery rate | `on_time_pct` | `77.9025%` | Regional Operations Director |
| Influencing | Evening peak order share | `evening_peak_orders / rows_clean` (`2757 / 8734`) | `31.5663%` | Fleet Planning & Dispatch Lead |
| Influencing | Fruits & Vegetables share | `fruits_veg_orders / rows_clean` (`1891 / 8734`) | `21.6510%` | Dark-Store Picking Operations Lead |
| Influencing | Mean delivery time | `mean_delivery_min` | `8.7362` min | Last-Mile Operations Manager |
| Influencing | Daily order volume | `rows_clean / distinct_order_dates` (`8734 / 28`) | `311.9286` orders/day | Demand & Growth Operations Manager |
| Guardrail | Strict on-time delivery rate | `on_time_pct_strict` | `65.0905%` | Customer Experience & SLA Quality Lead |
| Guardrail | Median delivery time | `median_delivery_min` | `9.0000` min | Fulfillment Reliability Lead |
| Guardrail | Blank delivery-time share | `blank_delivery_min / rows_after_dedupe` (`266 / 9000`) | `2.9556%` | Data Engineering & Telemetry Lead |

## What This Tree Describes

This KPI tree is **descriptive**. It summarizes what happened during the four-week sample (`2026-10-05` to `2026-11-01`). Part C adds the predictive and prescriptive layers by fitting a regression model for `delivery_min` and sizing three concrete fixes in minutes saved.
