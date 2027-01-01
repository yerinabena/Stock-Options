# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2027-01-01; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Thu 2026-12-31 | 337.33 | 272.08 | 223.73 | 89.19 | above all 3 | +2.72% then -4.71% | FAIL: last 2 monthly bars not both green (+2.72% then -4.71%)
ALAB | Thu 2026-12-31 | 193.04 | 205.68 | n/a | n/a | below 20m | -15.25% then -11.95% | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-15.25% then -11.95%)
AMAT | Thu 2026-12-31 | 286.24 | 329.08 | 226.82 | 89.05 | below 20m | -14.99% then -13.69% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.99% then -13.69%)
AMD | Thu 2026-12-31 | 466.37 | 306.08 | 195.86 | 71.73 | above all 3 | -15.26% then +9.02% | FAIL: last 2 monthly bars not both green (-15.26% then +9.02%)
ANET | Thu 2026-12-31 | 228.02 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | +7.86% then +25.20% | PASS
AVGO | Thu 2026-12-31 | 386.85 | 335.67 | 205.78 | 66.37 | above all 3 | -0.55% then +19.29% | FAIL: last 2 monthly bars not both green (-0.55% then +19.29%)
BSY | Thu 2026-12-31 | 35.93 | 41.48 | 44.95 | n/a | below 20m, 50m | +2.37% then -14.19% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+2.37% then -14.19%)
CDNS | Thu 2026-12-31 | 268.19 | 326.08 | 280.56 | 107.56 | below 20m, 50m | -6.40% then -12.62% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-6.40% then -12.62%)
CHYM | Thu 2026-12-31 | 32.75 | n/a | n/a | n/a | n/a (insufficient history) | +20.43% then -2.70% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Thu 2026-12-31 | 269.57 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -6.07% then +14.59% | FAIL: last 2 monthly bars not both green (-6.07% then +14.59%)
CSCO | Thu 2026-12-31 | 134.31 | 86.22 | 65.61 | 41.46 | above all 3 | -6.10% then +36.87% | FAIL: last 2 monthly bars not both green (-6.10% then +36.87%)
DDOG | Thu 2026-12-31 | 200.73 | 170.82 | 132.54 | n/a | above 20m and 50m (no 200m yet) | -27.38% then +17.48% | FAIL: last 2 monthly bars not both green (-27.38% then +17.48%)
DELL | Thu 2026-12-31 | 357.60 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -22.60% then +8.89% | FAIL: last 2 monthly bars not both green (-22.60% then +8.89%)
ENTG | Thu 2026-12-31 | 139.45 | 113.65 | 107.70 | 53.41 | above all 3 | -5.22% then -4.70% | FAIL: last 2 monthly bars not both green (-5.22% then -4.70%)
FTNT | Thu 2026-12-31 | 213.67 | 111.55 | 86.21 | 33.03 | above all 3 | +6.13% then +47.95% | PASS
GLW | Thu 2026-12-31 | 102.44 | 114.14 | 67.86 | 35.97 | below 20m | -11.93% then -5.67% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-11.93% then -5.67%)
IBM | Thu 2026-12-31 | 279.22 | 263.32 | 209.37 | 144.89 | above all 3 | -4.88% then +13.86% | FAIL: last 2 monthly bars not both green (-4.88% then +13.86%)
IOT | Thu 2026-12-31 | 44.67 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | -3.78% then +10.35% | FAIL: last 2 monthly bars not both green (-3.78% then +10.35%)
LRCX | Thu 2026-12-31 | 172.29 | 205.70 | 125.13 | 44.03 | below 20m | -17.16% then -13.02% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-17.16% then -13.02%)
LSCC | Thu 2026-12-31 | 175.84 | 90.65 | 77.51 | 31.08 | above all 3 | +23.06% then +53.69% | PASS
MDB | Thu 2026-12-31 | 281.72 | 311.70 | 302.02 | n/a | below 20m, 50m | -7.10% then -14.08% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.10% then -14.08%)
MSFT | Thu 2026-12-31 | 457.31 | 466.14 | 401.44 | 172.61 | below 20m | -6.65% then -6.14% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-6.65% then -6.14%)
MU | Thu 2026-12-31 | 680.03 | 483.27 | 243.32 | 86.54 | above all 3 | -21.96% then -1.51% | FAIL: last 2 monthly bars not both green (-21.96% then -1.51%)
NVDA | Thu 2026-12-31 | 134.85 | 183.36 | 116.69 | 32.92 | below 20m | -25.45% then -11.60% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-25.45% then -11.60%)
OKTA | Thu 2026-12-31 | 248.97 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | +3.82% then +15.16% | PASS
ORCL | Thu 2026-12-31 | 111.04 | 179.69 | 145.22 | 65.78 | below 20m, 50m | -15.48% then +0.54% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-15.48% then +0.54%)
PANW | Thu 2026-12-31 | 514.17 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | +10.41% then +27.28% | PASS
PLTR | Thu 2026-12-31 | 210.54 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -8.54% then +25.03% | FAIL: last 2 monthly bars not both green (-8.54% then +25.03%)
SKHY | Thu 2026-12-31 | 115.24 | n/a | n/a | n/a | n/a (insufficient history) | -14.58% then -9.59% | FAIL: insufficient history (< 21 monthly bars)
TSM | Thu 2026-12-31 | 339.09 | 330.83 | 208.78 | 82.41 | above all 3 | -10.04% then -7.19% | FAIL: last 2 monthly bars not both green (-10.04% then -7.19%)
TWLO | Thu 2026-12-31 | 174.38 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -8.56% then -6.99% | FAIL: last 2 monthly bars not both green (-8.56% then -6.99%)
TXN | Thu 2026-12-31 | 283.62 | 226.48 | 198.17 | 108.64 | above all 3 | -5.45% then -0.29% | FAIL: last 2 monthly bars not both green (-5.45% then -0.29%)

Passing with caveat (200m SMA not yet defined — young listing, included on price > 20m > 50m): ANET, OKTA, PANW.

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
LSCC | 1 | Wed 2018-02-28 | 6.01 | 6.37 | -5.66% | 4 | 121 days | Fri 2018-06-29 (recovered +5.06% above SMA) | -14.28% on Mon 2018-04-30 | ref 6.01 OK (sealed)
LSCC | 2 | Wed 2018-10-31 | 6.01 | 6.23 | -3.56% | 2 | 61 days | Mon 2018-12-31 (recovered +11.56% above SMA) | -5.47% on Fri 2018-11-30 | ref 6.01 OK (sealed)
ANET | 3 | Wed 2020-09-30 | 12.93 | 13.08 | -1.15% | 2 | 61 days | Mon 2020-11-30 (recovered +25.54% above SMA) | -1.42% on Fri 2020-10-30 | ref 12.93 OK (sealed)
OKTA | 4 | Thu 2022-03-31 | 150.96 | 152.52 | -1.02% | 50 | 1520 days | Fri 2026-05-29 (recovered +44.43% above SMA) | -66.10% on Wed 2022-11-30 | ref 150.96 OK
LSCC | 5 | Fri 2024-06-28 | 57.99 | 60.57 | -4.26% | 14 | 427 days | Fri 2025-08-29 (recovered +3.09% above SMA) | -30.09% on Fri 2025-05-30 | ref 57.99 OK

Consolidated 50m: 5 verified alerts across 5 of 32 stocks (27 removed — failed the pass rule).

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA after Fri 2025-08-29.

Post-recovery 50m consolidated: 0 verified alerts after Fri 2025-08-29; 27 tickers removed by the pass rule gate.

