# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2026-12-25; window 2018-01-01 → 2026-12-18 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Thu 2026-12-24 | 89.01 | 82.75 | 78.68 | 57.26 | above all 3 | — | PASS
RSP | Thu 2026-12-24 | 217.85 | 197.94 | 174.69 | 109.51 | above all 3 | — | PASS
SOXX | Thu 2026-12-24 | 141.76 | 124.28 | 86.71 | 35.42 | above all 3 | — | PASS
QQQ | Thu 2026-12-24 | 680.84 | 629.33 | 494.73 | 237.32 | above all 3 | — | PASS
ACWI | Thu 2026-12-24 | 151.95 | 143.85 | 119.54 | 78.35 | above all 3 | — | PASS
VTI | Thu 2026-12-24 | 364.72 | 339.05 | 280.94 | 162.50 | above all 3 | — | PASS
XLK | Thu 2026-12-24 | 167.56 | 152.18 | 117.09 | 53.15 | above all 3 | — | PASS
SPYM | Thu 2026-12-24 | 87.07 | 80.99 | 66.83 | 37.85 | above all 3 | — | PASS
XLV | Thu 2026-12-24 | 181.48 | 152.85 | 144.68 | 92.07 | above all 3 | — | PASS
XLI | Thu 2026-12-24 | 169.66 | 161.86 | 134.32 | 79.76 | above all 3 | — | PASS
AAPL | Thu 2026-12-24 | 345.67 | 272.08 | 223.73 | 94.01 | above all 3 | +3.49% then +2.72% | PASS
ALAB | Thu 2026-12-24 | 207.05 | 205.68 | n/a | n/a | above 20m and 50m (no 200m yet) | -27.33% then -15.25% | FAIL: insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | Thu 2026-12-24 | 297.52 | 329.08 | 226.82 | 88.73 | below 20m | -23.72% then -14.99% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Thu 2026-12-24 | 481.10 | 306.08 | 195.86 | 69.10 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Thu 2026-12-24 | 234.54 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Thu 2026-12-24 | 398.38 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | Thu 2026-12-24 | 37.01 | 41.48 | 44.95 | n/a | below 20m, 50m | +28.01% then +2.37% | FAIL: price below 20m SMA; price below 50m SMA
CDNS | Thu 2026-12-24 | 279.62 | 326.08 | 280.56 | 107.11 | below 20m, 50m | -0.70% then -6.40% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | Thu 2026-12-24 | 34.01 | n/a | n/a | n/a | n/a (insufficient history) | +4.92% then +20.43% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Thu 2026-12-24 | 259.64 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Thu 2026-12-24 | 133.23 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | Thu 2026-12-24 | 196.83 | 170.82 | 132.54 | n/a | above 20m and 50m (no 200m yet) | -14.09% then -27.38% | FAIL: last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | Thu 2026-12-24 | 369.71 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | Thu 2026-12-24 | 143.93 | 113.65 | 107.70 | 53.41 | above all 3 | +0.21% then -5.22% | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | Thu 2026-12-24 | 202.14 | 111.55 | 86.21 | 33.03 | above all 3 | -23.88% then +6.13% | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | Thu 2026-12-24 | 107.11 | 114.14 | 67.86 | 35.36 | below 20m | -19.80% then -11.93% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | Thu 2026-12-24 | 284.53 | 263.32 | 209.37 | 164.23 | above all 3 | +17.22% then -4.88% | FAIL: last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | Thu 2026-12-24 | 43.14 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | +10.33% then -3.78% | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | Thu 2026-12-24 | 179.05 | 205.70 | 125.13 | 44.82 | below 20m | -27.21% then -17.16% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | Thu 2026-12-24 | 185.40 | 90.65 | 77.51 | 31.08 | above all 3 | -25.99% then +23.06% | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | Thu 2026-12-24 | 282.11 | 311.70 | 302.02 | n/a | below 20m, 50m | +1.25% then -7.10% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | Thu 2026-12-24 | 466.63 | 466.14 | 401.44 | 175.08 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Thu 2026-12-24 | 760.19 | 483.27 | 243.32 | 85.39 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Thu 2026-12-24 | 141.83 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | Thu 2026-12-24 | 230.47 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | -0.42% then +3.82% | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | Thu 2026-12-24 | 120.04 | 179.69 | 145.22 | 70.89 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | Thu 2026-12-24 | 500.95 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | -7.91% then +10.41% | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | Thu 2026-12-24 | 208.16 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Thu 2026-12-24 | 124.43 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Thu 2026-12-24 | 348.11 | 330.83 | 208.78 | 82.41 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | Thu 2026-12-24 | 176.22 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -29.89% then -8.56% | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | Thu 2026-12-24 | 293.69 | 226.48 | 198.17 | 112.06 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

Passing (included in all consolidated tables): XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI, AAPL.

## Consolidated ledger (2018-01-01 to last completed week-end)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | 1 | Fri 2018-04-20 | 50.49 | 51.48 | -1.93% | 11 | 77 days | Fri 2018-07-06 (recovered +0.80% above SMA) | -3.95% on Fri 2018-05-18 | ref 50.49 OK (sealed)
RSP | 2 | Fri 2020-03-13 | 90.52 | 98.36 | -7.97% | 11 | 77 days | Fri 2020-05-29 (recovered +1.87% above SMA) | -23.70% on Fri 2020-03-20 | ref 90.52 OK (sealed)
XLI | 3 | Fri 2020-03-13 | 62.94 | 71.03 | -11.39% | 12 | 84 days | Fri 2020-06-05 (recovered +4.82% above SMA) | -27.61% on Fri 2020-03-20 | ref 62.94 OK (sealed)
XLV | 4 | Fri 2025-05-09 | 132.68 | 136.49 | -2.79% | 15 | 105 days | Fri 2025-08-22 (recovered +1.13% above SMA) | -4.69% on Fri 2025-08-08 | ref 132.68 OK

## ONGOING 200-week episodes (passing tickers, completed weeks only)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No passing ticker is below its 200w SMA as of the last completed week.

## Current 200-week status (completed weeks)

Ticker | Last week-end | Close | 200w SMA | Gap now | Price vs 200w | Gate verdict
--- | --- | --- | --- | --- | --- | ---
XLP | 2026-12-18 | 89.01 | 79.14 | +12.46% | above | PASS
RSP | 2026-12-18 | 217.85 | 177.25 | +22.91% | above | PASS
SOXX | 2026-12-18 | 141.76 | 90.99 | +55.80% | above | PASS
QQQ | 2026-12-18 | 680.84 | 514.58 | +32.31% | above | PASS
ACWI | 2026-12-18 | 151.95 | 122.53 | +24.01% | above | PASS
VTI | 2026-12-18 | 364.72 | 288.60 | +26.38% | above | PASS
XLK | 2026-12-18 | 167.56 | 121.95 | +37.40% | above | PASS
SPYM | 2026-12-18 | 87.07 | 68.71 | +26.73% | above | PASS
XLV | 2026-12-18 | 181.48 | 145.57 | +24.67% | above | PASS
XLI | 2026-12-18 | 169.66 | 137.52 | +23.37% | above | PASS
AAPL | 2026-12-18 | 345.67 | 231.17 | +49.53% | above | PASS
ALAB | 2026-12-18 | 207.05 | insufficient history (144 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | 2026-12-18 | 297.52 | 237.13 | +25.47% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | 2026-12-18 | 481.10 | 208.55 | +130.69% | above | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | 2026-12-18 | 234.54 | 103.56 | +126.48% | above | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | 2026-12-18 | 398.38 | 221.11 | +80.17% | above | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | 2026-12-18 | 37.01 | 45.46 | -18.59% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA
CDNS | 2026-12-18 | 279.62 | 290.68 | -3.80% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | 2026-12-18 | 34.01 | insufficient history (80 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
CRWD | 2026-12-18 | 259.64 | 102.78 | +152.62% | above | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | 2026-12-18 | 133.23 | 67.60 | +97.08% | above | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | 2026-12-18 | 196.83 | 136.95 | +43.72% | above | FAIL: last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | 2026-12-18 | 369.71 | 156.57 | +136.13% | above | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | 2026-12-18 | 143.93 | 110.57 | +30.17% | above | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | 2026-12-18 | 202.14 | 89.74 | +125.26% | above | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | 2026-12-18 | 107.11 | 70.36 | +52.22% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | 2026-12-18 | 284.53 | 215.32 | +32.14% | above | FAIL: last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | 2026-12-18 | 43.14 | 35.57 | +21.29% | above | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | 2026-12-18 | 179.05 | 131.79 | +35.86% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | 2026-12-18 | 185.40 | 79.27 | +133.88% | above | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | 2026-12-18 | 282.11 | 310.43 | -9.12% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | 2026-12-18 | 466.63 | 416.76 | +11.97% | above | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | 2026-12-18 | 760.19 | 262.04 | +190.11% | above | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | 2026-12-18 | 141.83 | 126.51 | +12.11% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | 2026-12-18 | 230.47 | 98.95 | +132.93% | above | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | 2026-12-18 | 120.04 | 152.32 | -21.19% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | 2026-12-18 | 500.95 | 190.80 | +162.55% | above | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | 2026-12-18 | 208.16 | 87.42 | +138.12% | above | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | 2026-12-18 | 124.43 | insufficient history (24 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-12-18 | 348.11 | 221.81 | +56.94% | above | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | 2026-12-18 | 176.22 | 108.97 | +61.72% | above | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | 2026-12-18 | 293.69 | 200.23 | +46.68% | above | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

