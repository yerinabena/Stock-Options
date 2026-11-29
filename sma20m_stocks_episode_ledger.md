# 20-month SMA episode ledger — attached stocks (saved artifact)

Generated 2026-11-29; window 2018-01-01 to date. Same format and de-noise rules as the 50-month ETF ledger. Month-end closes derived from the validated Yahoo daily series.

## Current 20-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | ---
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

## Consolidated ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
IBM | 1 | Wed 2018-02-28 | 148.98 | 151.30 | -1.54% | 17 | 518 days | Wed 2019-07-31 (recovered +5.31% above SMA) | -22.84% on Wed 2018-10-31 | ref 148.98 OK (sealed)
AMD | 2 | Thu 2018-03-29 | 10.05 | 11.24 | -10.63% | 2 | 63 days | Thu 2018-05-31 (recovered +15.60% above SMA) | -10.63% on Thu 2018-03-29 | ref 10.05 OK (sealed)
ORCL | 3 | Fri 2018-06-29 | 44.06 | 46.34 | -4.92% | 1 | 32 days | Tue 2018-07-31 (recovered +2.07% above SMA) | -4.92% on Fri 2018-06-29 | ref 44.06 OK (sealed)
AVGO | 4 | Tue 2018-07-31 | 22.18 | 23.58 | -5.94% | 2 | 59 days | Fri 2018-09-28 (recovered +2.70% above SMA) | -7.93% on Fri 2018-08-31 | ref 22.18 OK (sealed)
AMAT | 5 | Fri 2018-08-31 | 43.02 | 47.21 | -8.87% | 10 | 301 days | Fri 2019-06-28 (recovered +0.32% above SMA) | -30.43% on Wed 2018-10-31 | ref 43.02 OK (sealed)
LRCX | 6 | Fri 2018-09-28 | 15.17 | 17.21 | -11.85% | 6 | 182 days | Fri 2019-03-29 (recovered +0.75% above SMA) | -21.85% on Mon 2018-12-31 | ref 15.17 OK (sealed)
AVGO | 7 | Wed 2018-10-31 | 22.35 | 24.09 | -7.22% | 2 | 61 days | Mon 2018-12-31 (recovered +4.44% above SMA) | -7.22% on Wed 2018-10-31 | ref 22.35 OK (sealed)
MU | 8 | Wed 2018-10-31 | 37.72 | 41.67 | -9.48% | 9 | 273 days | Wed 2019-07-31 (recovered +2.15% above SMA) | -26.07% on Fri 2019-05-31 | ref 37.72 OK (sealed)
TSM | 9 | Wed 2018-10-31 | 38.10 | 39.07 | -2.49% | 5 | 149 days | Fri 2019-03-29 (recovered +2.22% above SMA) | -6.57% on Mon 2018-12-31 | ref 38.10 OK (sealed)
TXN | 10 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
NVDA | 11 | Fri 2018-11-30 | 4.09 | 5.15 | -20.65% | 11 | 335 days | Thu 2019-10-31 (recovered +2.31% above SMA) | -35.64% on Mon 2018-12-31 | ref 4.09 OK (sealed)
AAPL | 12 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
ANET | 13 | Mon 2018-12-31 | 13.17 | 14.24 | -7.49% | 2 | 59 days | Thu 2019-02-28 (recovered +19.90% above SMA) | -7.49% on Mon 2018-12-31 | ref 13.17 OK (sealed)
ORCL | 14 | Mon 2018-12-31 | 45.15 | 48.32 | -6.56% | 1 | 31 days | Thu 2019-01-31 (recovered +3.43% above SMA) | -6.56% on Mon 2018-12-31 | ref 45.15 OK (sealed)
TXN | 15 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
AAPL | 16 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
ANET | 17 | Fri 2019-05-31 | 15.29 | 15.98 | -4.35% | 1 | 28 days | Fri 2019-06-28 (recovered +0.35% above SMA) | -4.35% on Fri 2019-05-31 | ref 15.29 OK (sealed)
LRCX | 18 | Fri 2019-05-31 | 17.46 | 17.92 | -2.58% | 1 | 28 days | Fri 2019-06-28 (recovered +5.41% above SMA) | -2.58% on Fri 2019-05-31 | ref 17.46 OK (sealed)
TSM | 19 | Fri 2019-05-31 | 38.35 | 40.45 | -5.20% | 2 | 61 days | Wed 2019-07-31 (recovered +5.40% above SMA) | -5.20% on Fri 2019-05-31 | ref 38.35 OK (sealed)
ANET | 20 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
CSCO | 21 | Fri 2019-08-30 | 46.81 | 47.64 | -1.75% | 1 | 31 days | Mon 2019-09-30 (recovered +2.86% above SMA) | -1.75% on Fri 2019-08-30 | ref 46.81 OK (sealed)
IBM | 22 | Fri 2019-08-30 | 129.57 | 133.72 | -3.11% | 1 | 31 days | Mon 2019-09-30 (recovered +4.65% above SMA) | -3.11% on Fri 2019-08-30 | ref 129.57 OK (sealed)
MU | 23 | Mon 2019-09-30 | 42.85 | 44.11 | -2.86% | 1 | 31 days | Thu 2019-10-31 (recovered +7.95% above SMA) | -2.86% on Mon 2019-09-30 | ref 42.85 OK (sealed)
CSCO | 24 | Thu 2019-10-31 | 47.51 | 48.17 | -1.38% | 16 | 484 days | Fri 2021-02-26 (recovered +0.12% above SMA) | -23.27% on Fri 2020-10-30 | ref 47.51 OK (sealed)
IBM | 25 | Thu 2019-10-31 | 127.85 | 131.79 | -2.99% | 3 | 92 days | Fri 2020-01-31 (recovered +5.31% above SMA) | -2.99% on Thu 2019-10-31 | ref 127.85 OK (sealed)
DELL | 26 | Fri 2019-11-29 | 24.58 | 26.61 | -7.65% | 7 | 214 days | Tue 2020-06-30 (recovered +5.85% above SMA) | -24.52% on Tue 2020-03-31 | ref 24.58 OK (sealed)
AVGO | 27 | Fri 2020-02-28 | 27.26 | 27.28 | -0.07% | 3 | 91 days | Fri 2020-05-29 (recovered +4.61% above SMA) | -13.34% on Tue 2020-03-31 | ref 27.26 OK (sealed)
IBM | 28 | Fri 2020-02-28 | 124.43 | 130.02 | -4.30% | 13 | 397 days | Wed 2021-03-31 (recovered +4.95% above SMA) | -17.40% on Tue 2020-03-31 | ref 124.43 OK (sealed)
ORCL | 29 | Fri 2020-02-28 | 49.46 | 51.92 | -4.74% | 2 | 62 days | Thu 2020-04-30 (recovered +1.52% above SMA) | -6.98% on Tue 2020-03-31 | ref 49.46 OK (sealed)
MU | 30 | Tue 2020-03-31 | 42.06 | 43.45 | -3.20% | 1 | 30 days | Thu 2020-04-30 (recovered +10.81% above SMA) | -3.20% on Tue 2020-03-31 | ref 42.06 OK (sealed)
TXN | 31 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
ANET | 32 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
IBM | 33 | Fri 2021-10-29 | 119.60 | 122.37 | -2.26% | 2 | 63 days | Fri 2021-12-31 (recovered +8.14% above SMA) | -4.74% on Tue 2021-11-30 | ref 119.60 OK (sealed)
CRWD | 34 | Mon 2022-01-31 | 45.16 | 49.08 | -7.99% | 2 | 59 days | Thu 2022-03-31 (recovered +9.83% above SMA) | -7.99% on Mon 2022-01-31 | ref 45.16 OK
IBM | 35 | Mon 2022-02-28 | 122.51 | 124.66 | -1.73% | 1 | 31 days | Thu 2022-03-31 (recovered +3.78% above SMA) | -1.73% on Mon 2022-02-28 | ref 122.51 OK
TSM | 36 | Mon 2022-02-28 | 107.01 | 108.86 | -1.70% | 15 | 457 days | Wed 2023-05-31 (recovered +5.43% above SMA) | -40.73% on Mon 2022-10-31 | ref 107.01 OK
TXN | 37 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
LRCX | 38 | Thu 2022-03-31 | 53.76 | 54.83 | -1.94% | 12 | 365 days | Fri 2023-03-31 (recovered +2.38% above SMA) | -35.01% on Fri 2022-09-30 | ref 53.76 OK
AMAT | 39 | Fri 2022-04-29 | 110.35 | 120.43 | -8.37% | 11 | 336 days | Fri 2023-03-31 (recovered +4.29% above SMA) | -34.84% on Fri 2022-09-30 | ref 110.35 OK
AMD | 40 | Fri 2022-04-29 | 85.52 | 101.03 | -15.36% | 11 | 336 days | Fri 2023-03-31 (recovered +0.84% above SMA) | -39.64% on Mon 2022-10-31 | ref 85.52 OK
CRWD | 41 | Fri 2022-04-29 | 49.69 | 52.60 | -5.54% | 15 | 458 days | Mon 2023-07-31 (recovered +0.95% above SMA) | -47.39% on Fri 2022-12-30 | ref 49.69 OK
CSCO | 42 | Fri 2022-04-29 | 48.98 | 51.01 | -3.98% | 11 | 336 days | Fri 2023-03-31 (recovered +3.14% above SMA) | -22.36% on Fri 2022-09-30 | ref 48.98 OK
MU | 43 | Fri 2022-04-29 | 68.19 | 76.77 | -11.18% | 13 | 397 days | Wed 2023-05-31 (recovered +2.26% above SMA) | -34.00% on Fri 2022-09-30 | ref 68.19 OK
NVDA | 44 | Fri 2022-04-29 | 18.55 | 19.44 | -4.59% | 10 | 305 days | Tue 2023-02-28 (recovered +12.71% above SMA) | -39.68% on Fri 2022-09-30 | ref 18.55 OK
ORCL | 45 | Fri 2022-04-29 | 73.40 | 75.81 | -3.18% | 7 | 215 days | Wed 2022-11-30 (recovered +3.86% above SMA) | -22.33% on Fri 2022-09-30 | ref 73.40 OK
TXN | 46 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 47 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
AAPL | 48 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
ANET | 49 | Thu 2022-06-30 | 23.43 | 24.48 | -4.25% | 1 | 29 days | Fri 2022-07-29 (recovered +16.22% above SMA) | -4.25% on Thu 2022-06-30 | ref 23.43 OK
AVGO | 50 | Thu 2022-06-30 | 48.58 | 51.35 | -5.40% | 1 | 29 days | Fri 2022-07-29 (recovered +2.93% above SMA) | -5.40% on Thu 2022-06-30 | ref 48.58 OK
DELL | 51 | Thu 2022-06-30 | 46.21 | 48.29 | -4.31% | 12 | 365 days | Fri 2023-06-30 (recovered +17.81% above SMA) | -29.85% on Fri 2022-09-30 | ref 46.21 OK
AVGO | 52 | Wed 2022-08-31 | 49.91 | 52.33 | -4.62% | 3 | 91 days | Wed 2022-11-30 (recovered +4.49% above SMA) | -15.10% on Fri 2022-09-30 | ref 49.91 OK
IBM | 53 | Wed 2022-08-31 | 128.45 | 129.89 | -1.11% | 2 | 61 days | Mon 2022-10-31 (recovered +5.27% above SMA) | -8.71% on Fri 2022-09-30 | ref 128.45 OK
MSFT | 54 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 55 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
AAPL | 56 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 57 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
IBM | 58 | Tue 2023-02-28 | 129.30 | 132.03 | -2.07% | 4 | 122 days | Fri 2023-06-30 (recovered +1.40% above SMA) | -3.84% on Fri 2023-04-28 | ref 129.30 OK
AMAT | 59 | Fri 2023-04-28 | 113.03 | 116.67 | -3.12% | 1 | 33 days | Wed 2023-05-31 (recovered +14.03% above SMA) | -3.12% on Fri 2023-04-28 | ref 113.03 OK
AMD | 60 | Fri 2023-04-28 | 89.37 | 96.12 | -7.02% | 1 | 33 days | Wed 2023-05-31 (recovered +22.01% above SMA) | -7.02% on Fri 2023-04-28 | ref 89.37 OK
CSCO | 61 | Fri 2023-04-28 | 47.25 | 50.10 | -5.69% | 2 | 63 days | Fri 2023-06-30 (recovered +4.21% above SMA) | -5.69% on Fri 2023-04-28 | ref 47.25 OK
TXN | 62 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
MU | 63 | Fri 2023-06-30 | 63.11 | 66.39 | -4.94% | 1 | 31 days | Mon 2023-07-31 (recovered +8.56% above SMA) | -4.94% on Fri 2023-06-30 | ref 63.11 OK
TXN | 64 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
TSM | 65 | Fri 2023-09-29 | 86.90 | 88.85 | -2.19% | 2 | 62 days | Thu 2023-11-30 (recovered +11.26% above SMA) | -2.19% on Fri 2023-09-29 | ref 86.90 OK
TXN | 66 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 67 | Thu 2024-02-29 | 48.37 | 49.18 | -1.65% | 1 | 28 days | Thu 2024-03-28 (recovered +1.01% above SMA) | -1.65% on Thu 2024-02-29 | ref 48.37 OK
CSCO | 68 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK
LRCX | 69 | Thu 2024-10-31 | 74.35 | 76.89 | -3.30% | 3 | 92 days | Fri 2025-01-31 (recovered +1.45% above SMA) | -8.48% on Tue 2024-12-31 | ref 74.35 OK
AMD | 70 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK
AMAT | 71 | Tue 2024-12-31 | 162.63 | 175.86 | -7.52% | 1 | 31 days | Fri 2025-01-31 (recovered +1.20% above SMA) | -7.52% on Tue 2024-12-31 | ref 162.63 OK
MU | 72 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK
AMAT | 73 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
LRCX | 74 | Fri 2025-02-28 | 76.74 | 80.51 | -4.69% | 4 | 122 days | Mon 2025-06-30 (recovered +16.63% above SMA) | -11.11% on Wed 2025-04-30 | ref 76.74 OK
DELL | 75 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK
MSFT | 76 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 77 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 78 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
AMAT | 79 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK
TXN | 80 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 81 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 82 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 83 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
ORCL | 84 | Fri 2026-01-30 | 164.58 | 184.88 | -10.98% | 4 | 119 days | Fri 2026-05-29 (recovered +19.30% above SMA) | -21.44% on Fri 2026-02-27 | ref 164.58 OK
CRWD | 85 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
IBM | 86 | Fri 2026-02-27 | 240.21 | 252.98 | -5.05% | 3 | 91 days | Fri 2026-05-29 (recovered +14.20% above SMA) | -10.10% on Thu 2026-04-30 | ref 240.21 OK
MSFT | 87 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
ORCL | 88 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 6 | 150 days so far | ONGOING as of Fri 2026-11-27 | -40.32% on Fri 2026-11-27 | ref 146.55 OK
PLTR | 89 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
IBM | 90 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 119 days so far | ONGOING as of Fri 2026-11-27 | -16.45% on Wed 2026-09-30 | ref 223.65 OK
AVGO | 91 | Fri 2026-10-30 | 326.08 | 327.83 | -0.53% | 2 | 28 days so far | ONGOING as of Fri 2026-11-27 | -6.78% on Fri 2026-11-27 | ref 326.08 OK
AMAT | 92 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK
LRCX | 93 | Fri 2026-11-27 | 192.69 | 205.43 | -6.20% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -6.20% on Fri 2026-11-27 | ref 192.69 OK
NVDA | 94 | Fri 2026-11-27 | 150.49 | 183.26 | -17.88% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -17.88% on Fri 2026-11-27 | ref 150.49 OK

## Consolidated 20-month SMA episode ledger (2024-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 2 | Thu 2024-02-29 | 48.37 | 49.18 | -1.65% | 1 | 28 days | Thu 2024-03-28 (recovered +1.01% above SMA) | -1.65% on Thu 2024-02-29 | ref 48.37 OK
CSCO | 3 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK
LRCX | 4 | Thu 2024-10-31 | 74.35 | 76.89 | -3.30% | 3 | 92 days | Fri 2025-01-31 (recovered +1.45% above SMA) | -8.48% on Tue 2024-12-31 | ref 74.35 OK
AMD | 5 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK
AMAT | 6 | Tue 2024-12-31 | 162.63 | 175.86 | -7.52% | 1 | 31 days | Fri 2025-01-31 (recovered +1.20% above SMA) | -7.52% on Tue 2024-12-31 | ref 162.63 OK
MU | 7 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK
AMAT | 8 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
LRCX | 9 | Fri 2025-02-28 | 76.74 | 80.51 | -4.69% | 4 | 122 days | Mon 2025-06-30 (recovered +16.63% above SMA) | -11.11% on Wed 2025-04-30 | ref 76.74 OK
DELL | 10 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK
MSFT | 11 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 12 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 13 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
AMAT | 14 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK
TXN | 15 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 16 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 17 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 18 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
ORCL | 19 | Fri 2026-01-30 | 164.58 | 184.88 | -10.98% | 4 | 119 days | Fri 2026-05-29 (recovered +19.30% above SMA) | -21.44% on Fri 2026-02-27 | ref 164.58 OK
CRWD | 20 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
IBM | 21 | Fri 2026-02-27 | 240.21 | 252.98 | -5.05% | 3 | 91 days | Fri 2026-05-29 (recovered +14.20% above SMA) | -10.10% on Thu 2026-04-30 | ref 240.21 OK
MSFT | 22 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
ORCL | 23 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 6 | 150 days so far | ONGOING as of Fri 2026-11-27 | -40.32% on Fri 2026-11-27 | ref 146.55 OK
PLTR | 24 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
IBM | 25 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 119 days so far | ONGOING as of Fri 2026-11-27 | -16.45% on Wed 2026-09-30 | ref 223.65 OK
AVGO | 26 | Fri 2026-10-30 | 326.08 | 327.83 | -0.53% | 2 | 28 days so far | ONGOING as of Fri 2026-11-27 | -6.78% on Fri 2026-11-27 | ref 326.08 OK
AMAT | 27 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK
LRCX | 28 | Fri 2026-11-27 | 192.69 | 205.43 | -6.20% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -6.20% on Fri 2026-11-27 | ref 192.69 OK
NVDA | 29 | Fri 2026-11-27 | 150.49 | 183.26 | -17.88% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -17.88% on Fri 2026-11-27 | ref 150.49 OK

## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery of all 9 ETFs → 2026-11-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 2 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 3 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
ORCL | 4 | Fri 2026-01-30 | 164.58 | 184.88 | -10.98% | 4 | 119 days | Fri 2026-05-29 (recovered +19.30% above SMA) | -21.44% on Fri 2026-02-27 | ref 164.58 OK
CRWD | 5 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
IBM | 6 | Fri 2026-02-27 | 240.21 | 252.98 | -5.05% | 3 | 91 days | Fri 2026-05-29 (recovered +14.20% above SMA) | -10.10% on Thu 2026-04-30 | ref 240.21 OK
MSFT | 7 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
ORCL | 8 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 6 | 150 days so far | ONGOING as of Fri 2026-11-27 | -40.32% on Fri 2026-11-27 | ref 146.55 OK
PLTR | 9 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
IBM | 10 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 119 days so far | ONGOING as of Fri 2026-11-27 | -16.45% on Wed 2026-09-30 | ref 223.65 OK
AVGO | 11 | Fri 2026-10-30 | 326.08 | 327.83 | -0.53% | 2 | 28 days so far | ONGOING as of Fri 2026-11-27 | -6.78% on Fri 2026-11-27 | ref 326.08 OK
AMAT | 12 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK
LRCX | 13 | Fri 2026-11-27 | 192.69 | 205.43 | -6.20% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -6.20% on Fri 2026-11-27 | ref 192.69 OK
NVDA | 14 | Fri 2026-11-27 | 150.49 | 183.26 | -17.88% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -17.88% on Fri 2026-11-27 | ref 150.49 OK

Post-recovery consolidated: 14 verified alerts, 0 noise episode(s) excluded after Fri 2025-08-29.

Anchor derivation (50m episodes per ETF, clean daily-derived series):

- XLP: 50m episodes since 2018-01-01 = 4; last recovery = Thu 2023-11-30
- RSP: 50m episodes since 2018-01-01 = 1; last recovery = Fri 2020-05-29
- SOXX: 50m episodes since 2018-01-01 = 0; last recovery = never breached (full window from start)
- QQQ: 50m episodes since 2018-01-01 = 1; last recovery = Tue 2023-01-31
- ACWI: 50m episodes since 2018-01-01 = 2; last recovery = Wed 2022-11-30
- VTI: 50m episodes since 2018-01-01 = 2; last recovery = Mon 2022-10-31
- XLK: 50m episodes since 2018-01-01 = 0; last recovery = never breached (full window from start)
- SPYM: 50m episodes since 2018-01-01 = 1; last recovery = Thu 2020-04-30
- XLV: 50m episodes since 2018-01-01 = 1; last recovery = Fri 2025-08-29
- joint anchor = Fri 2025-08-29 (latest recovery across all 9 ETFs — all recovered, stocks ledger counted from here)

## Consolidated 50-month SMA episode ledger — all stocks (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
IBM | 1 | Wed 2018-02-28 | 148.98 | 152.09 | -2.05% | 38 | 1157 days | Fri 2021-04-30 (recovered +3.13% above SMA) | -30.21% on Mon 2018-12-31 | ref 148.98 OK (sealed)
CSCO | 2 | Tue 2020-03-31 | 39.31 | 39.90 | -1.49% | 1 | 30 days | Thu 2020-04-30 (recovered +5.35% above SMA) | -1.49% on Tue 2020-03-31 | ref 39.31 OK (sealed)
ANET | 3 | Wed 2020-09-30 | 12.93 | 13.08 | -1.15% | 2 | 61 days | Mon 2020-11-30 (recovered +25.54% above SMA) | -1.42% on Fri 2020-10-30 | ref 12.93 OK (sealed)
CSCO | 4 | Wed 2020-09-30 | 39.39 | 41.81 | -5.78% | 2 | 61 days | Mon 2020-11-30 (recovered +2.13% above SMA) | -14.31% on Fri 2020-10-30 | ref 39.39 OK (sealed)
IBM | 5 | Fri 2021-10-29 | 119.60 | 129.74 | -7.82% | 2 | 63 days | Fri 2021-12-31 (recovered +3.58% above SMA) | -9.44% on Tue 2021-11-30 | ref 119.60 OK (sealed)
IBM | 6 | Mon 2022-02-28 | 122.51 | 128.28 | -4.50% | 1 | 31 days | Thu 2022-03-31 (recovered +1.77% above SMA) | -4.50% on Mon 2022-02-28 | ref 122.51 OK
CSCO | 7 | Tue 2022-05-31 | 45.05 | 48.61 | -7.32% | 6 | 183 days | Wed 2022-11-30 (recovered +2.32% above SMA) | -17.73% on Fri 2022-09-30 | ref 45.05 OK
MU | 8 | Thu 2022-06-30 | 55.28 | 58.79 | -5.96% | 1 | 29 days | Fri 2022-07-29 (recovered +5.08% above SMA) | -5.96% on Thu 2022-06-30 | ref 55.28 OK
MU | 9 | Wed 2022-08-31 | 56.53 | 58.95 | -4.11% | 5 | 153 days | Tue 2023-01-31 (recovered +0.74% above SMA) | -15.89% on Fri 2022-12-30 | ref 56.53 OK
AMD | 10 | Fri 2022-09-30 | 63.36 | 67.79 | -6.53% | 2 | 61 days | Wed 2022-11-30 (recovered +11.82% above SMA) | -12.30% on Mon 2022-10-31 | ref 63.36 OK
DELL | 11 | Fri 2022-09-30 | 34.17 | 36.35 | -6.01% | 1 | 31 days | Mon 2022-10-31 (recovered +4.97% above SMA) | -6.01% on Fri 2022-09-30 | ref 34.17 OK
IBM | 12 | Fri 2022-09-30 | 118.81 | 126.73 | -6.25% | 1 | 31 days | Mon 2022-10-31 (recovered +9.15% above SMA) | -6.25% on Fri 2022-09-30 | ref 118.81 OK
LRCX | 13 | Fri 2022-09-30 | 36.60 | 38.16 | -4.08% | 1 | 31 days | Mon 2022-10-31 (recovered +4.81% above SMA) | -4.08% on Fri 2022-09-30 | ref 36.60 OK
NVDA | 14 | Fri 2022-09-30 | 12.14 | 12.33 | -1.58% | 1 | 31 days | Mon 2022-10-31 (recovered +8.29% above SMA) | -1.58% on Fri 2022-09-30 | ref 12.14 OK
ORCL | 15 | Fri 2022-09-30 | 61.07 | 63.70 | -4.13% | 1 | 31 days | Mon 2022-10-31 (recovered +21.44% above SMA) | -4.13% on Fri 2022-09-30 | ref 61.07 OK
TSM | 16 | Fri 2022-09-30 | 68.56 | 76.83 | -10.77% | 2 | 61 days | Wed 2022-11-30 (recovered +6.43% above SMA) | -20.26% on Mon 2022-10-31 | ref 68.56 OK
AMD | 17 | Fri 2022-12-30 | 64.77 | 70.35 | -7.94% | 1 | 32 days | Tue 2023-01-31 (recovered +5.21% above SMA) | -7.94% on Fri 2022-12-30 | ref 64.77 OK
CSCO | 18 | Fri 2022-12-30 | 47.64 | 48.63 | -2.04% | 1 | 32 days | Tue 2023-01-31 (recovered +0.05% above SMA) | -2.04% on Fri 2022-12-30 | ref 47.64 OK
TSM | 19 | Fri 2022-12-30 | 74.49 | 78.69 | -5.34% | 1 | 32 days | Tue 2023-01-31 (recovered +16.21% above SMA) | -5.34% on Fri 2022-12-30 | ref 74.49 OK
MU | 20 | Tue 2023-02-28 | 57.82 | 60.38 | -4.24% | 2 | 59 days | Fri 2023-04-28 (recovered +5.00% above SMA) | -4.24% on Tue 2023-02-28 | ref 57.82 OK
CSCO | 21 | Fri 2023-04-28 | 47.25 | 48.76 | -3.09% | 1 | 33 days | Wed 2023-05-31 (recovered +2.05% above SMA) | -3.09% on Fri 2023-04-28 | ref 47.25 OK
IBM | 22 | Fri 2023-04-28 | 126.41 | 128.06 | -1.29% | 1 | 33 days | Wed 2023-05-31 (recovered +0.51% above SMA) | -1.29% on Fri 2023-04-28 | ref 126.41 OK
TSM | 23 | Fri 2023-09-29 | 86.90 | 88.30 | -1.58% | 2 | 62 days | Thu 2023-11-30 (recovered +7.90% above SMA) | -3.21% on Tue 2023-10-31 | ref 86.90 OK
TXN | 24 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
TXN | 25 | Wed 2024-01-31 | 160.12 | 163.32 | -1.96% | 1 | 29 days | Thu 2024-02-29 (recovered +1.97% above SMA) | -1.96% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 26 | Tue 2024-04-30 | 46.98 | 49.08 | -4.27% | 4 | 122 days | Fri 2024-08-30 (recovered +2.28% above SMA) | -5.53% on Fri 2024-05-31 | ref 46.98 OK
AMD | 27 | Fri 2025-02-28 | 99.86 | 113.38 | -11.92% | 4 | 122 days | Mon 2025-06-30 (recovered +22.51% above SMA) | -14.59% on Wed 2025-04-30 | ref 99.86 OK
MU | 28 | Wed 2025-04-30 | 76.95 | 80.09 | -3.91% | 1 | 30 days | Fri 2025-05-30 (recovered +17.77% above SMA) | -3.91% on Wed 2025-04-30 | ref 76.95 OK
TXN | 29 | Wed 2025-04-30 | 160.05 | 179.30 | -10.74% | 1 | 30 days | Fri 2025-05-30 (recovered +2.05% above SMA) | -10.74% on Wed 2025-04-30 | ref 160.05 OK
TXN | 30 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK
MSFT | 31 | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK
ORCL | 32 | Fri 2026-07-31 | 129.87 | 140.33 | -7.45% | 1 | 31 days | Mon 2026-08-31 (recovered +5.08% above SMA) | -7.45% on Fri 2026-07-31 | ref 129.87 OK
ORCL | 33 | Wed 2026-09-30 | 137.30 | 143.11 | -4.06% | 3 | 58 days so far | ONGOING as of Fri 2026-11-27 | -26.20% on Fri 2026-11-27 | ref 137.30 OK

Consolidated 50m: 33 verified alerts across 18 stocks, 6 noise episode(s) excluded.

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
ORCL | 3 | Fri 2026-07-31 | 129.87 | 140.33 | -7.45% | 1 | 31 days | Mon 2026-08-31 (recovered +5.08% above SMA) | -7.45% on Fri 2026-07-31 | ref 129.87 OK
ORCL | 4 | Wed 2026-09-30 | 137.30 | 143.11 | -4.06% | 3 | 58 days so far | ONGOING as of Fri 2026-11-27 | -26.20% on Fri 2026-11-27 | ref 137.30 OK

Post-recovery 50m consolidated: 4 verified alerts, 1 noise episode(s) excluded after Fri 2025-08-29.

## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
ORCL | 1 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 6 | 150 days so far | ONGOING as of Fri 2026-11-27 | -40.32% on Fri 2026-11-27 | ref 146.55 OK
IBM | 2 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 119 days so far | ONGOING as of Fri 2026-11-27 | -16.45% on Wed 2026-09-30 | ref 223.65 OK
AVGO | 3 | Fri 2026-10-30 | 326.08 | 327.83 | -0.53% | 2 | 28 days so far | ONGOING as of Fri 2026-11-27 | -6.78% on Fri 2026-11-27 | ref 326.08 OK
AMAT | 4 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK
LRCX | 5 | Fri 2026-11-27 | 192.69 | 205.43 | -6.20% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -6.20% on Fri 2026-11-27 | ref 192.69 OK
NVDA | 6 | Fri 2026-11-27 | 150.49 | 183.26 | -17.88% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -17.88% on Fri 2026-11-27 | ref 150.49 OK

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

