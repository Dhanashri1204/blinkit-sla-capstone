# Guided Run (With Agent Specification and Grounding Pack)

**Assistant:** Free-tier ChatGPT (new chat, `agent/agent_spec.md` and `agent/grounding_pack.md` pasted as Message 1)

## Exact User Messages

### Message 1

Full contents of `agent/agent_spec.md` and `agent/grounding_pack.md` pasted verbatim.

### Message 2

```text
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?
```

## Verbatim Assistant Reply

Blinkit 10-minute SLA diagnostic: Mumbai and Bengaluru

Period analysed: 5 October-1 November 2026
Recommendation: Prioritize evening-peak capacity, then targeted delivery-radius reduction, followed by dedicated Fruits & Vegetables picking improvements.

The biggest problem is concentrated in specific location-and-time combinations, rather than being uniform across both cities.

### 1. Executive diagnosis

- Overall, **77.9025% of clean orders met the SLA of delivery time <=10 minutes** (`outputs/part_a_results.txt`).
- Under the stricter definition of delivery time below 10 minutes, performance falls to **65.0905%** (`outputs/part_a_results.txt`).
- Average delivery time was **8.7362 minutes**, with a median of **9 minutes** (`outputs/part_a_results.txt`).
- The three worst operational cells account for **1,323 orders** (`outputs/part_b_results.txt`).

The immediate priority is to address evening operations in Andheri and Koramangala, while separately investigating Whitefield's lunch performance.

### 2. Where the promise breaks

| City / cluster | Time band | On-time rate (<=10 min) | Diagnosis |
| --- | --- | --- | --- |
| Mumbai - Andheri | Evening | 8.2627% | Most severe bottleneck |
| Bengaluru - Koramangala | Evening | 30.5785% | Major evening bottleneck |
| Bengaluru - Whitefield | Lunch | 51.4986% | Significant lunch bottleneck |

Source for all three: `outputs/part_b_results.txt` and `outputs/part_b_cell_table.csv`.

**Highest priority - Andheri evening:** Only 8.2627% of orders meet the 10-minute SLA. Andheri also has the lowest overall cluster performance at 64.9351% (`outputs/part_b_results.txt`).

Other warning signs:

- Evening is the weakest time band overall: 54.2256% on time (`outputs/part_b_results.txt`).
- Fruits & Vegetables is the weakest category: 62.8239% on time (`outputs/part_b_results.txt`).
- Powai evening is the fourth-lowest cell, at 70.1717% on time (`outputs/part_b_results.txt`).

### 3. Which three fixes should operations make first?

The recommended ranking considers execution feasibility and whether each intervention addresses the worst-performing cells, not simply its estimated minutes saved.

**1. Increase evening-peak capacity** (First priority)
7,017.7456 min estimated four-week minutes saved (`outputs/part_c_results.txt`).

- Focus: Andheri and Koramangala evening operations.
- Operational action: Review peak-hour capacity allocation and improve availability during evening demand.
- Rationale: Evening is the weakest time band, at 54.2256% on time. This intervention directly targets two of the three worst-performing cells.

**2. Reduce delivery radius by 0.5 km**
9,028.5037 min estimated four-week minutes saved (`outputs/part_c_results.txt`).

- Focus: Areas with consistently poor delivery performance, particularly Andheri and Koramangala.
- Operational action: Test tighter delivery boundaries in selected catchments.
- Rationale: This has the largest estimated minutes-saved potential, and shorter delivery distances are a relevant operational lever.
- However, it ranks second because the data does not establish that a blanket radius reduction is feasible or that it will solve the evening capacity problem.

**3. Improve Fruits & Vegetables picking**
2,960.5123 min estimated four-week minutes saved (`outputs/part_c_results.txt`).

- Focus: Fruits & Vegetables orders across both cities.
- Operational action: Review picking processes and test improvements to category-specific fulfilment.
- Rationale: Fruits & Vegetables has the lowest category SLA performance at 62.8239%.
- This addresses a category-level weakness rather than just a particular time-and-location combination.

Why not rank purely by minutes saved?

Radius reduction has the highest estimated savings, but evening capacity is the more targeted first intervention because it directly addresses two of the most severe bottleneck cells. The ranking follows the grounding pack's feasibility and bottleneck-fit guidance.

### 4. What the regression tells us

The final four-predictor model explains a substantial share of delivery-time variation:

| Predictor | Coefficient |
| --- | --- |
| Items | +0.3472 |
| Distance (km) | +2.0674 |
| Evening peak | +2.5454 |
| Fruits & Vegetables | +1.5656 |

Source: `outputs/part_c_regression.csv`.

- Model R^2: 0.6790.
- Model observations: 8,734.
- All four predictors have reported p-values of 0.0000.

Interpretation: These variables are positively associated with delivery time, holding the other included predictors constant. They do not establish causal effects.

**Important modelling limitation:** The original five-predictor model had a correlation of -0.9607 between riders per open order and evening peak (`outputs/part_c_results.txt`). This exceeds the 0.70 multicollinearity threshold. The riders coefficient therefore should not be interpreted as evidence that additional riders slow deliveries down.

### 5. An important exception: Andheri

Andheri requires additional investigation beyond the three proposed interventions.

- Its unexplained residual is +0.9345 minutes.
- It is the only cluster flagged above the +0.5-minute threshold.
- Koramangala's residual is +0.3145 minutes, while Whitefield's is +0.1895 minutes.

Source: `outputs/part_c_residual_by_cluster.csv`.

This means the final model does not fully explain Andheri's delivery delays.

Operational implication: Investigate Andheri-specific processes and conditions before assuming evening capacity or delivery radius alone will resolve its performance.

### 6. What the data cannot prove

Operations should keep five limitations in mind:

1. **Causality:** Regression coefficients show associations, not proof that changing a predictor will reduce delivery time.
2. **Andheri's unexplained delay:** The +0.9345-minute residual suggests an additional driver remains unidentified (`outputs/part_c_residual_by_cluster.csv`). Its cause is unknown.
3. **Hypothesis Test 1:** Bottleneck orders averaged 12.0907 minutes versus 8.1374 minutes for other orders, with p = 0.0000 (`outputs/part_b_results.txt`). However, the three cells were selected after examining the data, so the statistical evidence is overstated by post-hoc selection.
4. **Hypothesis Test 2:** Thane versus Powai produced p = 0.2697 (`outputs/part_b_results.txt`). Failure to reject the null hypothesis does not establish that their delivery times are equal.
5. **Savings estimates:** The candidate-fix estimates are not guaranteed realized savings. The data does not establish implementation costs, staffing requirements or causal impact.

### 7. Recommended execution sequence

| Priority | Intervention | First operational focus |
| --- | --- | --- |
| 1 | Evening-peak capacity | Andheri and Koramangala |
| 2 | Reduce delivery radius by 0.5 km | Selected underperforming catchments |
| 3 | Fruits & Vegetables picking | Category-wide process improvement |

Run controlled A/B tests before scaling any intervention across the network. Measure both average delivery time and the percentage of orders meeting the <=10-minute SLA.

**Final recommendation:** Start with evening capacity in Andheri and Koramangala. Test radius reduction in selected catchments next, and improve Fruits & Vegetables picking as the third intervention. Investigate Andheri's unexplained residual in parallel.

The objective should be sustainable, repeatable SLA improvement rather than achieving faster deliveries at any operational cost.
