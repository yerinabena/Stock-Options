# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2026-12-11; window 2018-01-01 → 2026-12-04 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2026-12-11 | 89.73 | 82.75 | 78.68 | 57.26 | above all 3 | — | PASS
RSP | Fri 2026-12-11 | 212.16 | 197.94 | 174.69 | 109.51 | above all 3 | — | PASS
SOXX | Fri 2026-12-11 | 132.86 | 124.28 | 86.71 | 35.42 | above all 3 | — | PASS
QQQ | Fri 2026-12-11 | 639.54 | 629.33 | 494.73 | 237.32 | above all 3 | — | PASS
ACWI | Fri 2026-12-11 | 146.68 | 143.85 | 119.54 | 78.35 | above all 3 | — | PASS
VTI | Fri 2026-12-11 | 348.44 | 339.05 | 280.94 | 162.50 | above all 3 | — | PASS
XLK | Fri 2026-12-11 | 155.86 | 152.18 | 117.09 | 53.15 | above all 3 | — | PASS
SPYM | Fri 2026-12-11 | 82.74 | 80.99 | 66.83 | 37.85 | above all 3 | — | PASS
XLV | Fri 2026-12-11 | 179.67 | 152.85 | 144.68 | 92.07 | above all 3 | — | PASS
XLI | Fri 2026-12-11 | 163.38 | 161.86 | 134.32 | 79.76 | above all 3 | — | PASS
AAPL | Fri 2026-12-11 | 339.56 | 272.08 | 223.73 | 94.01 | above all 3 | +3.49% then +2.72% | PASS
ALAB | Fri 2026-12-11 | 183.06 | 205.68 | n/a | n/a | below 20m | -27.33% then -15.25% | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | Fri 2026-12-11 | 307.58 | 329.08 | 226.82 | 88.73 | below 20m | -23.72% then -14.99% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Fri 2026-12-11 | 415.09 | 306.08 | 195.86 | 69.10 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Fri 2026-12-11 | 188.44 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Fri 2026-12-11 | 346.08 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | Fri 2026-12-11 | 40.20 | 41.48 | 44.95 | n/a | below 20m, 50m | +28.01% then +2.37% | FAIL: price below 20m SMA; price below 50m SMA
CDNS | Fri 2026-12-11 | 300.60 | 326.08 | 280.56 | 107.11 | below 20m | -0.70% then -6.40% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | Fri 2026-12-11 | 34.12 | n/a | n/a | n/a | n/a (insufficient history) | +4.92% then +20.43% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Fri 2026-12-11 | 231.52 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Fri 2026-12-11 | 117.91 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | Fri 2026-12-11 | 167.04 | 170.82 | 132.54 | n/a | below 20m | -14.09% then -27.38% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | Fri 2026-12-11 | 297.95 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | Fri 2026-12-11 | 139.73 | 113.65 | 107.70 | 53.41 | above all 3 | +0.21% then -5.22% | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | Fri 2026-12-11 | 174.71 | 111.55 | 86.21 | 33.03 | above all 3 | -23.88% then +6.13% | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | Fri 2026-12-11 | 101.89 | 114.14 | 67.86 | 35.36 | below 20m | -19.80% then -11.93% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | Fri 2026-12-11 | 274.76 | 263.32 | 209.37 | 164.23 | above all 3 | +17.22% then -4.88% | FAIL: last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | Fri 2026-12-11 | 40.72 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | +10.33% then -3.78% | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | Fri 2026-12-11 | 181.00 | 205.70 | 125.13 | 44.82 | below 20m | -27.21% then -17.16% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | Fri 2026-12-11 | 146.51 | 90.65 | 77.51 | 31.08 | above all 3 | -25.99% then +23.06% | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | Fri 2026-12-11 | 252.21 | 311.70 | 302.02 | n/a | below 20m, 50m | +1.25% then -7.10% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | Fri 2026-12-11 | 441.14 | 466.14 | 401.44 | 175.08 | below 20m | +1.76% then -6.65% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Fri 2026-12-11 | 753.81 | 483.27 | 243.32 | 85.39 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Fri 2026-12-11 | 127.94 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | Fri 2026-12-11 | 195.51 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | -0.42% then +3.82% | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | Fri 2026-12-11 | 96.94 | 179.69 | 145.22 | 70.89 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | Fri 2026-12-11 | 442.57 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | -7.91% then +10.41% | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | Fri 2026-12-11 | 180.32 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Fri 2026-12-11 | 127.26 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Fri 2026-12-11 | 330.43 | 330.83 | 208.78 | 82.41 | below 20m | -10.97% then -10.04% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | Fri 2026-12-11 | 167.05 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -29.89% then -8.56% | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | Fri 2026-12-11 | 277.10 | 226.48 | 198.17 | 112.06 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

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
XLP | 2026-12-04 | 89.73 | 78.99 | +13.60% | above | PASS
RSP | 2026-12-04 | 212.16 | 176.62 | +20.12% | above | PASS
SOXX | 2026-12-04 | 132.86 | 90.04 | +47.56% | above | PASS
QQQ | 2026-12-04 | 639.54 | 511.00 | +25.16% | above | PASS
ACWI | 2026-12-04 | 146.68 | 121.96 | +20.28% | above | PASS
VTI | 2026-12-04 | 348.44 | 287.11 | +21.36% | above | PASS
XLK | 2026-12-04 | 155.86 | 121.03 | +28.78% | above | PASS
SPYM | 2026-12-04 | 82.74 | 68.34 | +21.07% | above | PASS
XLV | 2026-12-04 | 179.67 | 145.11 | +23.82% | above | PASS
XLI | 2026-12-04 | 163.38 | 136.90 | +19.34% | above | PASS
AAPL | 2026-12-04 | 339.56 | 229.31 | +48.08% | above | PASS
ALAB | 2026-12-04 | 183.06 | insufficient history (142 completed weekly bars; need 200+) | n/a | n/a | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | 2026-12-04 | 307.58 | 235.09 | +30.83% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | 2026-12-04 | 415.09 | 204.68 | +102.79% | above | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | 2026-12-04 | 188.44 | 101.82 | +85.07% | above | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | 2026-12-04 | 346.08 | 218.00 | +58.75% | above | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | 2026-12-04 | 40.20 | 45.47 | -11.58% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA
CDNS | 2026-12-04 | 300.60 | 289.45 | +3.85% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | 2026-12-04 | 34.12 | insufficient history (78 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
CRWD | 2026-12-04 | 231.52 | 100.62 | +130.09% | above | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | 2026-12-04 | 117.91 | 66.85 | +76.38% | above | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | 2026-12-04 | 167.04 | 135.91 | +22.90% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | 2026-12-04 | 297.95 | 153.72 | +93.82% | above | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | 2026-12-04 | 139.73 | 109.91 | +27.13% | above | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | 2026-12-04 | 174.71 | 88.52 | +97.36% | above | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | 2026-12-04 | 101.89 | 69.65 | +46.28% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | 2026-12-04 | 274.76 | 213.91 | +28.45% | above | FAIL: last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | 2026-12-04 | 40.72 | 35.30 | +15.34% | above | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | 2026-12-04 | 181.00 | 130.39 | +38.81% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | 2026-12-04 | 146.51 | 78.44 | +86.78% | above | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | 2026-12-04 | 252.21 | 309.93 | -18.62% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | 2026-12-04 | 441.14 | 414.91 | +6.32% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (+1.76% then -6.65%)
MU | 2026-12-04 | 753.81 | 254.82 | +195.82% | above | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | 2026-12-04 | 127.94 | 125.38 | +2.05% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | 2026-12-04 | 195.51 | 97.60 | +100.31% | above | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | 2026-12-04 | 96.94 | 152.11 | -36.26% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | 2026-12-04 | 442.57 | 187.00 | +136.67% | above | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | 2026-12-04 | 180.32 | 85.58 | +110.70% | above | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | 2026-12-04 | 127.26 | insufficient history (22 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-12-04 | 330.43 | 219.30 | +50.67% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | 2026-12-04 | 167.05 | 107.95 | +54.75% | above | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | 2026-12-04 | 277.10 | 199.11 | +39.17% | above | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

