# KPI Tree — Blinkit 10-Minute Delivery SLA

**North Star:** On-time delivery rate (`on_time_pct` = `mean(on_time) * 100`, where `on_time = 1` if `delivery_min <= 10`, else `0`)
- **Current value:** `77.9025%` (from `outputs/part_a_results.txt`)
- **Owning team:** Regional Operations Director

---

## 1. Plain-Markdown KPI Tree

- **North Star: On-time delivery rate (`on_time_pct`)** — `77.9025%` | Owner: Regional Operations Director
  - **Influencing Metrics (levers that move the North Star)**
    - **Evening peak order share** (`evening_peak_orders / rows_clean`) — `2757 / 8734 = 0.3157` (`31.5663%`) | Owner: Fleet Planning & Dispatch Lead
      - Higher evening peak share (hours 19–22) concentrates demand into fewer riders per open order, increasing queue time and lowering `on_time_pct`.
    - **Fruits & Vegetables order share** (`fruits_veg_orders / rows_clean`) — `1891 / 8734 = 0.2165` (`21.6510%`) | Owner: Dark-Store Picking Operations Lead
      - Fresh produce takes longer to pick and pack than packaged items, directly pushing total delivery time closer to or past the 10-minute SLA cutoff.
    - **Mean delivery time** (`mean_delivery_min`) — `8.7362` minutes | Owner: Last-Mile Operations Manager
      - Lowering the average end-to-end fulfillment and ride time shifts the order distribution leftward below 10 minutes, lifting `on_time_pct`.
    - **Daily order volume** (`rows_clean / distinct_order_dates`) — `8734 / 28 = 311.9286` orders/day | Owner: Demand & Growth Operations Manager
      - Spikes in daily order volume relative to fixed dark-store packing capacity and rider supply create queues that pull `on_time_pct` down.
  - **Guardrail Metrics (must not be harmed while pushing the North Star)**
    - **Strict on-time delivery rate** (`on_time_pct_strict` = `mean(delivery_min < 10) * 100`) — `65.0905%` | Owner: Customer Experience & SLA Quality Lead
      - Pushing teams to barely hit the 10-minute mark can pile orders up at exactly 10 minutes, keeping `on_time_pct` flat or higher while eroding `on_time_pct_strict` and customer buffer.
    - **Median delivery time** (`median_delivery_min`) — `9.0000` minutes | Owner: Fulfillment Reliability Lead
      - Gaming the North Star by prioritizing orders right near 10 minutes while letting already-late orders wait longer can leave `on_time_pct` looking better even as typical customer wait times (`median_delivery_min`) worsen.
    - **Blank delivery-time share** (`blank_delivery_min / rows_after_dedupe`) — `266 / 9000 = 0.0296` (`2.9556%`) | Owner: Data Engineering & Telemetry Lead
      - Tightening SLA pressure on stores and riders can encourage skipped or failed timestamp logging for late orders, inflating blank share and artificially boosting reported `on_time_pct`.

---

## 2. Summary Table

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

---

## 3. Analytical Type

This KPI tree is **descriptive**—it measures what happened during the four-week window (`2026-10-05` to `2026-11-01`) across baseline operations—whereas **Part C** adds **predictive and prescriptive** analysis by fitting an OLS regression to quantify how each driver moves `delivery_min` and sizing three concrete operational fixes in minutes saved.
