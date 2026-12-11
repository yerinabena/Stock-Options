# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2026-12-11; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Fri 2026-12-11 | 339.46 | 272.08 | 223.73 | 89.19 | above all 3 | +3.49% then +2.72% | PASS
ALAB | Fri 2026-12-11 | 182.93 | 205.68 | n/a | n/a | below 20m | -27.33% then -15.25% | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | Fri 2026-12-11 | 307.58 | 329.08 | 226.82 | 89.05 | below 20m | -23.72% then -14.99% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Fri 2026-12-11 | 414.74 | 306.08 | 195.86 | 71.73 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Fri 2026-12-11 | 188.38 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Fri 2026-12-11 | 346.59 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | Fri 2026-12-11 | 40.21 | 41.48 | 44.95 | n/a | below 20m, 50m | +28.01% then +2.37% | FAIL: price below 20m SMA; price below 50m SMA
CDNS | Fri 2026-12-11 | 300.71 | 326.08 | 280.56 | 107.56 | below 20m | -0.70% then -6.40% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | Fri 2026-12-11 | 34.15 | n/a | n/a | n/a | n/a (insufficient history) | +4.92% then +20.43% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Fri 2026-12-11 | 231.60 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Fri 2026-12-11 | 117.85 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | Fri 2026-12-11 | 166.68 | 170.82 | 132.54 | n/a | below 20m | -14.09% then -27.38% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | Fri 2026-12-11 | 297.57 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | Fri 2026-12-11 | 139.87 | 113.65 | 107.70 | 53.41 | above all 3 | +0.21% then -5.22% | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | Fri 2026-12-11 | 174.94 | 111.55 | 86.21 | 33.03 | above all 3 | -23.88% then +6.13% | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | Fri 2026-12-11 | 101.83 | 114.14 | 67.86 | 35.97 | below 20m | -19.80% then -11.93% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | Fri 2026-12-11 | 274.77 | 263.32 | 209.37 | 144.89 | above all 3 | +17.22% then -4.88% | FAIL: last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | Fri 2026-12-11 | 40.83 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | +10.33% then -3.78% | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | Fri 2026-12-11 | 180.99 | 205.70 | 125.13 | 44.03 | below 20m | -27.21% then -17.16% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | Fri 2026-12-11 | 146.56 | 90.65 | 77.51 | 31.08 | above all 3 | -25.99% then +23.06% | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | Fri 2026-12-11 | 252.22 | 311.70 | 302.02 | n/a | below 20m, 50m | +1.25% then -7.10% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | Fri 2026-12-11 | 441.14 | 466.14 | 401.44 | 172.61 | below 20m | +1.76% then -6.65% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Fri 2026-12-11 | 752.99 | 483.27 | 243.32 | 86.54 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Fri 2026-12-11 | 127.89 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | Fri 2026-12-11 | 195.73 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | -0.42% then +3.82% | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | Fri 2026-12-11 | 96.93 | 179.69 | 145.22 | 65.78 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | Fri 2026-12-11 | 442.55 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | -7.91% then +10.41% | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | Fri 2026-12-11 | 180.15 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Fri 2026-12-11 | 127.10 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Fri 2026-12-11 | 330.37 | 330.83 | 208.78 | 82.41 | below 20m | -10.97% then -10.04% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | Fri 2026-12-11 | 166.82 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -29.89% then -8.56% | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | Fri 2026-12-11 | 276.91 | 226.48 | 198.17 | 108.64 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

Passing (included in all consolidated tables): AAPL.

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA on or after 2018-01-01.

Consolidated 50m: 0 verified alerts across 1 of 32 stocks (31 removed — failed the pass rule).

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA after Fri 2025-08-29.

Post-recovery 50m consolidated: 0 verified alerts after Fri 2025-08-29; 31 tickers removed by the pass rule gate.

