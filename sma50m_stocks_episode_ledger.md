# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2026-11-30; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Fri 2026-11-27 | 358.54 | 265.48 | 219.42 | 87.42 | above all 3 | +5.10% then +3.49% | PASS
AMAT | Fri 2026-11-27 | 322.04 | 319.75 | 221.83 | 87.42 | above all 3 | +11.56% then -23.72% | FAIL: last 2 monthly bars not both green (+11.56% then -23.72%)
AMD | Fri 2026-11-27 | 424.54 | 289.83 | 188.58 | 69.69 | above all 3 | +29.96% then -17.48% | FAIL: last 2 monthly bars not both green (+29.96% then -17.48%)
ANET | Fri 2026-11-27 | 174.73 | 141.11 | 93.88 | n/a | above 20m and 50m (no 200m yet) | +4.04% then -17.06% | FAIL: last 2 monthly bars not both green (+4.04% then -17.06%)
AVGO | Fri 2026-11-27 | 312.34 | 327.83 | 200.18 | 64.76 | below 20m | -5.17% then -7.15% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.17% then -7.15%)
CRWD | Fri 2026-11-27 | 217.20 | 144.29 | 92.67 | n/a | above 20m and 50m (no 200m yet) | +14.61% then -5.41% | FAIL: last 2 monthly bars not both green (+14.61% then -5.41%)
CSCO | Fri 2026-11-27 | 97.04 | 84.39 | 64.45 | 41.10 | above all 3 | -2.59% then -2.90% | FAIL: last 2 monthly bars not both green (-2.59% then -2.90%)
DELL | Fri 2026-11-27 | 316.96 | 227.31 | 139.59 | n/a | above 20m and 50m (no 200m yet) | +17.97% then -21.13% | FAIL: last 2 monthly bars not both green (+17.97% then -21.13%)
IBM | Fri 2026-11-27 | 248.08 | 263.49 | 206.84 | 143.83 | below 20m | -5.96% then +17.22% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.96% then +17.22%)
LRCX | Fri 2026-11-27 | 192.69 | 199.43 | 121.90 | 43.04 | below 20m | +8.96% then -27.21% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+8.96% then -27.21%)
MSFT | Fri 2026-11-27 | 492.85 | 460.55 | 396.36 | 170.23 | above all 3 | +1.11% then +1.76% | PASS
MU | Fri 2026-11-27 | 646.95 | 453.09 | 230.51 | 83.18 | above all 3 | +11.10% then -16.93% | FAIL: last 2 monthly bars not both green (+11.10% then -16.93%)
NVDA | Fri 2026-11-27 | 150.49 | 181.16 | 113.88 | 32.16 | below 20m | +3.44% then -10.39% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+3.44% then -10.39%)
ORCL | Fri 2026-11-27 | 107.13 | 181.15 | 144.24 | 65.25 | below 20m, 50m | -7.93% then -4.83% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.93% then -4.83%)
PLTR | Fri 2026-11-27 | 172.17 | 151.90 | 76.28 | n/a | above 20m and 50m (no 200m yet) | +0.36% then -1.57% | FAIL: last 2 monthly bars not both green (+0.36% then -1.57%)
SKHY | Fri 2026-11-27 | 119.50 | n/a | n/a | n/a | n/a (insufficient history) | +11.89% then -18.97% | FAIL: insufficient history (< 21 monthly bars)
TSM | Fri 2026-11-27 | 353.34 | 320.86 | 202.84 | 80.63 | above all 3 | +9.84% then -10.97% | FAIL: last 2 monthly bars not both green (+9.84% then -10.97%)
TXN | Fri 2026-11-27 | 281.85 | 221.25 | 195.57 | 107.26 | above all 3 | +7.35% then +7.41% | PASS

Passing (included in all consolidated tables): AAPL, MSFT, TXN.

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
TXN | 2 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK

Consolidated 50m: 2 verified alerts across 3 of 18 stocks (15 removed — failed the pass rule), 26 noise episode(s) excluded (noise table unfiltered, informational).

50m noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | ---
CSCO | — | Tue 2020-03-31 | 39.31 | 39.90 | -1.49% | 1 | 30 days | Thu 2020-04-30 (recovered +5.35% above SMA) | -1.49% on Tue 2020-03-31 | ref 39.31 OK (sealed)
IBM | — | Mon 2022-02-28 | 122.51 | 128.28 | -4.50% | 1 | 31 days | Thu 2022-03-31 (recovered +1.77% above SMA) | -4.50% on Mon 2022-02-28 | ref 122.51 OK
MU | — | Thu 2022-06-30 | 55.28 | 58.79 | -5.96% | 1 | 29 days | Fri 2022-07-29 (recovered +5.08% above SMA) | -5.96% on Thu 2022-06-30 | ref 55.28 OK
AMAT | — | Fri 2022-09-30 | 81.93 | 82.06 | -0.16% | 1 | 31 days | Mon 2022-10-31 (recovered +6.42% above SMA) | -0.16% on Fri 2022-09-30 | ref 81.93 OK
DELL | — | Fri 2022-09-30 | 34.17 | 36.35 | -6.01% | 1 | 31 days | Mon 2022-10-31 (recovered +4.97% above SMA) | -6.01% on Fri 2022-09-30 | ref 34.17 OK
IBM | — | Fri 2022-09-30 | 118.81 | 126.73 | -6.25% | 1 | 31 days | Mon 2022-10-31 (recovered +9.15% above SMA) | -6.25% on Fri 2022-09-30 | ref 118.81 OK
LRCX | — | Fri 2022-09-30 | 36.60 | 38.16 | -4.08% | 1 | 31 days | Mon 2022-10-31 (recovered +4.81% above SMA) | -4.08% on Fri 2022-09-30 | ref 36.60 OK
NVDA | — | Fri 2022-09-30 | 12.14 | 12.33 | -1.58% | 1 | 31 days | Mon 2022-10-31 (recovered +8.29% above SMA) | -1.58% on Fri 2022-09-30 | ref 12.14 OK
ORCL | — | Fri 2022-09-30 | 61.07 | 63.70 | -4.13% | 1 | 31 days | Mon 2022-10-31 (recovered +21.44% above SMA) | -4.13% on Fri 2022-09-30 | ref 61.07 OK
AMD | — | Fri 2022-12-30 | 64.77 | 70.35 | -7.94% | 1 | 32 days | Tue 2023-01-31 (recovered +5.21% above SMA) | -7.94% on Fri 2022-12-30 | ref 64.77 OK
CSCO | — | Fri 2022-12-30 | 47.64 | 48.63 | -2.04% | 1 | 32 days | Tue 2023-01-31 (recovered +0.05% above SMA) | -2.04% on Fri 2022-12-30 | ref 47.64 OK
TSM | — | Fri 2022-12-30 | 74.49 | 78.69 | -5.34% | 1 | 32 days | Tue 2023-01-31 (recovered +16.21% above SMA) | -5.34% on Fri 2022-12-30 | ref 74.49 OK
CSCO | — | Tue 2023-02-28 | 48.42 | 48.75 | -0.67% | 1 | 31 days | Fri 2023-03-31 (recovered +7.03% above SMA) | -0.67% on Tue 2023-02-28 | ref 48.42 OK
MU | — | Tue 2023-02-28 | 57.82 | 60.38 | -4.24% | 2 | 59 days | Fri 2023-04-28 (recovered +5.00% above SMA) | -4.24% on Tue 2023-02-28 | ref 57.82 OK
CSCO | — | Fri 2023-04-28 | 47.25 | 48.76 | -3.09% | 1 | 33 days | Wed 2023-05-31 (recovered +2.05% above SMA) | -3.09% on Fri 2023-04-28 | ref 47.25 OK
IBM | — | Fri 2023-04-28 | 126.41 | 128.06 | -1.29% | 1 | 33 days | Wed 2023-05-31 (recovered +0.51% above SMA) | -1.29% on Fri 2023-04-28 | ref 126.41 OK
CSCO | — | Thu 2023-11-30 | 48.38 | 48.69 | -0.64% | 1 | 29 days | Fri 2023-12-29 (recovered +3.63% above SMA) | -0.64% on Thu 2023-11-30 | ref 48.38 OK
TXN | — | Wed 2024-01-31 | 160.12 | 163.32 | -1.96% | 1 | 29 days | Thu 2024-02-29 (recovered +1.97% above SMA) | -1.96% on Wed 2024-01-31 | ref 160.12 OK
CSCO | — | Thu 2024-02-29 | 48.37 | 48.86 | -1.00% | 1 | 28 days | Thu 2024-03-28 (recovered +1.99% above SMA) | -1.00% on Thu 2024-02-29 | ref 48.37 OK
AMAT | — | Mon 2025-03-31 | 145.12 | 145.49 | -0.25% | 1 | 30 days | Wed 2025-04-30 (recovered +3.13% above SMA) | -0.25% on Mon 2025-03-31 | ref 145.12 OK
MU | — | Wed 2025-04-30 | 76.95 | 80.09 | -3.91% | 1 | 30 days | Fri 2025-05-30 (recovered +17.77% above SMA) | -3.91% on Wed 2025-04-30 | ref 76.95 OK
TXN | — | Wed 2025-04-30 | 160.05 | 179.30 | -10.74% | 1 | 30 days | Fri 2025-05-30 (recovered +2.05% above SMA) | -10.74% on Wed 2025-04-30 | ref 160.05 OK
MSFT | — | Tue 2026-03-31 | 370.17 | 370.71 | -0.15% | 1 | 30 days | Thu 2026-04-30 (recovered +9.36% above SMA) | -0.15% on Tue 2026-03-31 | ref 370.17 OK
MSFT | — | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK
ORCL | — | Fri 2026-07-31 | 129.87 | 140.33 | -7.45% | 1 | 31 days | Mon 2026-08-31 (recovered +5.08% above SMA) | -7.45% on Fri 2026-07-31 | ref 129.87 OK
ORCL | — | Wed 2026-09-30 | 137.30 | 143.11 | -4.06% | 3 | 58 days so far | ONGOING as of Fri 2026-11-27 | -26.20% on Fri 2026-11-27 | ref 137.30 OK

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK

Post-recovery 50m consolidated: 1 verified alerts, 4 noise episode(s) excluded after Fri 2025-08-29; 15 tickers removed by the pass rule gate.

