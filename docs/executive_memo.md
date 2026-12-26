# Executive Memo: Blinkit 10-Minute Delivery SLA

**To:** Regional Operations Director (Mumbai and Bengaluru)
**From:** Operations Analytics Team
**Date:** 26 December 2026
**Subject:** Where the 10-minute promise breaks and the three fixes to fund first

## Problem

Our city-wide SLA average (`77.9025%` on time across `8734` clean orders, `delivery_min <= 10`) hides severe local delays. Breaking orders into 24 cluster and time-band cells shows three bottlenecks holding `1323` orders: `Andheri | Evening` (`8.2627%`), `Koramangala | Evening` (`30.5785%`), and `Whitefield | Lunch` (`51.4986%`). The fourth-lowest cell (`Powai | Evening`) is much higher at `70.1717%`.

## Challenge

Before trusting the raw extract (`9060` rows), we had to remove `60` duplicate rows, standardize `17` cluster and `10` category spellings, fix `23` impossible delivery times and `42` impossible distances with pre-replacement valid medians, and drop `266` blank delivery times. Two statistical cautions also apply. First, `riders_per_open_order` and `evening_peak` correlate at `-0.9607`, creating a misleading positive rider coefficient in the full model. Dropping riders yields a clean four-predictor model (`model_r2 = 0.6790`). Second, even after modeling, `Andheri` remains `0.9345` minutes slower than predicted, and our observational data cannot prove why (cause unknown).

## Resolution

Fund three fixes in this execution order:

1. **Evening peak rider capacity (`7017.7456` minutes saved):** Fastest to deploy and directly targets `Andheri | Evening` and `Koramangala | Evening`.
2. **Shorter delivery radius by 0.5 km (`9028.5037` minutes saved):** Highest total upside across all orders, but slower and heavier on dark-store investment.
3. **Fruits & Vegetables picking workflow (`2960.5123` minutes saved):** Addresses the slowest category (`62.8239%` on time).

**Caveat:** Correlation is not causation, so actual savings may differ from regression estimates, and `Whitefield | Lunch` needs a separate staffing check.

**Next step:** Fleet Planning & Dispatch Lead to launch a randomised evening-shift A/B test in `Andheri` and `Koramangala` by **4 January 2027** (budget pending INR approval).
