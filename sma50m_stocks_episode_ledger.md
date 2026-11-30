# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2026-11-30; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Mon 2026-11-30 | 354.48 | 265.48 | 219.42 | 87.42 | above all 3 | +5.10% then +3.49% | PASS
AMAT | Mon 2026-11-30 | 336.88 | 319.75 | 221.83 | 87.42 | above all 3 | +11.56% then -23.72% | FAIL: last 2 monthly bars not both green (+11.56% then -23.72%)
AMD | Mon 2026-11-30 | 431.65 | 289.83 | 188.58 | 69.69 | above all 3 | +29.96% then -17.48% | FAIL: last 2 monthly bars not both green (+29.96% then -17.48%)
ANET | Mon 2026-11-30 | 181.93 | 141.11 | 93.88 | n/a | above 20m and 50m (no 200m yet) | +4.04% then -17.06% | FAIL: last 2 monthly bars not both green (+4.04% then -17.06%)
AVGO | Mon 2026-11-30 | 324.48 | 327.83 | 200.18 | 64.76 | below 20m | -5.17% then -7.15% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.17% then -7.15%)
CRWD | Mon 2026-11-30 | 232.95 | 144.29 | 92.67 | n/a | above 20m and 50m (no 200m yet) | +14.61% then -5.41% | FAIL: last 2 monthly bars not both green (+14.61% then -5.41%)
CSCO | Mon 2026-11-30 | 97.39 | 84.39 | 64.45 | 41.10 | above all 3 | -2.59% then -2.90% | FAIL: last 2 monthly bars not both green (-2.59% then -2.90%)
DELL | Mon 2026-11-30 | 329.00 | 227.31 | 139.59 | n/a | above 20m and 50m (no 200m yet) | +17.97% then -21.13% | FAIL: last 2 monthly bars not both green (+17.97% then -21.13%)
IBM | Mon 2026-11-30 | 246.60 | 263.49 | 206.84 | 143.83 | below 20m | -5.96% then +17.22% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.96% then +17.22%)
LRCX | Mon 2026-11-30 | 199.59 | 199.43 | 121.90 | 43.04 | above all 3 | +8.96% then -27.21% | FAIL: last 2 monthly bars not both green (+8.96% then -27.21%)
MSFT | Mon 2026-11-30 | 491.42 | 460.55 | 396.36 | 170.23 | above all 3 | +1.11% then +1.76% | PASS
MU | Mon 2026-11-30 | 686.60 | 453.09 | 230.51 | 83.18 | above all 3 | +11.10% then -16.93% | FAIL: last 2 monthly bars not both green (+11.10% then -16.93%)
NVDA | Mon 2026-11-30 | 149.77 | 181.16 | 113.88 | 32.16 | below 20m | +3.44% then -10.39% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+3.44% then -10.39%)
ORCL | Mon 2026-11-30 | 109.91 | 181.15 | 144.24 | 65.25 | below 20m, 50m | -7.93% then -4.83% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.93% then -4.83%)
PLTR | Mon 2026-11-30 | 171.48 | 151.90 | 76.28 | n/a | above 20m and 50m (no 200m yet) | +0.36% then -1.57% | FAIL: last 2 monthly bars not both green (+0.36% then -1.57%)
SKHY | Mon 2026-11-30 | 127.81 | n/a | n/a | n/a | n/a (insufficient history) | +11.89% then -18.97% | FAIL: insufficient history (< 21 monthly bars)
TSM | Mon 2026-11-30 | 366.34 | 320.86 | 202.84 | 80.63 | above all 3 | +9.84% then -10.97% | FAIL: last 2 monthly bars not both green (+9.84% then -10.97%)
TXN | Mon 2026-11-30 | 284.56 | 221.25 | 195.57 | 107.26 | above all 3 | +7.35% then +7.41% | PASS

Passing (included in all consolidated tables): AAPL, MSFT, TXN.

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
TXN | 2 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK

Consolidated 50m: 2 verified alerts across 3 of 18 stocks (15 removed — failed the pass rule).

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK

Post-recovery 50m consolidated: 1 verified alerts after Fri 2025-08-29; 15 tickers removed by the pass rule gate.

