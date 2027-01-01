# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2027-01-01; window 2018-01-01 → 2026-12-24 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Thu 2026-12-31 | 87.88 | 82.75 | 78.68 | 57.26 | above all 3 | — | PASS
RSP | Thu 2026-12-31 | 213.32 | 197.94 | 174.69 | 109.51 | above all 3 | — | PASS
SOXX | Thu 2026-12-31 | 135.67 | 124.28 | 86.71 | 35.42 | above all 3 | — | PASS
QQQ | Thu 2026-12-31 | 662.52 | 629.33 | 494.73 | 237.32 | above all 3 | — | PASS
ACWI | Thu 2026-12-31 | 148.71 | 143.85 | 119.54 | 78.35 | above all 3 | — | PASS
VTI | Thu 2026-12-31 | 356.39 | 339.05 | 280.94 | 162.50 | above all 3 | — | PASS
XLK | Thu 2026-12-31 | 162.99 | 152.18 | 117.09 | 53.15 | above all 3 | — | PASS
SPYM | Thu 2026-12-31 | 85.07 | 80.99 | 66.83 | 37.85 | above all 3 | — | PASS
XLV | Thu 2026-12-31 | 179.66 | 152.85 | 144.68 | 92.07 | above all 3 | — | PASS
XLI | Thu 2026-12-31 | 165.39 | 161.86 | 134.32 | 79.76 | above all 3 | — | PASS
AAPL | Thu 2026-12-31 | 337.33 | 272.08 | 223.73 | 94.01 | above all 3 | +2.72% then -4.71% | FAIL: last 2 monthly bars not both green (+2.72% then -4.71%)
ALAB | Thu 2026-12-31 | 193.04 | 205.68 | n/a | n/a | below 20m | -15.25% then -11.95% | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-15.25% then -11.95%)
AMAT | Thu 2026-12-31 | 286.24 | 329.08 | 226.82 | 88.73 | below 20m | -14.99% then -13.69% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.99% then -13.69%)
AMD | Thu 2026-12-31 | 466.37 | 306.08 | 195.86 | 69.10 | above all 3 | -15.26% then +9.02% | FAIL: last 2 monthly bars not both green (-15.26% then +9.02%)
ANET | Thu 2026-12-31 | 228.02 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | +7.86% then +25.20% | PASS
AVGO | Thu 2026-12-31 | 386.85 | 335.67 | 205.78 | 66.37 | above all 3 | -0.55% then +19.29% | FAIL: last 2 monthly bars not both green (-0.55% then +19.29%)
BSY | Thu 2026-12-31 | 35.93 | 41.48 | 44.95 | n/a | below 20m, 50m | +2.37% then -14.19% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+2.37% then -14.19%)
CDNS | Thu 2026-12-31 | 268.19 | 326.08 | 280.56 | 107.11 | below 20m, 50m | -6.40% then -12.62% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-6.40% then -12.62%)
CHYM | Thu 2026-12-31 | 32.75 | n/a | n/a | n/a | n/a (insufficient history) | +20.43% then -2.70% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Thu 2026-12-31 | 269.57 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -6.07% then +14.59% | FAIL: last 2 monthly bars not both green (-6.07% then +14.59%)
CSCO | Thu 2026-12-31 | 134.31 | 86.22 | 65.61 | 41.46 | above all 3 | -6.10% then +36.87% | FAIL: last 2 monthly bars not both green (-6.10% then +36.87%)
DDOG | Thu 2026-12-31 | 200.73 | 170.82 | 132.54 | n/a | above 20m and 50m (no 200m yet) | -27.38% then +17.48% | FAIL: last 2 monthly bars not both green (-27.38% then +17.48%)
DELL | Thu 2026-12-31 | 357.60 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -22.60% then +8.89% | FAIL: last 2 monthly bars not both green (-22.60% then +8.89%)
ENTG | Thu 2026-12-31 | 139.45 | 113.65 | 107.70 | 53.41 | above all 3 | -5.22% then -4.70% | FAIL: last 2 monthly bars not both green (-5.22% then -4.70%)
FTNT | Thu 2026-12-31 | 213.67 | 111.55 | 86.21 | 33.03 | above all 3 | +6.13% then +47.95% | PASS
GLW | Thu 2026-12-31 | 102.44 | 114.14 | 67.86 | 35.36 | below 20m | -11.93% then -5.67% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-11.93% then -5.67%)
IBM | Thu 2026-12-31 | 279.22 | 263.32 | 209.37 | 164.23 | above all 3 | -4.88% then +13.86% | FAIL: last 2 monthly bars not both green (-4.88% then +13.86%)
IOT | Thu 2026-12-31 | 44.67 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | -3.78% then +10.35% | FAIL: last 2 monthly bars not both green (-3.78% then +10.35%)
LRCX | Thu 2026-12-31 | 172.29 | 205.70 | 125.13 | 44.82 | below 20m | -17.16% then -13.02% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-17.16% then -13.02%)
LSCC | Thu 2026-12-31 | 175.84 | 90.65 | 77.51 | 31.08 | above all 3 | +23.06% then +53.69% | PASS
MDB | Thu 2026-12-31 | 281.72 | 311.70 | 302.02 | n/a | below 20m, 50m | -7.10% then -14.08% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.10% then -14.08%)
MSFT | Thu 2026-12-31 | 457.31 | 466.14 | 401.44 | 175.08 | below 20m | -6.65% then -6.14% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-6.65% then -6.14%)
MU | Thu 2026-12-31 | 680.03 | 483.27 | 243.32 | 85.39 | above all 3 | -21.96% then -1.51% | FAIL: last 2 monthly bars not both green (-21.96% then -1.51%)
NVDA | Thu 2026-12-31 | 134.85 | 183.36 | 116.69 | 32.92 | below 20m | -25.45% then -11.60% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-25.45% then -11.60%)
OKTA | Thu 2026-12-31 | 248.97 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | +3.82% then +15.16% | PASS
ORCL | Thu 2026-12-31 | 111.04 | 179.69 | 145.22 | 70.89 | below 20m, 50m | -15.48% then +0.54% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-15.48% then +0.54%)
PANW | Thu 2026-12-31 | 514.17 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | +10.41% then +27.28% | PASS
PLTR | Thu 2026-12-31 | 210.54 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -8.54% then +25.03% | FAIL: last 2 monthly bars not both green (-8.54% then +25.03%)
SKHY | Thu 2026-12-31 | 115.24 | n/a | n/a | n/a | n/a (insufficient history) | -14.58% then -9.59% | FAIL: insufficient history (< 21 monthly bars)
TSM | Thu 2026-12-31 | 339.09 | 330.83 | 208.78 | 82.41 | above all 3 | -10.04% then -7.19% | FAIL: last 2 monthly bars not both green (-10.04% then -7.19%)
TWLO | Thu 2026-12-31 | 174.38 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -8.56% then -6.99% | FAIL: last 2 monthly bars not both green (-8.56% then -6.99%)
TXN | Thu 2026-12-31 | 283.62 | 226.48 | 198.17 | 112.06 | above all 3 | -5.45% then -0.29% | FAIL: last 2 monthly bars not both green (-5.45% then -0.29%)

Passing with caveat (200m SMA not yet defined — young listing, included on price > 20m > 50m): ANET, OKTA, PANW.

## Consolidated ledger (2018-01-01 to last completed week-end)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
LSCC | 1 | Fri 2018-03-16 | 6.16 | 6.25 | -1.38% | 13 | 91 days | Fri 2018-06-15 (recovered +8.72% above SMA) | -15.76% on Fri 2018-04-06 | ref 6.16 OK (sealed)
XLP | 2 | Fri 2018-04-20 | 50.49 | 51.48 | -1.93% | 11 | 77 days | Fri 2018-07-06 (recovered +0.80% above SMA) | -3.95% on Fri 2018-05-18 | ref 50.49 OK (sealed)
RSP | 3 | Fri 2020-03-13 | 90.52 | 98.36 | -7.97% | 11 | 77 days | Fri 2020-05-29 (recovered +1.87% above SMA) | -23.70% on Fri 2020-03-20 | ref 90.52 OK (sealed)
XLI | 4 | Fri 2020-03-13 | 62.94 | 71.03 | -11.39% | 12 | 84 days | Fri 2020-06-05 (recovered +4.82% above SMA) | -27.61% on Fri 2020-03-20 | ref 62.94 OK (sealed)
OKTA | 5 | Fri 2022-03-25 | 138.11 | 160.68 | -14.05% | 162 | 1134 days | Fri 2025-05-02 (recovered +2.13% above SMA) | -72.83% on Fri 2022-11-04 | ref 138.11 OK
LSCC | 6 | Fri 2024-06-07 | 60.77 | 62.64 | -2.98% | 37 | 259 days | Fri 2025-02-21 (recovered +2.20% above SMA) | -34.99% on Fri 2024-09-06 | ref 60.77 OK
LSCC | 7 | Fri 2025-02-28 | 62.34 | 65.37 | -4.64% | 26 | 182 days | Fri 2025-08-29 (recovered +2.65% above SMA) | -40.42% on Fri 2025-04-04 | ref 62.34 OK
XLV | 8 | Fri 2025-05-09 | 132.68 | 136.49 | -2.79% | 15 | 105 days | Fri 2025-08-22 (recovered +1.13% above SMA) | -4.69% on Fri 2025-08-08 | ref 132.68 OK
OKTA | 9 | Fri 2025-05-30 | 103.17 | 107.95 | -4.43% | 28 | 196 days | Fri 2025-12-12 (recovered +1.99% above SMA) | -12.54% on Fri 2025-11-21 | ref 103.17 OK
OKTA | 10 | Fri 2026-02-20 | 74.29 | 85.07 | -12.67% | 13 | 91 days | Fri 2026-05-22 (recovered +10.03% above SMA) | -25.36% on Fri 2026-04-10 | ref 74.29 OK

## ONGOING 200-week episodes (passing tickers, completed weeks only)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No passing ticker is below its 200w SMA as of the last completed week.

## Current 200-week status (completed weeks)

Ticker | Last week-end | Close | 200w SMA | Gap now | Price vs 200w | Gate verdict
--- | --- | --- | --- | --- | --- | ---
XLP | 2026-12-24 | 87.88 | 79.23 | +10.92% | above | PASS
RSP | 2026-12-24 | 213.32 | 177.60 | +20.11% | above | PASS
SOXX | 2026-12-24 | 135.67 | 91.47 | +48.32% | above | PASS
QQQ | 2026-12-24 | 662.52 | 516.53 | +28.26% | above | PASS
ACWI | 2026-12-24 | 148.71 | 122.85 | +21.05% | above | PASS
VTI | 2026-12-24 | 356.39 | 289.43 | +23.14% | above | PASS
XLK | 2026-12-24 | 162.99 | 122.45 | +33.11% | above | PASS
SPYM | 2026-12-24 | 85.07 | 68.91 | +23.46% | above | PASS
XLV | 2026-12-24 | 179.66 | 145.84 | +23.19% | above | PASS
XLI | 2026-12-24 | 165.39 | 137.87 | +19.96% | above | PASS
AAPL | 2026-12-24 | 337.33 | 232.17 | +45.29% | above | FAIL: last 2 monthly bars not both green (+2.72% then -4.71%)
ALAB | 2026-12-24 | 193.04 | insufficient history (145 completed weekly bars; need 200+) | n/a | n/a | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-15.25% then -11.95%)
AMAT | 2026-12-24 | 286.24 | 238.06 | +20.24% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.99% then -13.69%)
AMD | 2026-12-24 | 466.37 | 210.57 | +121.48% | above | FAIL: last 2 monthly bars not both green (-15.26% then +9.02%)
ANET | 2026-12-24 | 228.02 | 104.56 | +118.07% | above | PASS
AVGO | 2026-12-24 | 386.85 | 222.82 | +73.62% | above | FAIL: last 2 monthly bars not both green (-0.55% then +19.29%)
BSY | 2026-12-24 | 35.93 | 45.45 | -20.94% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+2.37% then -14.19%)
CDNS | 2026-12-24 | 268.19 | 291.11 | -7.87% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-6.40% then -12.62%)
CHYM | 2026-12-24 | 32.75 | insufficient history (81 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
CRWD | 2026-12-24 | 269.57 | 103.93 | +159.38% | above | FAIL: last 2 monthly bars not both green (-6.07% then +14.59%)
CSCO | 2026-12-24 | 134.31 | 68.03 | +97.44% | above | FAIL: last 2 monthly bars not both green (-6.10% then +36.87%)
DDOG | 2026-12-24 | 200.73 | 137.55 | +45.93% | above | FAIL: last 2 monthly bars not both green (-27.38% then +17.48%)
DELL | 2026-12-24 | 357.60 | 158.21 | +126.03% | above | FAIL: last 2 monthly bars not both green (-22.60% then +8.89%)
ENTG | 2026-12-24 | 139.45 | 110.87 | +25.77% | above | FAIL: last 2 monthly bars not both green (-5.22% then -4.70%)
FTNT | 2026-12-24 | 213.67 | 90.45 | +136.22% | above | PASS
GLW | 2026-12-24 | 102.44 | 70.73 | +44.84% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-11.93% then -5.67%)
IBM | 2026-12-24 | 279.22 | 216.09 | +29.22% | above | FAIL: last 2 monthly bars not both green (-4.88% then +13.86%)
IOT | 2026-12-24 | 44.67 | 35.70 | +25.12% | above | FAIL: last 2 monthly bars not both green (-3.78% then +10.35%)
LRCX | 2026-12-24 | 172.29 | 132.45 | +30.08% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-17.16% then -13.02%)
LSCC | 2026-12-24 | 175.84 | 79.79 | +120.39% | above | PASS
MDB | 2026-12-24 | 281.72 | 310.81 | -9.36% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.10% then -14.08%)
MSFT | 2026-12-24 | 457.31 | 417.85 | +9.44% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-6.65% then -6.14%)
MU | 2026-12-24 | 680.03 | 265.55 | +156.09% | above | FAIL: last 2 monthly bars not both green (-21.96% then -1.51%)
NVDA | 2026-12-24 | 134.85 | 127.10 | +6.10% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-25.45% then -11.60%)
OKTA | 2026-12-24 | 248.97 | 99.74 | +149.63% | above | PASS
ORCL | 2026-12-24 | 111.04 | 152.48 | -27.18% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-15.48% then +0.54%)
PANW | 2026-12-24 | 514.17 | 192.84 | +166.63% | above | PASS
PLTR | 2026-12-24 | 210.54 | 88.42 | +138.12% | above | FAIL: last 2 monthly bars not both green (-8.54% then +25.03%)
SKHY | 2026-12-24 | 115.24 | insufficient history (25 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-12-24 | 339.09 | 223.11 | +51.98% | above | FAIL: last 2 monthly bars not both green (-10.04% then -7.19%)
TWLO | 2026-12-24 | 174.38 | 109.53 | +59.21% | above | FAIL: last 2 monthly bars not both green (-8.56% then -6.99%)
TXN | 2026-12-24 | 283.62 | 200.85 | +41.21% | above | FAIL: last 2 monthly bars not both green (-5.45% then -0.29%)

