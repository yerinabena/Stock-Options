# 50-month SMA episode ledger — all stocks (saved artifact)

Generated 2026-11-29; window 2018-01-01 to date. Crossing = month-end close falls below its 50-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Month-end closes derived from the validated Yahoo daily series; drift-guard sealed baseline verification throughout.

## Removed from analysis — FAILED the 20m > 50m > 200m rule

Rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack. A ticker whose price is below any of them is REMOVED from every consolidated table below until the price is back above the stack; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | Failed conditions
--- | --- | --- | ---
AVGO | Fri 2026-11-27 | 312.34 | price below 20m SMA
IBM | Fri 2026-11-27 | 248.08 | price below 20m SMA
LRCX | Fri 2026-11-27 | 192.69 | price below 20m SMA
NVDA | Fri 2026-11-27 | 150.49 | price below 20m SMA
ORCL | Fri 2026-11-27 | 107.13 | price below 20m SMA; price below 50m SMA
SKHY | Fri 2026-11-27 | 119.50 | insufficient history (< 21 monthly bars)

Passing with caveat (200m SMA not yet defined — young listing, included on price > 20m > 50m): ANET, CRWD, DELL, PLTR.

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
CSCO | 1 | Tue 2020-03-31 | 39.31 | 39.90 | -1.49% | 1 | 30 days | Thu 2020-04-30 (recovered +5.35% above SMA) | -1.49% on Tue 2020-03-31 | ref 39.31 OK (sealed)
ANET | 2 | Wed 2020-09-30 | 12.93 | 13.08 | -1.15% | 2 | 61 days | Mon 2020-11-30 (recovered +25.54% above SMA) | -1.42% on Fri 2020-10-30 | ref 12.93 OK (sealed)
CSCO | 3 | Wed 2020-09-30 | 39.39 | 41.81 | -5.78% | 2 | 61 days | Mon 2020-11-30 (recovered +2.13% above SMA) | -14.31% on Fri 2020-10-30 | ref 39.39 OK (sealed)
CSCO | 4 | Tue 2022-05-31 | 45.05 | 48.61 | -7.32% | 6 | 183 days | Wed 2022-11-30 (recovered +2.32% above SMA) | -17.73% on Fri 2022-09-30 | ref 45.05 OK
MU | 5 | Thu 2022-06-30 | 55.28 | 58.79 | -5.96% | 1 | 29 days | Fri 2022-07-29 (recovered +5.08% above SMA) | -5.96% on Thu 2022-06-30 | ref 55.28 OK
MU | 6 | Wed 2022-08-31 | 56.53 | 58.95 | -4.11% | 5 | 153 days | Tue 2023-01-31 (recovered +0.74% above SMA) | -15.89% on Fri 2022-12-30 | ref 56.53 OK
AMD | 7 | Fri 2022-09-30 | 63.36 | 67.79 | -6.53% | 2 | 61 days | Wed 2022-11-30 (recovered +11.82% above SMA) | -12.30% on Mon 2022-10-31 | ref 63.36 OK
DELL | 8 | Fri 2022-09-30 | 34.17 | 36.35 | -6.01% | 1 | 31 days | Mon 2022-10-31 (recovered +4.97% above SMA) | -6.01% on Fri 2022-09-30 | ref 34.17 OK
TSM | 9 | Fri 2022-09-30 | 68.56 | 76.83 | -10.77% | 2 | 61 days | Wed 2022-11-30 (recovered +6.43% above SMA) | -20.26% on Mon 2022-10-31 | ref 68.56 OK
AMD | 10 | Fri 2022-12-30 | 64.77 | 70.35 | -7.94% | 1 | 32 days | Tue 2023-01-31 (recovered +5.21% above SMA) | -7.94% on Fri 2022-12-30 | ref 64.77 OK
CSCO | 11 | Fri 2022-12-30 | 47.64 | 48.63 | -2.04% | 1 | 32 days | Tue 2023-01-31 (recovered +0.05% above SMA) | -2.04% on Fri 2022-12-30 | ref 47.64 OK
TSM | 12 | Fri 2022-12-30 | 74.49 | 78.69 | -5.34% | 1 | 32 days | Tue 2023-01-31 (recovered +16.21% above SMA) | -5.34% on Fri 2022-12-30 | ref 74.49 OK
MU | 13 | Tue 2023-02-28 | 57.82 | 60.38 | -4.24% | 2 | 59 days | Fri 2023-04-28 (recovered +5.00% above SMA) | -4.24% on Tue 2023-02-28 | ref 57.82 OK
CSCO | 14 | Fri 2023-04-28 | 47.25 | 48.76 | -3.09% | 1 | 33 days | Wed 2023-05-31 (recovered +2.05% above SMA) | -3.09% on Fri 2023-04-28 | ref 47.25 OK
TSM | 15 | Fri 2023-09-29 | 86.90 | 88.30 | -1.58% | 2 | 62 days | Thu 2023-11-30 (recovered +7.90% above SMA) | -3.21% on Tue 2023-10-31 | ref 86.90 OK
TXN | 16 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
TXN | 17 | Wed 2024-01-31 | 160.12 | 163.32 | -1.96% | 1 | 29 days | Thu 2024-02-29 (recovered +1.97% above SMA) | -1.96% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 18 | Tue 2024-04-30 | 46.98 | 49.08 | -4.27% | 4 | 122 days | Fri 2024-08-30 (recovered +2.28% above SMA) | -5.53% on Fri 2024-05-31 | ref 46.98 OK
AMD | 19 | Fri 2025-02-28 | 99.86 | 113.38 | -11.92% | 4 | 122 days | Mon 2025-06-30 (recovered +22.51% above SMA) | -14.59% on Wed 2025-04-30 | ref 99.86 OK
MU | 20 | Wed 2025-04-30 | 76.95 | 80.09 | -3.91% | 1 | 30 days | Fri 2025-05-30 (recovered +17.77% above SMA) | -3.91% on Wed 2025-04-30 | ref 76.95 OK
TXN | 21 | Wed 2025-04-30 | 160.05 | 179.30 | -10.74% | 1 | 30 days | Fri 2025-05-30 (recovered +2.05% above SMA) | -10.74% on Wed 2025-04-30 | ref 160.05 OK
TXN | 22 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK
MSFT | 23 | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK

Consolidated 50m: 23 verified alerts across 12 of 18 stocks (6 removed — failed the 20m > 50m > 200m rule), 6 noise episode(s) excluded (noise table unfiltered, informational).

50m noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | ---
AMAT | — | Fri 2022-09-30 | 81.93 | 82.06 | -0.16% | 1 | 31 days | Mon 2022-10-31 (recovered +6.42% above SMA) | -0.16% on Fri 2022-09-30 | ref 81.93 OK
CSCO | — | Tue 2023-02-28 | 48.42 | 48.75 | -0.67% | 1 | 31 days | Fri 2023-03-31 (recovered +7.03% above SMA) | -0.67% on Tue 2023-02-28 | ref 48.42 OK
CSCO | — | Thu 2023-11-30 | 48.38 | 48.69 | -0.64% | 1 | 29 days | Fri 2023-12-29 (recovered +3.63% above SMA) | -0.64% on Thu 2023-11-30 | ref 48.38 OK
CSCO | — | Thu 2024-02-29 | 48.37 | 48.86 | -1.00% | 1 | 28 days | Thu 2024-03-28 (recovered +1.99% above SMA) | -1.00% on Thu 2024-02-29 | ref 48.37 OK
AMAT | — | Mon 2025-03-31 | 145.12 | 145.49 | -0.25% | 1 | 30 days | Wed 2025-04-30 (recovered +3.13% above SMA) | -0.25% on Mon 2025-03-31 | ref 145.12 OK
MSFT | — | Tue 2026-03-31 | 370.17 | 370.71 | -0.15% | 1 | 30 days | Thu 2026-04-30 (recovered +9.36% above SMA) | -0.15% on Tue 2026-03-31 | ref 370.17 OK

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 9 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK
MSFT | 2 | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK

Post-recovery 50m consolidated: 2 verified alerts, 1 noise episode(s) excluded after Fri 2025-08-29; 6 tickers removed by the 20m > 50m > 200m rule gate.

