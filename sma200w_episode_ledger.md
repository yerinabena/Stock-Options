# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2026-11-30; window 2018-01-01 → 2026-11-27 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2026-11-27 | 92.68 | 82.27 | 78.20 | 56.94 | above all 3 | — | PASS
RSP | Fri 2026-11-27 | 218.38 | 195.71 | 172.88 | 108.63 | above all 3 | — | PASS
SOXX | Fri 2026-11-27 | 134.07 | 120.52 | 84.67 | 34.76 | above all 3 | — | PASS
QQQ | Fri 2026-11-27 | 650.99 | 619.87 | 486.91 | 234.27 | above all 3 | — | PASS
ACWI | Fri 2026-11-27 | 150.58 | 142.09 | 118.07 | 77.81 | above all 3 | — | PASS
VTI | Fri 2026-11-27 | 359.40 | 334.74 | 277.31 | 160.99 | above all 3 | — | PASS
XLK | Fri 2026-11-27 | 160.15 | 149.25 | 115.04 | 52.40 | above all 3 | — | PASS
SPYM | Fri 2026-11-27 | 85.75 | 79.97 | 65.95 | 37.48 | above all 3 | — | PASS
XLV | Fri 2026-11-27 | 184.20 | 150.98 | 143.44 | 91.32 | above all 3 | — | PASS
XLI | Fri 2026-11-27 | 165.56 | 160.07 | 132.64 | 79.08 | above all 3 | — | PASS
AAPL | Fri 2026-11-27 | 358.54 | 265.48 | 219.42 | 92.17 | above all 3 | +5.10% then +3.49% | PASS
AMAT | Fri 2026-11-27 | 322.04 | 319.75 | 221.83 | 87.07 | above all 3 | +11.56% then -23.72% | FAIL: last 2 monthly bars not both green (+11.56% then -23.72%)
AMD | Fri 2026-11-27 | 424.54 | 289.83 | 188.58 | 67.00 | above all 3 | +29.96% then -17.48% | FAIL: last 2 monthly bars not both green (+29.96% then -17.48%)
ANET | Fri 2026-11-27 | 174.73 | 141.11 | 93.88 | n/a | above 20m and 50m (no 200m yet) | +4.04% then -17.06% | FAIL: last 2 monthly bars not both green (+4.04% then -17.06%)
AVGO | Fri 2026-11-27 | 312.34 | 327.83 | 200.18 | 64.76 | below 20m | -5.17% then -7.15% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.17% then -7.15%)
CRWD | Fri 2026-11-27 | 217.20 | 144.29 | 92.67 | n/a | above 20m and 50m (no 200m yet) | +14.61% then -5.41% | FAIL: last 2 monthly bars not both green (+14.61% then -5.41%)
CSCO | Fri 2026-11-27 | 97.04 | 84.39 | 64.45 | 41.10 | above all 3 | -2.59% then -2.90% | FAIL: last 2 monthly bars not both green (-2.59% then -2.90%)
DELL | Fri 2026-11-27 | 316.96 | 227.31 | 139.59 | n/a | above 20m and 50m (no 200m yet) | +17.97% then -21.13% | FAIL: last 2 monthly bars not both green (+17.97% then -21.13%)
IBM | Fri 2026-11-27 | 248.08 | 263.49 | 206.84 | 163.50 | below 20m | -5.96% then +17.22% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.96% then +17.22%)
LRCX | Fri 2026-11-27 | 192.69 | 199.43 | 121.90 | 43.82 | below 20m | +8.96% then -27.21% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+8.96% then -27.21%)
MSFT | Fri 2026-11-27 | 492.85 | 460.55 | 396.36 | 172.62 | above all 3 | +1.11% then +1.76% | PASS
MU | Fri 2026-11-27 | 646.95 | 453.09 | 230.51 | 81.93 | above all 3 | +11.10% then -16.93% | FAIL: last 2 monthly bars not both green (+11.10% then -16.93%)
NVDA | Fri 2026-11-27 | 150.49 | 181.16 | 113.88 | 32.16 | below 20m | +3.44% then -10.39% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+3.44% then -10.39%)
ORCL | Fri 2026-11-27 | 107.13 | 181.15 | 144.24 | 70.38 | below 20m, 50m | -7.93% then -4.83% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.93% then -4.83%)
PLTR | Fri 2026-11-27 | 172.17 | 151.90 | 76.28 | n/a | above 20m and 50m (no 200m yet) | +0.36% then -1.57% | FAIL: last 2 monthly bars not both green (+0.36% then -1.57%)
SKHY | Fri 2026-11-27 | 119.50 | n/a | n/a | n/a | n/a (insufficient history) | +11.89% then -18.97% | FAIL: insufficient history (< 21 monthly bars)
TSM | Fri 2026-11-27 | 353.34 | 320.86 | 202.84 | 80.63 | above all 3 | +9.84% then -10.97% | FAIL: last 2 monthly bars not both green (+9.84% then -10.97%)
TXN | Fri 2026-11-27 | 281.85 | 221.25 | 195.57 | 110.53 | above all 3 | +7.35% then +7.41% | PASS

Passing (included in all consolidated tables): XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI, AAPL, MSFT, TXN.

## Consolidated ledger (2018-01-01 to last completed week-end)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | 1 | Fri 2018-04-20 | 50.49 | 51.48 | -1.93% | 11 | 77 days | Fri 2018-07-06 (recovered +0.80% above SMA) | -3.95% on Fri 2018-05-18 | ref 50.49 OK (sealed)
ACWI | 2 | Fri 2018-12-21 | 62.29 | 63.60 | -2.06% | 1 | 7 days | Fri 2018-12-28 (recovered +0.37% above SMA) | -2.06% on Fri 2018-12-21 | ref 62.29 OK (sealed)
XLI | 3 | Fri 2018-12-21 | 62.25 | 63.74 | -2.34% | 1 | 7 days | Fri 2018-12-28 (recovered +0.00% above SMA) | -2.34% on Fri 2018-12-21 | no cross-source bar
XLP | 4 | Fri 2018-12-21 | 50.18 | 52.58 | -4.57% | 6 | 42 days | Fri 2019-02-01 (recovered +1.05% above SMA) | -4.57% on Fri 2018-12-21 | ref 50.18 OK (sealed)
ACWI | 5 | Fri 2020-03-13 | 64.02 | 68.79 | -6.94% | 8 | 56 days | Fri 2020-05-08 (recovered +0.22% above SMA) | -19.59% on Fri 2020-03-20 | ref 64.02 OK (sealed)
RSP | 6 | Fri 2020-03-13 | 90.52 | 98.36 | -7.97% | 11 | 77 days | Fri 2020-05-29 (recovered +1.87% above SMA) | -23.70% on Fri 2020-03-20 | ref 90.52 OK (sealed)
XLI | 7 | Fri 2020-03-13 | 62.94 | 71.03 | -11.39% | 12 | 84 days | Fri 2020-06-05 (recovered +4.82% above SMA) | -27.61% on Fri 2020-03-20 | no cross-source bar
SPYM | 8 | Fri 2020-03-20 | 27.08 | 30.98 | -12.58% | 3 | 20 days | Thu 2020-04-09 (recovered +5.19% above SMA) | -12.58% on Fri 2020-03-20 | ref 27.08 OK (sealed)
VTI | 9 | Fri 2020-03-20 | 115.19 | 135.35 | -14.89% | 3 | 20 days | Thu 2020-04-09 (recovered +2.71% above SMA) | -14.89% on Fri 2020-03-20 | ref 115.19 OK (sealed)
XLP | 10 | Fri 2020-03-20 | 50.40 | 55.47 | -9.14% | 3 | 20 days | Thu 2020-04-09 (recovered +4.74% above SMA) | -9.14% on Fri 2020-03-20 | ref 50.40 OK (sealed)
XLV | 11 | Fri 2020-03-20 | 79.09 | 84.25 | -6.12% | 1 | 7 days | Fri 2020-03-27 (recovered +0.80% above SMA) | -6.12% on Fri 2020-03-20 | ref 79.09 OK (sealed)
ACWI | 12 | Fri 2020-05-15 | 67.74 | 69.16 | -2.05% | 1 | 7 days | Fri 2020-05-22 (recovered +0.82% above SMA) | -2.05% on Fri 2020-05-15 | ref 67.74 OK (sealed)
XLI | 13 | Fri 2020-06-12 | 68.82 | 71.41 | -3.62% | 5 | 35 days | Fri 2020-07-17 (recovered +0.45% above SMA) | -7.49% on Fri 2020-06-26 | no cross-source bar
ACWI | 14 | Fri 2022-06-17 | 81.93 | 83.73 | -2.15% | 1 | 7 days | Fri 2022-06-24 (recovered +3.00% above SMA) | -2.15% on Fri 2022-06-17 | ref 81.93 OK
ACWI | 15 | Fri 2022-09-16 | 83.99 | 84.75 | -0.89% | 8 | 56 days | Fri 2022-11-11 (recovered +2.63% above SMA) | -8.68% on Fri 2022-10-14 | ref 83.99 OK
XLI | 16 | Fri 2022-09-23 | 84.75 | 85.78 | -1.20% | 4 | 28 days | Fri 2022-10-21 (recovered +2.96% above SMA) | -3.49% on Fri 2022-09-30 | ref 84.75 OK
QQQ | 17 | Fri 2022-09-30 | 267.26 | 272.42 | -1.89% | 3 | 21 days | Fri 2022-10-21 (recovered +0.48% above SMA) | -4.65% on Fri 2022-10-14 | ref 267.26 OK
SOXX | 18 | Fri 2022-09-30 | 35.41 | 36.56 | -3.14% | 4 | 28 days | Fri 2022-10-28 (recovered +0.43% above SMA) | -9.65% on Fri 2022-10-14 | ref 35.41 OK
VTI | 19 | Fri 2022-09-30 | 179.47 | 183.05 | -1.95% | 3 | 21 days | Fri 2022-10-21 (recovered +1.99% above SMA) | -2.23% on Fri 2022-10-14 | ref 179.47 OK
QQQ | 20 | Fri 2022-11-04 | 264.68 | 275.28 | -3.85% | 1 | 7 days | Fri 2022-11-11 (recovered +4.37% above SMA) | -3.85% on Fri 2022-11-04 | ref 264.68 OK
SOXX | 21 | Fri 2022-11-04 | 36.56 | 37.02 | -1.26% | 1 | 7 days | Fri 2022-11-11 (recovered +13.13% above SMA) | -1.26% on Fri 2022-11-04 | ref 36.56 OK
ACWI | 22 | Fri 2022-12-16 | 84.92 | 85.80 | -1.03% | 3 | 21 days | Fri 2023-01-06 (recovered +1.21% above SMA) | -1.23% on Fri 2022-12-30 | ref 84.92 OK
QQQ | 23 | Fri 2022-12-16 | 274.25 | 278.82 | -1.64% | 4 | 28 days | Fri 2023-01-13 (recovered +0.08% above SMA) | -4.82% on Fri 2022-12-30 | ref 274.25 OK
ACWI | 24 | Fri 2023-03-10 | 86.36 | 86.77 | -0.48% | 2 | 14 days | Fri 2023-03-24 (recovered +1.30% above SMA) | -0.48% on Fri 2023-03-10 | ref 86.36 OK
TXN | 25 | Fri 2023-09-15 | 162.62 | 163.39 | -0.47% | 13 | 91 days | Fri 2023-12-15 (recovered +2.08% above SMA) | -12.88% on Fri 2023-10-27 | ref 162.62 OK
XLP | 26 | Fri 2023-09-29 | 68.81 | 69.61 | -1.15% | 8 | 56 days | Fri 2023-11-24 (recovered +0.85% above SMA) | -4.46% on Fri 2023-10-27 | ref 68.81 OK
ACWI | 27 | Fri 2023-10-27 | 88.59 | 89.92 | -1.47% | 1 | 7 days | Fri 2023-11-03 (recovered +4.22% above SMA) | -1.47% on Fri 2023-10-27 | ref 88.59 OK
RSP | 28 | Fri 2023-10-27 | 133.66 | 136.56 | -2.12% | 1 | 7 days | Fri 2023-11-03 (recovered +3.59% above SMA) | -2.12% on Fri 2023-10-27 | ref 133.66 OK
TXN | 29 | Fri 2024-01-05 | 165.10 | 165.94 | -0.50% | 2 | 14 days | Fri 2024-01-19 (recovered +4.23% above SMA) | -0.82% on Fri 2024-01-12 | ref 165.10 OK
TXN | 30 | Fri 2024-01-26 | 164.09 | 166.93 | -1.70% | 5 | 35 days | Fri 2024-03-01 (recovered +1.64% above SMA) | -4.80% on Fri 2024-02-02 | ref 164.09 OK
TXN | 31 | Fri 2024-04-05 | 167.50 | 169.65 | -1.27% | 3 | 21 days | Fri 2024-04-26 (recovered +4.21% above SMA) | -6.09% on Fri 2024-04-19 | ref 167.50 OK
TXN | 32 | Fri 2025-03-14 | 176.42 | 178.68 | -1.27% | 1 | 7 days | Fri 2025-03-21 (recovered +0.19% above SMA) | -1.27% on Fri 2025-03-14 | ref 176.42 OK
TXN | 33 | Fri 2025-03-28 | 176.33 | 178.59 | -1.26% | 7 | 49 days | Fri 2025-05-16 (recovered +6.09% above SMA) | -17.17% on Fri 2025-04-11 | ref 176.33 OK
SOXX | 34 | Fri 2025-04-04 | 52.54 | 57.19 | -8.13% | 1 | 7 days | Fri 2025-04-11 (recovered +0.32% above SMA) | -8.13% on Fri 2025-04-04 | ref 52.54 OK
SOXX | 35 | Thu 2025-04-17 | 55.52 | 57.28 | -3.07% | 1 | 8 days | Fri 2025-04-25 (recovered +7.44% above SMA) | -3.07% on Thu 2025-04-17 | ref 55.52 OK
XLV | 36 | Fri 2025-05-09 | 132.68 | 136.49 | -2.79% | 15 | 105 days | Fri 2025-08-22 (recovered +1.13% above SMA) | -4.69% on Fri 2025-08-08 | ref 132.68 OK
TXN | 37 | Fri 2025-10-10 | 171.70 | 177.72 | -3.39% | 8 | 56 days | Fri 2025-12-05 (recovered +3.05% above SMA) | -10.09% on Fri 2025-11-14 | ref 171.70 OK
TXN | 38 | Fri 2025-12-19 | 176.29 | 177.27 | -0.55% | 2 | 14 days | Fri 2026-01-02 (recovered +0.11% above SMA) | -0.55% on Fri 2025-12-19 | ref 176.29 OK
MSFT | 39 | Fri 2026-03-27 | 356.77 | 378.24 | -5.68% | 3 | 21 days | Fri 2026-04-17 (recovered +11.20% above SMA) | -5.68% on Fri 2026-03-27 | ref 356.77 OK
MSFT | 40 | Thu 2026-06-18 | 379.40 | 386.61 | -1.86% | 2 | 14 days | Thu 2026-07-02 (recovered +0.69% above SMA) | -3.66% on Fri 2026-06-26 | ref 379.40 OK
MSFT | 41 | Fri 2026-07-24 | 381.70 | 389.87 | -2.10% | 1 | 7 days | Fri 2026-07-31 (recovered +18.84% above SMA) | -2.10% on Fri 2026-07-24 | ref 381.70 OK

## ONGOING 200-week episodes (passing tickers, completed weeks only)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No passing ticker is below its 200w SMA as of the last completed week.

Noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2018-03-23 | 50.86 | 51.34 | -0.94% | 1 | 6 days | Thu 2018-03-29 (recovered +2.43% above SMA) | -0.94% on Fri 2018-03-23 | no cross-source bar
RSP | Fri 2018-12-21 | 89.01 | 89.07 | -0.07% | 1 | 7 days | Fri 2018-12-28 (recovered +1.74% above SMA) | -0.07% on Fri 2018-12-21 | no cross-source bar
TXN | Fri 2020-03-20 | 97.60 | 97.84 | -0.24% | 1 | 7 days | Fri 2020-03-27 (recovered +2.52% above SMA) | -0.24% on Fri 2020-03-20 | no cross-source bar
RSP | Fri 2020-06-26 | 98.44 | 99.25 | -0.82% | 1 | 6 days | Thu 2020-07-02 (recovered +2.91% above SMA) | -0.82% on Fri 2020-06-26 | no cross-source bar
XLI | Fri 2020-07-31 | 71.73 | 71.81 | -0.12% | 1 | 7 days | Fri 2020-08-07 (recovered +4.49% above SMA) | -0.12% on Fri 2020-07-31 | no cross-source bar
SPYM | Fri 2022-09-30 | 41.99 | 42.12 | -0.30% | 1 | 7 days | Fri 2022-10-07 (recovered +1.15% above SMA) | -0.30% on Fri 2022-09-30 | ref 41.99 OK
SPYM | Fri 2022-10-14 | 42.05 | 42.23 | -0.44% | 1 | 7 days | Fri 2022-10-21 (recovered +4.01% above SMA) | -0.44% on Fri 2022-10-14 | ref 42.05 OK
TXN | Fri 2022-10-14 | 148.34 | 149.24 | -0.61% | 1 | 7 days | Fri 2022-10-21 (recovered +6.77% above SMA) | -0.61% on Fri 2022-10-14 | ref 148.34 OK
XLV | Fri 2025-04-04 | 135.28 | 136.23 | -0.70% | 1 | 7 days | Fri 2025-04-11 (recovered +0.42% above SMA) | -0.70% on Fri 2025-04-04 | ref 135.28 OK
XLV | Thu 2025-04-17 | 135.49 | 136.35 | -0.63% | 1 | 8 days | Fri 2025-04-25 (recovered +1.20% above SMA) | -0.63% on Thu 2025-04-17 | ref 135.49 OK
TXN | Fri 2025-05-23 | 176.30 | 177.62 | -0.74% | 1 | 7 days | Fri 2025-05-30 (recovered +2.97% above SMA) | -0.74% on Fri 2025-05-23 | ref 176.30 OK
XLV | Fri 2025-09-26 | 135.50 | 136.74 | -0.90% | 1 | 7 days | Fri 2025-10-03 (recovered +5.86% above SMA) | -0.90% on Fri 2025-09-26 | ref 135.50 OK
MSFT | Fri 2026-07-10 | 385.10 | 388.41 | -0.85% | 1 | 7 days | Fri 2026-07-17 (recovered +1.20% above SMA) | -0.85% on Fri 2026-07-10 | ref 385.10 OK

## Current 200-week status (completed weeks)

Ticker | Last week-end | Close | 200w SMA | Gap now | Price vs 200w | Gate verdict
--- | --- | --- | --- | --- | --- | ---
XLP | 2026-11-27 | 92.68 | 78.89 | +17.48% | above | PASS
RSP | 2026-11-27 | 218.38 | 176.29 | +23.88% | above | PASS
SOXX | 2026-11-27 | 134.07 | 89.59 | +49.66% | above | PASS
QQQ | 2026-11-27 | 650.99 | 509.25 | +27.83% | above | PASS
ACWI | 2026-11-27 | 150.58 | 121.66 | +23.77% | above | PASS
VTI | 2026-11-27 | 359.40 | 286.35 | +25.51% | above | PASS
XLK | 2026-11-27 | 160.15 | 120.58 | +32.82% | above | PASS
SPYM | 2026-11-27 | 85.75 | 68.16 | +25.81% | above | PASS
XLV | 2026-11-27 | 184.20 | 144.84 | +27.17% | above | PASS
XLI | 2026-11-27 | 165.56 | 136.56 | +21.23% | above | PASS
AAPL | 2026-11-27 | 358.54 | 228.35 | +57.01% | above | PASS
AMAT | 2026-11-27 | 322.04 | 234.08 | +37.58% | above | FAIL: last 2 monthly bars not both green (+11.56% then -23.72%)
AMD | 2026-11-27 | 424.54 | 202.86 | +109.28% | above | FAIL: last 2 monthly bars not both green (+29.96% then -17.48%)
ANET | 2026-11-27 | 174.73 | 101.00 | +72.99% | above | FAIL: last 2 monthly bars not both green (+4.04% then -17.06%)
AVGO | 2026-11-27 | 312.34 | 216.71 | +44.13% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.17% then -7.15%)
CRWD | 2026-11-27 | 217.20 | 99.43 | +118.45% | above | FAIL: last 2 monthly bars not both green (+14.61% then -5.41%)
CSCO | 2026-11-27 | 97.04 | 66.55 | +45.83% | above | FAIL: last 2 monthly bars not both green (-2.59% then -2.90%)
DELL | 2026-11-27 | 316.96 | 152.16 | +108.31% | above | FAIL: last 2 monthly bars not both green (+17.97% then -21.13%)
IBM | 2026-11-27 | 248.08 | 213.24 | +16.34% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.96% then +17.22%)
LRCX | 2026-11-27 | 192.69 | 129.68 | +48.59% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (+8.96% then -27.21%)
MSFT | 2026-11-27 | 492.85 | 413.95 | +19.06% | above | PASS
MU | 2026-11-27 | 646.95 | 251.49 | +157.24% | above | FAIL: last 2 monthly bars not both green (+11.10% then -16.93%)
NVDA | 2026-11-27 | 150.49 | 124.79 | +20.59% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (+3.44% then -10.39%)
ORCL | 2026-11-27 | 107.13 | 152.07 | -29.55% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.93% then -4.83%)
PLTR | 2026-11-27 | 172.17 | 84.73 | +103.19% | above | FAIL: last 2 monthly bars not both green (+0.36% then -1.57%)
SKHY | 2026-11-27 | 119.50 | insufficient history (21 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-11-27 | 353.34 | 217.99 | +62.09% | above | FAIL: last 2 monthly bars not both green (+9.84% then -10.97%)
TXN | 2026-11-27 | 281.85 | 198.61 | +41.91% | above | PASS

