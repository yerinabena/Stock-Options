# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2026-12-02; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Tue 2026-12-01 | 351.19 | 272.08 | 223.73 | 89.19 | above all 3 | +3.49% then +2.72% | PASS
AMAT | Tue 2026-12-01 | 345.56 | 329.08 | 226.82 | 89.05 | above all 3 | -23.72% then -14.99% | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Tue 2026-12-01 | 463.70 | 306.08 | 195.86 | 71.73 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Tue 2026-12-01 | 195.71 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Tue 2026-12-01 | 341.86 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | Tue 2026-12-01 | 232.97 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Tue 2026-12-01 | 101.68 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | Tue 2026-12-01 | 353.01 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | Tue 2026-12-01 | 246.54 | 263.32 | 209.37 | 144.89 | below 20m | +17.22% then -4.88% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | Tue 2026-12-01 | 207.14 | 205.70 | 125.13 | 44.03 | above all 3 | -27.21% then -17.16% | FAIL: last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | Tue 2026-12-01 | 475.46 | 466.14 | 401.44 | 172.61 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Tue 2026-12-01 | 731.58 | 483.27 | 243.32 | 86.54 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Tue 2026-12-01 | 156.67 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | Tue 2026-12-01 | 109.23 | 179.69 | 145.22 | 65.78 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | Tue 2026-12-01 | 180.55 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Tue 2026-12-01 | 133.98 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Tue 2026-12-01 | 378.32 | 330.83 | 208.78 | 82.41 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | Tue 2026-12-01 | 295.00 | 226.48 | 198.17 | 108.64 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

Passing (included in all consolidated tables): AAPL.

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA on or after 2018-01-01.

Consolidated 50m: 0 verified alerts across 1 of 18 stocks (17 removed — failed the pass rule).

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA after Fri 2025-08-29.

Post-recovery 50m consolidated: 0 verified alerts after Fri 2025-08-29; 17 tickers removed by the pass rule gate.

