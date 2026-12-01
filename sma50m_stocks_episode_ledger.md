# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2026-12-01; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Mon 2026-11-30 | 354.00 | 265.49 | 219.42 | 87.42 | above all 3 | +3.49% then +2.72% | PASS
AMAT | Mon 2026-11-30 | 331.63 | 319.75 | 221.83 | 87.42 | above all 3 | -23.72% then -14.99% | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Mon 2026-11-30 | 427.78 | 289.83 | 188.58 | 69.69 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Mon 2026-11-30 | 182.13 | 141.11 | 93.88 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Mon 2026-11-30 | 324.30 | 327.83 | 200.18 | 64.76 | below 20m | -7.15% then -0.55% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | Mon 2026-11-30 | 235.24 | 144.29 | 92.67 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Mon 2026-11-30 | 98.13 | 84.39 | 64.45 | 41.10 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | Mon 2026-11-30 | 328.40 | 227.31 | 139.59 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | Mon 2026-11-30 | 245.24 | 263.49 | 206.84 | 143.83 | below 20m | +17.22% then -4.88% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | Mon 2026-11-30 | 198.08 | 199.43 | 121.90 | 43.04 | below 20m | -27.21% then -17.16% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | Mon 2026-11-30 | 487.20 | 460.55 | 396.36 | 170.23 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Mon 2026-11-30 | 690.46 | 453.09 | 230.51 | 83.18 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Mon 2026-11-30 | 152.55 | 181.16 | 113.88 | 32.16 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | Mon 2026-11-30 | 110.44 | 181.15 | 144.24 | 65.25 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | Mon 2026-11-30 | 168.39 | 151.90 | 76.28 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Mon 2026-11-30 | 127.46 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Mon 2026-11-30 | 365.37 | 320.86 | 202.84 | 80.63 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | Mon 2026-11-30 | 284.44 | 221.25 | 195.57 | 107.26 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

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

