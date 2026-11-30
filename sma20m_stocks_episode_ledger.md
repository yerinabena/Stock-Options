# 20-month SMA episode ledger — attached stocks (saved artifact)

Generated 2026-11-30; window 2018-01-01 to date. Same format and de-noise rules as the 50-month ETF ledger. Month-end closes derived from the validated Yahoo daily series.

## Current 20-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Fri 2026-11-27 | 358.54 | 265.48 | +35.05% | 219.42 | yes | yes | yes | 87.42 | yes | yes | yes
AMAT | Fri 2026-11-27 | 322.04 | 319.75 | +0.72% | 221.83 | yes | yes | yes | 87.42 | yes | yes | yes
AMD | Fri 2026-11-27 | 424.54 | 289.83 | +46.48% | 188.58 | yes | yes | yes | 69.69 | yes | yes | yes
ANET | Fri 2026-11-27 | 174.73 | 141.11 | +23.83% | 93.88 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AVGO | Fri 2026-11-27 | 312.34 | 327.83 | -4.72% | 200.18 | NO — BELOW 20m | yes | yes | 64.76 | yes | yes | yes
CRWD | Fri 2026-11-27 | 217.20 | 144.29 | +50.53% | 92.67 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CSCO | Fri 2026-11-27 | 97.04 | 84.39 | +14.98% | 64.45 | yes | yes | yes | 41.10 | yes | yes | yes
DELL | Fri 2026-11-27 | 316.96 | 227.31 | +39.44% | 139.59 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
IBM | Fri 2026-11-27 | 248.08 | 263.49 | -5.85% | 206.84 | NO — BELOW 20m | yes | yes | 143.83 | yes | yes | yes
LRCX | Fri 2026-11-27 | 192.69 | 199.43 | -3.38% | 121.90 | NO — BELOW 20m | yes | yes | 43.04 | yes | yes | yes
MSFT | Fri 2026-11-27 | 492.85 | 460.55 | +7.01% | 396.36 | yes | yes | yes | 170.23 | yes | yes | yes
MU | Fri 2026-11-27 | 646.95 | 453.09 | +42.79% | 230.51 | yes | yes | yes | 83.18 | yes | yes | yes
NVDA | Fri 2026-11-27 | 150.49 | 181.16 | -16.93% | 113.88 | NO — BELOW 20m | yes | yes | 32.16 | yes | yes | yes
ORCL | Fri 2026-11-27 | 107.13 | 181.15 | -40.86% | 144.24 | NO — BELOW 20m | NO — BELOW 50m | yes | 65.25 | yes | yes | yes
PLTR | Fri 2026-11-27 | 172.17 | 151.90 | +13.34% | 76.28 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
SKHY | Fri 2026-11-27 | 119.50 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
TSM | Fri 2026-11-27 | 353.34 | 320.86 | +10.12% | 202.84 | yes | yes | yes | 80.63 | yes | yes | yes
TXN | Fri 2026-11-27 | 281.85 | 221.25 | +27.39% | 195.57 | yes | yes | yes | 107.26 | yes | yes | yes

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

## Consolidated ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
AAPL | 2 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
TXN | 3 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
AAPL | 4 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
TXN | 5 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
TXN | 6 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
TXN | 7 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 8 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
AAPL | 9 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
MSFT | 10 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 11 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
AAPL | 12 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 13 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
TXN | 14 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
TXN | 15 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
TXN | 16 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
MSFT | 17 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 18 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 19 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 20 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 21 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 22 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
MSFT | 23 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

## Consolidated 20-month SMA episode ledger (2024-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
MSFT | 2 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 3 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 4 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 5 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 6 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 7 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
MSFT | 8 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2026-11-30 (full window, as required). The joint 50m recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-29. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
AAPL | 2 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
TXN | 3 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
AAPL | 4 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
TXN | 5 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
TXN | 6 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
TXN | 7 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 8 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
AAPL | 9 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
MSFT | 10 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 11 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
AAPL | 12 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 13 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
TXN | 14 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
TXN | 15 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
TXN | 16 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
MSFT | 17 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 18 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 19 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 20 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 21 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 22 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
MSFT | 23 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

Full-window consolidated: 23 verified alerts (2018-01-01 → 2026-11-30), of which 3 began after the joint 50m recovery anchor Fri 2025-08-29 (broken out below); 15 tickers removed by the pass rule gate.

### Of which began after the joint 50m recovery anchor (Fri 2025-08-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 2 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
MSFT | 3 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

Post-anchor: 3 verified alerts, 0 noise episode(s) excluded after Fri 2025-08-29.

Anchor derivation (50m episodes per ETF, clean daily-derived series):

- XLP: 50m episodes since 2018-01-01 = 4 (4 verified after de-noise); last verified recovery = Thu 2023-11-30
- RSP: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise); last verified recovery = Fri 2020-05-29
- SOXX: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- QQQ: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise); last verified recovery = Tue 2023-01-31
- ACWI: 50m episodes since 2018-01-01 = 2 (2 verified after de-noise); last verified recovery = Wed 2022-11-30
- VTI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise); last verified recovery = Thu 2020-04-30
- XLK: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- SPYM: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- XLV: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise); last verified recovery = Fri 2025-08-29
- XLI: 50m episodes since 2018-01-01 = 2 (2 verified after de-noise); last verified recovery = Mon 2022-10-31
- joint anchor = Fri 2025-08-29 (latest recovery across all 10 ETFs — all recovered, stocks ledger counted from here)

## All stocks — consolidated 20-month SMA episode ledger (after the 200W recovery of all 10 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2026-11-30 (full window, as required). The joint 200-WEEK recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-22. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
AAPL | 2 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
TXN | 3 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
AAPL | 4 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
TXN | 5 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
TXN | 6 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
TXN | 7 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 8 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
AAPL | 9 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
MSFT | 10 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 11 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
AAPL | 12 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 13 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
TXN | 14 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
TXN | 15 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
TXN | 16 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
MSFT | 17 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 18 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 19 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 20 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 21 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 22 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
MSFT | 23 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

Full-window consolidated: 23 verified alerts (2018-01-01 → 2026-11-30), of which 3 began after the joint 200W recovery anchor Fri 2025-08-22 (broken out below); 15 tickers removed by the pass rule gate.

### Of which began after the joint 200W recovery anchor (Fri 2025-08-22)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 2 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
MSFT | 3 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

Post-anchor: 3 verified alerts, 0 noise episode(s) excluded after Fri 2025-08-22.

Anchor derivation (200w episodes per ETF, daily-derived week-end series):

- XLP: 200w episodes since 2018-01-01 = 5 (4 verified after de-noise); last verified recovery = Fri 2023-11-24
- RSP: 200w episodes since 2018-01-01 = 4 (2 verified after de-noise); last verified recovery = Fri 2023-11-03
- SOXX: 200w episodes since 2018-01-01 = 4 (4 verified after de-noise); last verified recovery = Fri 2025-04-25
- QQQ: 200w episodes since 2018-01-01 = 3 (3 verified after de-noise); last verified recovery = Fri 2023-01-13
- ACWI: 200w episodes since 2018-01-01 = 8 (8 verified after de-noise); last verified recovery = Fri 2023-11-03
- VTI: 200w episodes since 2018-01-01 = 2 (2 verified after de-noise); last verified recovery = Fri 2022-10-21
- XLK: 200w episodes since 2018-01-01 = 0 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- SPYM: 200w episodes since 2018-01-01 = 3 (1 verified after de-noise); last verified recovery = Thu 2020-04-09
- XLV: 200w episodes since 2018-01-01 = 5 (2 verified after de-noise); last verified recovery = Fri 2025-08-22
- XLI: 200w episodes since 2018-01-01 = 5 (4 verified after de-noise); last verified recovery = Fri 2022-10-21
- joint 200w anchor = Fri 2025-08-22 (latest recovery across all 10 ETFs — all recovered, stocks 20m ledger counted from here)

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
TXN | 2 | Wed 2024-01-31 | 160.12 | 163.32 | -1.96% | 1 | 29 days | Thu 2024-02-29 (recovered +1.97% above SMA) | -1.96% on Wed 2024-01-31 | ref 160.12 OK
TXN | 3 | Wed 2025-04-30 | 160.05 | 179.30 | -10.74% | 1 | 30 days | Fri 2025-05-30 (recovered +2.05% above SMA) | -10.74% on Wed 2025-04-30 | ref 160.05 OK
TXN | 4 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK
MSFT | 5 | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK

Consolidated 50m: 5 verified alerts across 3 of 18 stocks (15 removed — failed the pass rule), 6 noise episode(s) excluded (noise table unfiltered, informational).

50m noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | ---
AMAT | — | Fri 2022-09-30 | 81.93 | 82.06 | -0.16% | 1 | 31 days | Mon 2022-10-31 (recovered +6.42% above SMA) | -0.16% on Fri 2022-09-30 | ref 81.93 OK
CSCO | — | Tue 2023-02-28 | 48.42 | 48.75 | -0.67% | 1 | 31 days | Fri 2023-03-31 (recovered +7.03% above SMA) | -0.67% on Tue 2023-02-28 | ref 48.42 OK
CSCO | — | Thu 2023-11-30 | 48.38 | 48.69 | -0.64% | 1 | 29 days | Fri 2023-12-29 (recovered +3.63% above SMA) | -0.64% on Thu 2023-11-30 | ref 48.38 OK
CSCO | — | Thu 2024-02-29 | 48.37 | 48.86 | -1.00% | 1 | 28 days | Thu 2024-03-28 (recovered +1.99% above SMA) | -1.00% on Thu 2024-02-29 | ref 48.37 OK
AMAT | — | Mon 2025-03-31 | 145.12 | 145.49 | -0.25% | 1 | 30 days | Wed 2025-04-30 (recovered +3.13% above SMA) | -0.25% on Mon 2025-03-31 | ref 145.12 OK
MSFT | — | Tue 2026-03-31 | 370.17 | 370.71 | -0.15% | 1 | 30 days | Thu 2026-04-30 (recovered +9.36% above SMA) | -0.15% on Tue 2026-03-31 | ref 370.17 OK

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK
MSFT | 2 | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK

Post-recovery 50m consolidated: 2 verified alerts, 1 noise episode(s) excluded after Fri 2025-08-29; 15 tickers removed by the pass rule gate.

## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No 20-month SMA episode has begun on or after 2026-11-29. This table fills automatically the moment any month-end close crosses below.

## Current 20-month status (completed months, fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA. The 200-month SMA spans more than 16 years, so its pre-daily segment (before 2016-11) comes from the Yahoo monthly series — see each ticker's audit/autopsy lines for that segment's verified gaps.

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Fri 2026-11-27 | 358.54 | 265.48 | +35.05% | 219.42 | yes | yes | yes | 87.42 | yes | yes | yes
AMAT | Fri 2026-11-27 | 322.04 | 319.75 | +0.72% | 221.83 | yes | yes | yes | 87.42 | yes | yes | yes
AMD | Fri 2026-11-27 | 424.54 | 289.83 | +46.48% | 188.58 | yes | yes | yes | 69.69 | yes | yes | yes
ANET | Fri 2026-11-27 | 174.73 | 141.11 | +23.83% | 93.88 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AVGO | Fri 2026-11-27 | 312.34 | 327.83 | -4.72% | 200.18 | NO — BELOW 20m | yes | yes | 64.76 | yes | yes | yes
CRWD | Fri 2026-11-27 | 217.20 | 144.29 | +50.53% | 92.67 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CSCO | Fri 2026-11-27 | 97.04 | 84.39 | +14.98% | 64.45 | yes | yes | yes | 41.10 | yes | yes | yes
DELL | Fri 2026-11-27 | 316.96 | 227.31 | +39.44% | 139.59 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
IBM | Fri 2026-11-27 | 248.08 | 263.49 | -5.85% | 206.84 | NO — BELOW 20m | yes | yes | 143.83 | yes | yes | yes
LRCX | Fri 2026-11-27 | 192.69 | 199.43 | -3.38% | 121.90 | NO — BELOW 20m | yes | yes | 43.04 | yes | yes | yes
MSFT | Fri 2026-11-27 | 492.85 | 460.55 | +7.01% | 396.36 | yes | yes | yes | 170.23 | yes | yes | yes
MU | Fri 2026-11-27 | 646.95 | 453.09 | +42.79% | 230.51 | yes | yes | yes | 83.18 | yes | yes | yes
NVDA | Fri 2026-11-27 | 150.49 | 181.16 | -16.93% | 113.88 | NO — BELOW 20m | yes | yes | 32.16 | yes | yes | yes
ORCL | Fri 2026-11-27 | 107.13 | 181.15 | -40.86% | 144.24 | NO — BELOW 20m | NO — BELOW 50m | yes | 65.25 | yes | yes | yes
PLTR | Fri 2026-11-27 | 172.17 | 151.90 | +13.34% | 76.28 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
SKHY | Fri 2026-11-27 | 119.50 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
TSM | Fri 2026-11-27 | 353.34 | 320.86 | +10.12% | 202.84 | yes | yes | yes | 80.63 | yes | yes | yes
TXN | Fri 2026-11-27 | 281.85 | 221.25 | +27.39% | 195.57 | yes | yes | yes | 107.26 | yes | yes | yes

Rule breaches: 5 — see NO rows above.

Noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | ---
ORCL | — | Mon 2018-04-30 | 45.67 | 45.87 | -0.43% | 1 | 31 days | Thu 2018-05-31 (recovered +1.25% above SMA) | -0.43% on Mon 2018-04-30 | ref 45.67 OK (sealed)
TSM | — | Fri 2018-06-29 | 36.56 | 36.76 | -0.55% | 1 | 32 days | Tue 2018-07-31 (recovered +10.37% above SMA) | -0.55% on Fri 2018-06-29 | ref 36.56 OK (sealed)
AVGO | — | Fri 2019-05-31 | 25.16 | 25.35 | -0.74% | 1 | 28 days | Fri 2019-06-28 (recovered +13.02% above SMA) | -0.74% on Fri 2019-05-31 | ref 25.16 OK (sealed)
TXN | — | Fri 2019-05-31 | 104.31 | 104.84 | -0.50% | 1 | 28 days | Fri 2019-06-28 (recovered +8.53% above SMA) | -0.50% on Fri 2019-05-31 | ref 104.31 OK (sealed)
CSCO | — | Thu 2023-11-30 | 48.38 | 48.56 | -0.37% | 1 | 29 days | Fri 2023-12-29 (recovered +3.87% above SMA) | -0.37% on Thu 2023-11-30 | ref 48.38 OK
ANET | — | Mon 2025-03-31 | 77.48 | 77.84 | -0.46% | 1 | 30 days | Wed 2025-04-30 (recovered +3.47% above SMA) | -0.46% on Mon 2025-03-31 | ref 77.48 OK

