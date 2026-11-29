# 50-SMA Crossing Backtest 2018-to-date — Forensic Edition

Window: 2018-01-01 to 2026-11-29.
Crossing = close falls below its 50 SMA after being at or above it the prior bar.
Alert = de-noised crossing: depth <= -1% OR below for 2+ bars. Data: Yahoo daily (10y)
monthly (max); every event verified against stockanalysis.com full daily history.

## TradingView anchor verification (user's screenshots)

## XLP — Consumer Staples Select Sector SPDR Fund

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- XLP 50m SMA at 2026-11 (incl. live month): computed 79.11 vs TradingView 78.71 (deviation 0.512%)
- XLP 50m SMA at 2026-11 (completed months only): computed 78.71 vs TradingView 78.71 (deviation 0.005%) MATCH

### 50-day SMA alerts (de-noised): 57 of 79 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Fri | 2018-02-02 | 56.47 | 56.85 | -0.67% | 87 | no cross-source bar
Tue | 2018-09-25 | 53.86 | 53.95 | -0.16% | 5 | no cross-source bar
Wed | 2018-10-03 | 53.62 | 54.10 | -0.88% | 3 | no cross-source bar
Tue | 2018-10-09 | 54.06 | 54.14 | -0.14% | 8 | no cross-source bar
Fri | 2018-12-07 | 54.72 | 54.82 | -0.18% | 2 | no cross-source bar
Fri | 2018-12-14 | 54.50 | 54.93 | -0.78% | 31 | no cross-source bar
Wed | 2019-05-29 | 56.17 | 56.49 | -0.56% | 4 | no cross-source bar
Mon | 2019-08-05 | 57.69 | 58.81 | -1.91% | 2 | no cross-source bar
Tue | 2019-10-15 | 60.28 | 60.51 | -0.38% | 2 | no cross-source bar
Mon | 2019-11-04 | 60.56 | 60.89 | -0.54% | 2 | no cross-source bar
Thu | 2019-11-07 | 60.80 | 60.91 | -0.19% | 4 | no cross-source bar
Mon | 2020-02-24 | 63.16 | 63.42 | -0.41% | 7 | no cross-source bar
Thu | 2020-03-05 | 62.03 | 63.11 | -1.71% | 27 | no cross-source bar
Wed | 2020-05-06 | 57.01 | 57.19 | -0.32% | 2 | no cross-source bar
Thu | 2020-06-11 | 58.11 | 58.26 | -0.26% | 2 | no cross-source bar
Wed | 2020-06-24 | 57.91 | 58.66 | -1.28% | 4 | no cross-source bar
Mon | 2020-09-21 | 62.83 | 63.66 | -1.31% | 7 | no cross-source bar
Mon | 2020-10-26 | 64.55 | 64.76 | -0.33% | 8 | no cross-source bar
Mon | 2021-01-11 | 66.33 | 66.54 | -0.32% | 40 | no cross-source bar
Wed | 2021-06-16 | 69.79 | 70.21 | -0.60% | 19 | no cross-source bar
Fri | 2021-09-17 | 71.36 | 71.64 | -0.39% | 25 | no cross-source bar
Tue | 2021-11-30 | 70.29 | 71.20 | -1.29% | 3 | ref 70.29 OK
Fri | 2022-02-11 | 75.25 | 75.61 | -0.47% | 4 | ref 75.25 OK
Tue | 2022-02-22 | 75.44 | 75.99 | -0.72% | 23 | ref 75.44 OK
Tue | 2022-05-10 | 76.16 | 76.30 | -0.19% | 3 | ref 76.16 OK
Wed | 2022-05-18 | 71.83 | 76.42 | -6.01% | 44 | ref 71.83 OK
Tue | 2022-08-30 | 73.56 | 73.92 | -0.49% | 8 | ref 73.56 OK
Tue | 2022-09-13 | 71.79 | 74.16 | -3.19% | 31 | ref 71.79 OK
Thu | 2023-01-12 | 74.39 | 74.75 | -0.48% | 49 | ref 74.39 OK
Mon | 2023-05-22 | 74.77 | 75.20 | -0.57% | 39 | ref 74.77 OK
Tue | 2023-08-15 | 73.63 | 74.36 | -0.98% | 63 | ref 73.63 OK
Thu | 2024-04-04 | 74.21 | 74.50 | -0.39% | 12 | ref 74.21 OK
Fri | 2024-06-28 | 76.58 | 76.82 | -0.32% | 4 | ref 76.58 OK
Mon | 2024-10-07 | 80.66 | 81.48 | -1.00% | 5 | ref 80.66 OK
Mon | 2024-10-21 | 81.55 | 82.15 | -0.73% | 24 | ref 81.55 OK
Tue | 2024-12-17 | 81.47 | 81.48 | -0.01% | 25 | ref 81.47 OK
Tue | 2025-01-28 | 78.76 | 79.92 | -1.45% | 9 | ref 78.76 OK
Wed | 2025-03-12 | 79.70 | 79.73 | -0.04% | 3 | ref 79.70 OK
Tue | 2025-03-18 | 79.75 | 79.82 | -0.09% | 7 | ref 79.75 OK
Fri | 2025-04-04 | 78.46 | 80.64 | -2.70% | 6 | ref 78.46 OK
Fri | 2025-04-25 | 80.84 | 80.91 | -0.08% | 2 | ref 80.84 OK
Tue | 2025-05-13 | 79.94 | 80.70 | -0.94% | 2 | ref 79.94 OK
Tue | 2025-06-17 | 80.53 | 81.21 | -0.83% | 3 | ref 80.53 OK
Tue | 2025-06-24 | 81.33 | 81.44 | -0.13% | 5 | ref 81.33 OK
Tue | 2025-07-08 | 81.35 | 81.45 | -0.12% | 10 | ref 81.35 OK
Mon | 2025-07-28 | 80.66 | 81.44 | -0.96% | 7 | ref 80.66 OK
Mon | 2025-08-25 | 81.06 | 81.34 | -0.34% | 65 | ref 81.06 OK
Mon | 2025-12-22 | 77.88 | 78.07 | -0.24% | 2 | ref 77.88 OK
Wed | 2025-12-31 | 77.68 | 77.95 | -0.34% | 5 | ref 77.68 OK
Tue | 2026-03-17 | 84.70 | 84.86 | -0.19% | 31 | ref 84.70 OK
Fri | 2026-05-29 | 82.91 | 83.04 | -0.16% | 5 | ref 82.91 OK
Thu | 2026-06-18 | 83.30 | 83.63 | -0.40% | 2 | ref 83.30 OK
Tue | 2026-06-30 | 83.07 | 83.89 | -0.97% | 2 | ref 83.07 OK
Thu | 2026-07-09 | 83.20 | 84.07 | -1.04% | 1 | ref 83.20 OK
Tue | 2026-07-14 | 83.42 | 84.11 | -0.82% | 2 | ref 83.42 OK
Thu | 2026-07-23 | 83.21 | 84.18 | -1.15% | 2 | ref 83.21 OK
Fri | 2026-09-04 | 84.58 | 85.03 | -0.53% | 25 | ref 84.58 OK

### 50-day SMA episode ledger 2024-to-date: 26 alert(s) of 36 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2024-04-04 | 74.21 | 74.50 | -0.39% | 12 | 18 days | Mon 2024-04-22 | -2.11% on Mon 2024-04-15 | ALERT | ref 74.21 OK
2 | Fri 2024-06-28 | 76.58 | 76.82 | -0.32% | 4 | 7 days | Fri 2024-07-05 | -1.08% on Mon 2024-07-01 | ALERT | ref 76.58 OK
3 | Mon 2024-07-15 | 77.00 | 77.17 | -0.22% | 1 | 1 days | Tue 2024-07-16 | -0.22% on Mon 2024-07-15 | noise (shallow gap -0.22% > -1%; below only 1 day(s) < 2) | ref 77.00 OK
4 | Thu 2024-10-03 | 81.20 | 81.36 | -0.19% | 1 | 1 days | Fri 2024-10-04 | -0.19% on Thu 2024-10-03 | noise (shallow gap -0.19% > -1%; below only 1 day(s) < 2) | ref 81.20 OK
5 | Mon 2024-10-07 | 80.66 | 81.48 | -1.00% | 5 | 7 days | Mon 2024-10-14 | -1.00% on Mon 2024-10-07 | ALERT | ref 80.66 OK
6 | Mon 2024-10-21 | 81.55 | 82.15 | -0.73% | 24 | 32 days | Fri 2024-11-22 | -3.13% on Wed 2024-11-06 | ALERT | ref 81.55 OK
7 | Tue 2024-12-17 | 81.47 | 81.48 | -0.01% | 25 | 41 days | Mon 2025-01-27 | -5.22% on Fri 2025-01-10 | ALERT | ref 81.47 OK
8 | Tue 2025-01-28 | 78.76 | 79.92 | -1.45% | 9 | 13 days | Mon 2025-02-10 | -1.45% on Tue 2025-02-04 | ALERT | ref 78.76 OK
9 | Wed 2025-03-12 | 79.70 | 79.73 | -0.04% | 3 | 5 days | Mon 2025-03-17 | -0.50% on Thu 2025-03-13 | ALERT | ref 79.70 OK
10 | Tue 2025-03-18 | 79.75 | 79.82 | -0.09% | 7 | 9 days | Thu 2025-03-27 | -1.67% on Tue 2025-03-25 | ALERT | ref 79.75 OK
11 | Fri 2025-04-04 | 78.46 | 80.64 | -2.70% | 6 | 10 days | Mon 2025-04-14 | -5.22% on Tue 2025-04-08 | ALERT | ref 78.46 OK
12 | Wed 2025-04-16 | 80.16 | 80.71 | -0.68% | 1 | 1 days | Thu 2025-04-17 | -0.68% on Wed 2025-04-16 | noise (shallow gap -0.68% > -1%; below only 1 day(s) < 2) | ref 80.16 OK
13 | Fri 2025-04-25 | 80.84 | 80.91 | -0.08% | 2 | 4 days | Tue 2025-04-29 | -0.40% on Mon 2025-04-28 | ALERT | ref 80.84 OK
14 | Tue 2025-05-13 | 79.94 | 80.70 | -0.94% | 2 | 2 days | Thu 2025-05-15 | -1.41% on Wed 2025-05-14 | ALERT | ref 79.94 OK
15 | Fri 2025-06-13 | 80.96 | 81.18 | -0.27% | 1 | 3 days | Mon 2025-06-16 | -0.27% on Fri 2025-06-13 | noise (shallow gap -0.27% > -1%; below only 1 day(s) < 2) | ref 80.96 OK
16 | Tue 2025-06-17 | 80.53 | 81.21 | -0.83% | 3 | 6 days | Mon 2025-06-23 | -1.03% on Wed 2025-06-18 | ALERT | ref 80.53 OK
17 | Tue 2025-06-24 | 81.33 | 81.44 | -0.13% | 5 | 7 days | Tue 2025-07-01 | -1.52% on Thu 2025-06-26 | ALERT | ref 81.33 OK
18 | Tue 2025-07-08 | 81.35 | 81.45 | -0.12% | 10 | 14 days | Tue 2025-07-22 | -1.65% on Tue 2025-07-15 | ALERT | ref 81.35 OK
19 | Thu 2025-07-24 | 81.36 | 81.38 | -0.03% | 1 | 1 days | Fri 2025-07-25 | -0.03% on Thu 2025-07-24 | noise (shallow gap -0.03% > -1%; below only 1 day(s) < 2) | ref 81.36 OK
20 | Mon 2025-07-28 | 80.66 | 81.44 | -0.96% | 7 | 9 days | Wed 2025-08-06 | -1.94% on Thu 2025-07-31 | ALERT | ref 80.66 OK
21 | Mon 2025-08-25 | 81.06 | 81.34 | -0.34% | 65 | 92 days | Tue 2025-11-25 | -4.25% on Mon 2025-11-03 | ALERT | ref 81.06 OK
22 | Mon 2025-12-08 | 77.81 | 77.90 | -0.11% | 1 | 1 days | Tue 2025-12-09 | -0.11% on Mon 2025-12-08 | noise (shallow gap -0.11% > -1%; below only 1 day(s) < 2) | ref 77.81 OK
23 | Mon 2025-12-22 | 77.88 | 78.07 | -0.24% | 2 | 2 days | Wed 2025-12-24 | -0.71% on Tue 2025-12-23 | ALERT | ref 77.88 OK
24 | Wed 2025-12-31 | 77.68 | 77.95 | -0.34% | 5 | 8 days | Thu 2026-01-08 | -1.49% on Wed 2026-01-07 | ALERT | ref 77.68 OK
25 | Thu 2026-03-12 | 84.25 | 84.44 | -0.23% | 1 | 1 days | Fri 2026-03-13 | -0.23% on Thu 2026-03-12 | noise (shallow gap -0.23% > -1%; below only 1 day(s) < 2) | ref 84.25 OK
26 | Tue 2026-03-17 | 84.70 | 84.86 | -0.19% | 31 | 44 days | Thu 2026-04-30 | -4.85% on Tue 2026-03-24 | ALERT | ref 84.70 OK
27 | Mon 2026-05-04 | 83.54 | 83.80 | -0.31% | 1 | 1 days | Tue 2026-05-05 | -0.31% on Mon 2026-05-04 | noise (shallow gap -0.31% > -1%; below only 1 day(s) < 2) | ref 83.54 OK
28 | Fri 2026-05-29 | 82.91 | 83.04 | -0.16% | 5 | 7 days | Fri 2026-06-05 | -1.48% on Tue 2026-06-02 | ALERT | ref 82.91 OK
29 | Mon 2026-06-08 | 83.07 | 83.17 | -0.12% | 1 | 1 days | Tue 2026-06-09 | -0.12% on Mon 2026-06-08 | noise (shallow gap -0.12% > -1%; below only 1 day(s) < 2) | ref 83.07 OK
30 | Thu 2026-06-18 | 83.30 | 83.63 | -0.40% | 2 | 5 days | Tue 2026-06-23 | -1.71% on Mon 2026-06-22 | ALERT | ref 83.30 OK
31 | Tue 2026-06-30 | 83.07 | 83.89 | -0.97% | 2 | 2 days | Thu 2026-07-02 | -0.97% on Tue 2026-06-30 | ALERT | ref 83.07 OK
32 | Thu 2026-07-09 | 83.20 | 84.07 | -1.04% | 1 | 1 days | Fri 2026-07-10 | -1.04% on Thu 2026-07-09 | ALERT | ref 83.20 OK
33 | Tue 2026-07-14 | 83.42 | 84.11 | -0.82% | 2 | 2 days | Thu 2026-07-16 | -0.82% on Tue 2026-07-14 | ALERT | ref 83.42 OK
34 | Tue 2026-07-21 | 84.06 | 84.18 | -0.14% | 1 | 1 days | Wed 2026-07-22 | -0.14% on Tue 2026-07-21 | noise (shallow gap -0.14% > -1%; below only 1 day(s) < 2) | ref 84.06 OK
35 | Thu 2026-07-23 | 83.21 | 84.18 | -1.15% | 2 | 4 days | Mon 2026-07-27 | -1.15% on Thu 2026-07-23 | ALERT | ref 83.21 OK
36 | Fri 2026-09-04 | 84.58 | 85.03 | -0.53% | 25 | 38 days | Mon 2026-10-12 | -4.87% on Thu 2026-10-01 | ALERT | ref 84.58 OK

### 50-month SMA episode ledger: 4 alert(s) of 4 raw episode(s)

# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-04-30 | 50.45 | 50.93 | -0.95% | 2 | 60 days | Fri 2018-06-29 (recovered +0.63% above SMA) | -2.75% on Thu 2018-05-31 | ALERT | no cross-source bar
2 | Mon 2018-12-31 | 50.78 | 52.28 | -2.87% | 1 | 31 days | Thu 2019-01-31 (recovered +1.96% above SMA) | -2.87% on Mon 2018-12-31 | ALERT | no cross-source bar
3 | Tue 2020-03-31 | 54.47 | 55.16 | -1.25% | 1 | 30 days | Thu 2020-04-30 (recovered +5.34% above SMA) | -1.25% on Tue 2020-03-31 | ALERT | no cross-source bar
4 | Tue 2023-10-31 | 67.86 | 68.91 | -1.52% | 1 | 30 days | Thu 2023-11-30 (recovered +2.27% above SMA) | -1.52% on Tue 2023-10-31 | ALERT | ref 67.86 OK

### Removed as noise: 22 total (22 daily below; 0 monthly see ledger above)

2018-10-26 (Fri), gap -0.54%, below 1 bars; 2018-11-21 (Wed), gap -0.09%, below 1 bars; 2019-08-12 (Mon), gap -0.25%, below 1 bars; 2019-08-14 (Wed), gap -0.88%, below 1 bars; 2019-10-02 (Wed), gap -0.46%, below 1 bars; 2019-10-08 (Tue), gap -0.08%, below 1 bars; 2020-04-21 (Tue), gap -0.77%, below 1 bars; 2020-04-23 (Thu), gap -0.29%, below 1 bars; 2020-10-06 (Tue), gap -0.03%, below 1 bars; 2021-10-27 (Wed), gap -0.03%, below 1 bars; 2022-01-26 (Wed), gap -0.53%, below 1 bars; 2023-01-05 (Thu), gap -0.86%, below 1 bars; 2024-07-15 (Mon), gap -0.22%, below 1 bars; 2024-10-03 (Thu), gap -0.19%, below 1 bars; 2025-04-16 (Wed), gap -0.68%, below 1 bars; 2025-06-13 (Fri), gap -0.27%, below 1 bars; 2025-07-24 (Thu), gap -0.03%, below 1 bars; 2025-12-08 (Mon), gap -0.11%, below 1 bars; 2026-03-12 (Thu), gap -0.23%, below 1 bars; 2026-05-04 (Mon), gap -0.31%, below 1 bars; 2026-06-08 (Mon), gap -0.12%, below 1 bars; 2026-07-21 (Tue), gap -0.14%, below 1 bars

## RSP — Invesco S&P 500 Equal Weight ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 51 of 70 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 99.23 | 102.21 | -2.92% | 13 | no cross-source bar
Tue | 2018-02-27 | 101.94 | 102.56 | -0.60% | 8 | no cross-source bar
Wed | 2018-03-14 | 102.72 | 102.82 | -0.09% | 22 | no cross-source bar
Fri | 2018-04-20 | 100.28 | 100.60 | -0.32% | 5 | no cross-source bar
Mon | 2018-04-30 | 99.85 | 100.67 | -0.82% | 7 | no cross-source bar
Wed | 2018-06-27 | 101.30 | 101.81 | -0.50% | 2 | no cross-source bar
Mon | 2018-07-02 | 101.85 | 101.86 | -0.01% | 2 | no cross-source bar
Thu | 2018-10-04 | 105.93 | 106.38 | -0.42% | 41 | no cross-source bar
Tue | 2018-12-04 | 99.80 | 101.61 | -1.78% | 29 | no cross-source bar
Mon | 2019-05-13 | 103.35 | 105.53 | -2.07% | 19 | no cross-source bar
Fri | 2019-08-02 | 106.46 | 106.96 | -0.47% | 23 | no cross-source bar
Tue | 2019-10-01 | 106.40 | 106.82 | -0.39% | 8 | no cross-source bar
Fri | 2020-01-31 | 113.54 | 114.85 | -1.14% | 2 | no cross-source bar
Mon | 2020-02-24 | 114.01 | 116.31 | -1.98% | 44 | no cross-source bar
Mon | 2020-09-21 | 106.56 | 108.93 | -2.18% | 10 | no cross-source bar
Tue | 2020-10-27 | 110.15 | 110.60 | -0.41% | 5 | no cross-source bar
Fri | 2021-06-18 | 146.65 | 149.17 | -1.69% | 2 | no cross-source bar
Thu | 2021-07-15 | 150.43 | 150.46 | -0.02% | 4 | no cross-source bar
Fri | 2021-09-17 | 153.04 | 153.51 | -0.30% | 4 | no cross-source bar
Tue | 2021-09-28 | 152.00 | 153.75 | -1.14% | 12 | no cross-source bar
Tue | 2021-11-30 | 153.59 | 156.71 | -1.99% | 5 | ref 153.59 OK
Fri | 2021-12-17 | 156.96 | 158.12 | -0.74% | 3 | ref 156.96 OK
Tue | 2022-01-18 | 159.01 | 159.93 | -0.57% | 16 | ref 159.01 OK
Thu | 2022-02-10 | 157.40 | 158.30 | -0.57% | 24 | ref 157.40 OK
Fri | 2022-04-22 | 152.39 | 154.99 | -1.68% | 60 | ref 152.39 OK
Wed | 2022-08-31 | 140.76 | 141.91 | -0.81% | 4 | ref 140.76 OK
Tue | 2022-09-13 | 141.28 | 143.05 | -1.24% | 32 | ref 141.28 OK
Mon | 2022-12-19 | 139.63 | 140.37 | -0.53% | 2 | ref 139.63 OK
Thu | 2022-12-22 | 140.39 | 141.09 | -0.50% | 7 | ref 140.39 OK
Fri | 2023-02-24 | 146.85 | 147.24 | -0.27% | 4 | ref 146.85 OK
Tue | 2023-03-07 | 146.43 | 147.90 | -1.00% | 28 | ref 146.43 OK
Tue | 2023-04-25 | 142.72 | 144.48 | -1.22% | 3 | ref 142.72 OK
Tue | 2023-05-02 | 142.84 | 143.63 | -0.55% | 12 | ref 142.84 OK
Tue | 2023-05-23 | 141.55 | 142.41 | -0.61% | 7 | ref 141.55 OK
Tue | 2023-08-15 | 149.25 | 150.06 | -0.54% | 11 | ref 149.25 OK
Thu | 2023-08-31 | 149.92 | 150.49 | -0.38% | 52 | ref 149.92 OK
Fri | 2024-04-12 | 161.98 | 163.42 | -0.88% | 17 | ref 161.98 OK
Tue | 2024-05-28 | 164.79 | 164.81 | -0.01% | 3 | ref 164.79 OK
Wed | 2024-06-26 | 163.96 | 164.28 | -0.19% | 9 | ref 163.96 OK
Mon | 2024-08-05 | 162.83 | 166.11 | -1.97% | 3 | ref 162.83 OK
Thu | 2024-10-31 | 176.29 | 176.91 | -0.35% | 3 | ref 176.29 OK
Mon | 2024-12-16 | 181.56 | 181.90 | -0.19% | 22 | ref 181.56 OK
Mon | 2025-02-03 | 180.25 | 180.62 | -0.20% | 2 | ref 180.25 OK
Mon | 2025-03-03 | 178.26 | 179.03 | -0.43% | 43 | ref 178.26 OK
Fri | 2025-10-10 | 185.12 | 187.54 | -1.29% | 2 | ref 185.12 OK
Thu | 2025-10-16 | 187.06 | 187.94 | -0.47% | 2 | ref 187.06 OK
Wed | 2025-10-29 | 188.33 | 188.86 | -0.28% | 9 | ref 188.33 OK
Thu | 2025-11-13 | 188.03 | 188.86 | -0.44% | 8 | ref 188.03 OK
Fri | 2026-03-06 | 198.15 | 199.27 | -0.56% | 23 | ref 198.15 OK
Tue | 2026-09-08 | 216.73 | 217.25 | -0.24% | 30 | ref 216.73 OK
Thu | 2026-11-19 | 211.63 | 214.95 | -1.54% | 4 | ref 211.63 OK

### 50-day SMA episode ledger 2024-to-date: 15 alert(s) of 24 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2024-04-12 | 161.98 | 163.42 | -0.88% | 17 | 25 days | Tue 2024-05-07 | -2.67% on Thu 2024-04-18 | ALERT | ref 161.98 OK
2 | Tue 2024-05-28 | 164.79 | 164.81 | -0.01% | 3 | 3 days | Fri 2024-05-31 | -1.17% on Wed 2024-05-29 | ALERT | ref 164.79 OK
3 | Tue 2024-06-04 | 164.40 | 164.63 | -0.14% | 1 | 1 days | Wed 2024-06-05 | -0.14% on Tue 2024-06-04 | noise (shallow gap -0.14% > -1%; below only 1 day(s) < 2) | ref 164.40 OK
4 | Tue 2024-06-11 | 164.32 | 164.34 | -0.01% | 1 | 1 days | Wed 2024-06-12 | -0.01% on Tue 2024-06-11 | noise (shallow gap -0.01% > -1%; below only 1 day(s) < 2) | ref 164.32 OK
5 | Fri 2024-06-14 | 163.68 | 164.22 | -0.33% | 1 | 3 days | Mon 2024-06-17 | -0.33% on Fri 2024-06-14 | noise (shallow gap -0.33% > -1%; below only 1 day(s) < 2) | ref 163.68 OK
6 | Wed 2024-06-26 | 163.96 | 164.28 | -0.19% | 9 | 14 days | Wed 2024-07-10 | -0.97% on Mon 2024-07-01 | ALERT | ref 163.96 OK
7 | Mon 2024-08-05 | 162.83 | 166.11 | -1.97% | 3 | 3 days | Thu 2024-08-08 | -1.97% on Mon 2024-08-05 | ALERT | ref 162.83 OK
8 | Mon 2024-08-12 | 165.85 | 166.20 | -0.21% | 1 | 1 days | Tue 2024-08-13 | -0.21% on Mon 2024-08-12 | noise (shallow gap -0.21% > -1%; below only 1 day(s) < 2) | ref 165.85 OK
9 | Thu 2024-10-31 | 176.29 | 176.91 | -0.35% | 3 | 5 days | Tue 2024-11-05 | -0.35% on Thu 2024-10-31 | ALERT | ref 176.29 OK
10 | Mon 2024-12-16 | 181.56 | 181.90 | -0.19% | 22 | 36 days | Tue 2025-01-21 | -4.17% on Thu 2024-12-19 | ALERT | ref 181.56 OK
11 | Mon 2025-02-03 | 180.25 | 180.62 | -0.20% | 2 | 2 days | Wed 2025-02-05 | -0.20% on Mon 2025-02-03 | ALERT | ref 180.25 OK
12 | Fri 2025-02-07 | 180.22 | 180.43 | -0.11% | 1 | 3 days | Mon 2025-02-10 | -0.11% on Fri 2025-02-07 | noise (shallow gap -0.11% > -1%; below only 1 day(s) < 2) | ref 180.22 OK
13 | Wed 2025-02-12 | 179.70 | 180.02 | -0.18% | 1 | 1 days | Thu 2025-02-13 | -0.18% on Wed 2025-02-12 | noise (shallow gap -0.18% > -1%; below only 1 day(s) < 2) | ref 179.70 OK
14 | Thu 2025-02-27 | 178.20 | 179.14 | -0.52% | 1 | 1 days | Fri 2025-02-28 | -0.52% on Thu 2025-02-27 | noise (shallow gap -0.52% > -1%; below only 1 day(s) < 2) | ref 178.20 OK
15 | Mon 2025-03-03 | 178.26 | 179.03 | -0.43% | 43 | 60 days | Fri 2025-05-02 | -13.10% on Tue 2025-04-08 | ALERT | ref 178.26 OK
16 | Tue 2025-05-06 | 170.05 | 170.17 | -0.07% | 1 | 1 days | Wed 2025-05-07 | -0.07% on Tue 2025-05-06 | noise (shallow gap -0.07% > -1%; below only 1 day(s) < 2) | ref 170.05 OK
17 | Fri 2025-10-10 | 185.12 | 187.54 | -1.29% | 2 | 4 days | Tue 2025-10-14 | -1.29% on Fri 2025-10-10 | ALERT | ref 185.12 OK
18 | Thu 2025-10-16 | 187.06 | 187.94 | -0.47% | 2 | 4 days | Mon 2025-10-20 | -0.47% on Thu 2025-10-16 | ALERT | ref 187.06 OK
19 | Wed 2025-10-29 | 188.33 | 188.86 | -0.28% | 9 | 13 days | Tue 2025-11-11 | -1.47% on Thu 2025-11-06 | ALERT | ref 188.33 OK
20 | Thu 2025-11-13 | 188.03 | 188.86 | -0.44% | 8 | 12 days | Tue 2025-11-25 | -3.35% on Thu 2025-11-20 | ALERT | ref 188.03 OK
21 | Fri 2026-03-06 | 198.15 | 199.27 | -0.56% | 23 | 34 days | Thu 2026-04-09 | -5.30% on Mon 2026-03-30 | ALERT | ref 198.15 OK
22 | Fri 2026-04-10 | 196.65 | 197.95 | -0.66% | 1 | 3 days | Mon 2026-04-13 | -0.66% on Fri 2026-04-10 | noise (shallow gap -0.66% > -1%; below only 1 day(s) < 2) | ref 196.65 OK
23 | Tue 2026-09-08 | 216.73 | 217.25 | -0.24% | 30 | 42 days | Tue 2026-10-20 | -4.04% on Wed 2026-09-30 | ALERT | ref 216.73 OK
24 | Thu 2026-11-19 | 211.63 | 214.95 | -1.54% | 4 | 6 days | Wed 2026-11-25 | -3.43% on Fri 2026-11-20 | ALERT | ref 211.63 OK

### 50-month SMA episode ledger: 1 alert(s) of 1 raw episode(s)

# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 84.02 | 96.62 | -13.04% | 2 | 59 days | Fri 2020-05-29 (recovered +3.27% above SMA) | -13.04% on Tue 2020-03-31 | ALERT | no cross-source bar

### Removed as noise: 19 total (19 daily below; 0 monthly see ledger above)

2021-01-29 (Fri), gap -0.47%, below 1 bars; 2021-06-23 (Wed), gap -0.20%, below 1 bars; 2021-07-08 (Thu), gap -0.22%, below 1 bars; 2021-11-26 (Fri), gap -0.06%, below 1 bars; 2021-12-14 (Tue), gap -0.09%, below 1 bars; 2022-04-12 (Tue), gap -0.17%, below 1 bars; 2022-07-26 (Tue), gap -0.18%, below 1 bars; 2022-11-03 (Thu), gap -0.19%, below 1 bars; 2023-01-05 (Thu), gap -0.60%, below 1 bars; 2023-04-20 (Thu), gap -0.01%, below 1 bars; 2024-06-04 (Tue), gap -0.14%, below 1 bars; 2024-06-11 (Tue), gap -0.01%, below 1 bars; 2024-06-14 (Fri), gap -0.33%, below 1 bars; 2024-08-12 (Mon), gap -0.21%, below 1 bars; 2025-02-07 (Fri), gap -0.11%, below 1 bars; 2025-02-12 (Wed), gap -0.18%, below 1 bars; 2025-02-27 (Thu), gap -0.52%, below 1 bars; 2025-05-06 (Tue), gap -0.07%, below 1 bars; 2026-04-10 (Fri), gap -0.66%, below 1 bars

## SOXX — iShares Semiconductor ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 69 of 80 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 18.91 | 19.59 | -3.47% | 1 | no cross-source bar
Wed | 2018-02-07 | 19.18 | 19.56 | -1.98% | 5 | no cross-source bar
Fri | 2018-03-23 | 19.95 | 20.40 | -2.22% | 1 | no cross-source bar
Tue | 2018-03-27 | 20.01 | 20.42 | -2.00% | 14 | no cross-source bar
Wed | 2018-04-18 | 20.24 | 20.24 | -0.02% | 15 | no cross-source bar
Mon | 2018-06-25 | 20.09 | 20.38 | -1.43% | 10 | no cross-source bar
Wed | 2018-07-11 | 20.15 | 20.55 | -1.93% | 11 | no cross-source bar
Fri | 2018-07-27 | 20.68 | 20.68 | -0.02% | 4 | no cross-source bar
Fri | 2018-08-10 | 20.44 | 20.70 | -1.25% | 10 | no cross-source bar
Wed | 2018-09-12 | 20.34 | 20.58 | -1.13% | 2 | no cross-source bar
Tue | 2018-09-25 | 20.66 | 20.68 | -0.08% | 48 | no cross-source bar
Tue | 2018-12-04 | 18.27 | 18.77 | -2.67% | 23 | no cross-source bar
Mon | 2019-05-13 | 21.31 | 21.98 | -3.06% | 31 | no cross-source bar
Mon | 2019-08-05 | 21.52 | 21.86 | -1.56% | 3 | no cross-source bar
Mon | 2019-08-12 | 21.86 | 22.09 | -1.06% | 1 | no cross-source bar
Wed | 2019-08-14 | 21.81 | 22.17 | -1.64% | 2 | no cross-source bar
Fri | 2019-08-23 | 21.87 | 22.38 | -2.28% | 4 | no cross-source bar
Fri | 2020-01-31 | 27.01 | 27.39 | -1.39% | 2 | no cross-source bar
Mon | 2020-02-24 | 27.18 | 28.28 | -3.88% | 35 | no cross-source bar
Tue | 2020-04-21 | 23.92 | 24.74 | -3.33% | 1 | no cross-source bar
Tue | 2020-09-08 | 31.91 | 32.34 | -1.34% | 1 | no cross-source bar
Thu | 2020-09-10 | 32.33 | 32.45 | -0.37% | 2 | no cross-source bar
Fri | 2020-09-18 | 32.69 | 32.75 | -0.17% | 2 | no cross-source bar
Wed | 2020-09-23 | 32.09 | 32.84 | -2.27% | 3 | no cross-source bar
Wed | 2020-10-28 | 33.55 | 34.16 | -1.79% | 1 | no cross-source bar
Fri | 2020-10-30 | 33.94 | 34.20 | -0.76% | 2 | no cross-source bar
Wed | 2021-03-03 | 44.95 | 45.06 | -0.26% | 8 | no cross-source bar
Thu | 2021-03-18 | 44.97 | 45.70 | -1.58% | 2 | no cross-source bar
Tue | 2021-03-23 | 45.27 | 45.82 | -1.19% | 3 | no cross-source bar
Fri | 2021-04-30 | 46.89 | 46.89 | -0.00% | 5 | no cross-source bar
Mon | 2021-05-10 | 44.83 | 46.78 | -4.16% | 10 | no cross-source bar
Fri | 2021-07-16 | 47.42 | 47.76 | -0.72% | 2 | no cross-source bar
Tue | 2021-08-17 | 49.41 | 49.47 | -0.13% | 4 | no cross-source bar
Tue | 2021-09-28 | 50.36 | 51.08 | -1.41% | 14 | no cross-source bar
Fri | 2022-01-07 | 57.92 | 58.47 | -0.95% | 2 | ref 57.92 OK
Thu | 2022-01-13 | 58.07 | 58.90 | -1.40% | 1 | ref 58.07 OK
Tue | 2022-01-18 | 56.80 | 58.99 | -3.71% | 44 | ref 56.80 OK
Wed | 2022-03-23 | 51.55 | 52.56 | -1.93% | 1 | ref 51.55 OK
Tue | 2022-04-05 | 49.99 | 51.99 | -3.83% | 40 | ref 49.99 OK
Fri | 2022-06-03 | 46.78 | 47.19 | -0.88% | 2 | ref 46.78 OK
Wed | 2022-06-08 | 46.23 | 46.75 | -1.12% | 27 | ref 46.23 OK
Mon | 2022-08-29 | 42.00 | 42.75 | -1.76% | 50 | ref 42.00 OK
Thu | 2022-12-22 | 38.73 | 39.11 | -0.96% | 9 | ref 38.73 OK
Wed | 2023-04-19 | 46.70 | 46.88 | -0.39% | 18 | ref 46.70 OK
Wed | 2023-08-09 | 55.64 | 56.16 | -0.92% | 15 | ref 55.64 OK
Thu | 2023-09-07 | 55.17 | 56.30 | -2.01% | 25 | ref 55.17 OK
Fri | 2023-10-13 | 52.97 | 54.20 | -2.27% | 17 | ref 52.97 OK
Mon | 2024-04-15 | 71.77 | 72.65 | -1.21% | 15 | ref 71.77 OK
Tue | 2024-05-07 | 72.90 | 73.14 | -0.33% | 3 | ref 72.90 OK
Fri | 2024-07-19 | 78.81 | 80.95 | -2.63% | 1 | ref 78.81 OK
Tue | 2024-07-23 | 80.86 | 81.29 | -0.53% | 41 | ref 80.86 OK
Fri | 2024-09-20 | 74.56 | 75.17 | -0.81% | 2 | ref 74.56 OK
Thu | 2024-10-31 | 72.75 | 75.29 | -3.38% | 4 | ref 72.75 OK
Tue | 2024-11-12 | 74.37 | 75.22 | -1.13% | 23 | ref 74.37 OK
Wed | 2024-12-18 | 71.86 | 74.36 | -3.36% | 4 | ref 71.86 OK
Mon | 2024-12-30 | 72.43 | 73.74 | -1.78% | 3 | ref 72.43 OK
Fri | 2025-01-10 | 72.73 | 73.42 | -0.93% | 3 | ref 72.73 OK
Mon | 2025-01-27 | 70.85 | 73.41 | -3.49% | 7 | ref 70.85 OK
Thu | 2025-02-06 | 73.43 | 73.47 | -0.04% | 5 | ref 73.43 OK
Mon | 2025-02-24 | 72.91 | 73.83 | -1.25% | 48 | ref 72.91 OK
Mon | 2025-05-05 | 62.86 | 63.05 | -0.30% | 2 | ref 62.86 OK
Tue | 2025-09-02 | 80.94 | 81.26 | -0.39% | 3 | ref 80.94 OK
Tue | 2025-11-18 | 92.33 | 94.48 | -2.28% | 6 | ref 92.33 OK
Wed | 2025-12-17 | 95.08 | 98.26 | -3.24% | 2 | ref 95.08 OK
Thu | 2026-03-05 | 112.59 | 113.00 | -0.36% | 4 | ref 112.59 OK
Thu | 2026-03-12 | 110.06 | 113.96 | -3.42% | 16 | ref 110.06 OK
Mon | 2026-07-13 | 184.54 | 186.77 | -1.19% | 1 | ref 184.54 OK
Wed | 2026-07-15 | 185.09 | 188.07 | -1.59% | 46 | ref 185.09 OK
Wed | 2026-10-14 | 173.14 | 179.48 | -3.53% | 32 | ref 173.14 OK

### 50-day SMA episode ledger 2024-to-date: 22 alert(s) of 24 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 71.77 | 72.65 | -1.21% | 15 | 21 days | Mon 2024-05-06 | -9.23% on Fri 2024-04-19 | ALERT | ref 71.77 OK
2 | Tue 2024-05-07 | 72.90 | 73.14 | -0.33% | 3 | 3 days | Fri 2024-05-10 | -0.71% on Thu 2024-05-09 | ALERT | ref 72.90 OK
3 | Fri 2024-07-19 | 78.81 | 80.95 | -2.63% | 1 | 3 days | Mon 2024-07-22 | -2.63% on Fri 2024-07-19 | ALERT | ref 78.81 OK
4 | Tue 2024-07-23 | 80.86 | 81.29 | -0.53% | 41 | 58 days | Thu 2024-09-19 | -17.43% on Wed 2024-08-07 | ALERT | ref 80.86 OK
5 | Fri 2024-09-20 | 74.56 | 75.17 | -0.81% | 2 | 4 days | Tue 2024-09-24 | -0.81% on Fri 2024-09-20 | ALERT | ref 74.56 OK
6 | Wed 2024-10-23 | 75.35 | 75.42 | -0.10% | 1 | 1 days | Thu 2024-10-24 | -0.10% on Wed 2024-10-23 | noise (shallow gap -0.10% > -1%; below only 1 day(s) < 2) | ref 75.35 OK
7 | Thu 2024-10-31 | 72.75 | 75.29 | -3.38% | 4 | 6 days | Wed 2024-11-06 | -3.38% on Thu 2024-10-31 | ALERT | ref 72.75 OK
8 | Tue 2024-11-12 | 74.37 | 75.22 | -1.13% | 23 | 34 days | Mon 2024-12-16 | -6.54% on Fri 2024-11-15 | ALERT | ref 74.37 OK
9 | Wed 2024-12-18 | 71.86 | 74.36 | -3.36% | 4 | 6 days | Tue 2024-12-24 | -4.78% on Thu 2024-12-19 | ALERT | ref 71.86 OK
10 | Mon 2024-12-30 | 72.43 | 73.74 | -1.78% | 3 | 4 days | Fri 2025-01-03 | -2.46% on Tue 2024-12-31 | ALERT | ref 72.43 OK
11 | Fri 2025-01-10 | 72.73 | 73.42 | -0.93% | 3 | 5 days | Wed 2025-01-15 | -1.08% on Mon 2025-01-13 | ALERT | ref 72.73 OK
12 | Mon 2025-01-27 | 70.85 | 73.41 | -3.49% | 7 | 9 days | Wed 2025-02-05 | -3.49% on Mon 2025-01-27 | ALERT | ref 70.85 OK
13 | Thu 2025-02-06 | 73.43 | 73.47 | -0.04% | 5 | 7 days | Thu 2025-02-13 | -1.61% on Fri 2025-02-07 | ALERT | ref 73.43 OK
14 | Mon 2025-02-24 | 72.91 | 73.83 | -1.25% | 48 | 67 days | Fri 2025-05-02 | -24.37% on Tue 2025-04-08 | ALERT | ref 72.91 OK
15 | Mon 2025-05-05 | 62.86 | 63.05 | -0.30% | 2 | 2 days | Wed 2025-05-07 | -0.92% on Tue 2025-05-06 | ALERT | ref 62.86 OK
16 | Tue 2025-09-02 | 80.94 | 81.26 | -0.39% | 3 | 3 days | Fri 2025-09-05 | -0.98% on Wed 2025-09-03 | ALERT | ref 80.94 OK
17 | Tue 2025-11-18 | 92.33 | 94.48 | -2.28% | 6 | 8 days | Wed 2025-11-26 | -5.68% on Thu 2025-11-20 | ALERT | ref 92.33 OK
18 | Wed 2025-12-17 | 95.08 | 98.26 | -3.24% | 2 | 2 days | Fri 2025-12-19 | -3.24% on Wed 2025-12-17 | ALERT | ref 95.08 OK
19 | Tue 2026-03-03 | 111.59 | 112.42 | -0.73% | 1 | 1 days | Wed 2026-03-04 | -0.73% on Tue 2026-03-03 | noise (shallow gap -0.73% > -1%; below only 1 day(s) < 2) | ref 111.59 OK
20 | Thu 2026-03-05 | 112.59 | 113.00 | -0.36% | 4 | 6 days | Wed 2026-03-11 | -4.68% on Fri 2026-03-06 | ALERT | ref 112.59 OK
21 | Thu 2026-03-12 | 110.06 | 113.96 | -3.42% | 16 | 25 days | Mon 2026-04-06 | -10.09% on Mon 2026-03-30 | ALERT | ref 110.06 OK
22 | Mon 2026-07-13 | 184.54 | 186.77 | -1.19% | 1 | 1 days | Tue 2026-07-14 | -1.19% on Mon 2026-07-13 | ALERT | ref 184.54 OK
23 | Wed 2026-07-15 | 185.09 | 188.07 | -1.59% | 46 | 65 days | Fri 2026-09-18 | -18.04% on Wed 2026-07-29 | ALERT | ref 185.09 OK
24 | Wed 2026-10-14 | 173.14 | 179.48 | -3.53% | 32 | 44 days so far | ONGOING as of Fri 2026-11-27 | -26.60% on Fri 2026-11-20 | ALERT | ref 173.14 OK

### 50-month SMA episode ledger: 0 alert(s) of 0 raw episode(s)

No monthly episode in the window.

### Removed as noise: 11 total (11 daily below; 0 monthly see ledger above)

2018-09-17 (Mon), gap -0.48%, below 1 bars; 2019-09-03 (Tue), gap -0.72%, below 1 bars; 2019-10-02 (Wed), gap -0.82%, below 1 bars; 2019-10-08 (Tue), gap -0.88%, below 1 bars; 2020-04-15 (Wed), gap -0.80%, below 1 bars; 2022-04-01 (Fri), gap -0.93%, below 1 bars; 2022-07-26 (Tue), gap -0.25%, below 1 bars; 2022-11-09 (Wed), gap -0.75%, below 1 bars; 2023-04-12 (Wed), gap -0.35%, below 1 bars; 2024-10-23 (Wed), gap -0.10%, below 1 bars; 2026-03-03 (Tue), gap -0.73%, below 1 bars

## QQQ — Invesco QQQ Trust

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- QQQ 50m SMA at 2025-11 (incl. live month): computed 414.28 vs TradingView 494.54 (deviation 16.229%)
- QQQ 50m SMA at 2025-11 (completed months only): computed 409.06 vs TradingView 494.54 (deviation 17.285%)
- QQQ 50m SMA at 2026-11 (incl. live month): computed 502.05 vs TradingView 494.54 (deviation 1.518%)
- QQQ 50m SMA at 2026-11 (completed months only): computed 494.58 vs TradingView 494.54 (deviation 0.009%) MATCH

### 50-day SMA alerts (de-noised): 50 of 69 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 158.12 | 160.27 | -1.34% | 1 | no cross-source bar
Wed | 2018-02-07 | 160.21 | 160.48 | -0.17% | 5 | no cross-source bar
Thu | 2018-03-22 | 162.80 | 166.25 | -2.07% | 17 | no cross-source bar
Fri | 2018-04-20 | 162.30 | 164.16 | -1.13% | 10 | no cross-source bar
Fri | 2018-10-05 | 180.15 | 182.30 | -1.18% | 68 | no cross-source bar
Mon | 2019-05-13 | 178.58 | 182.74 | -2.28% | 2 | no cross-source bar
Fri | 2019-05-17 | 183.04 | 183.49 | -0.25% | 20 | no cross-source bar
Mon | 2019-08-05 | 180.73 | 186.71 | -3.20% | 3 | no cross-source bar
Fri | 2019-08-09 | 186.49 | 187.38 | -0.48% | 2 | no cross-source bar
Wed | 2019-08-14 | 182.76 | 188.11 | -2.85% | 15 | no cross-source bar
Fri | 2019-09-27 | 187.03 | 189.02 | -1.06% | 5 | no cross-source bar
Mon | 2019-10-07 | 188.24 | 188.27 | -0.01% | 3 | no cross-source bar
Tue | 2020-02-25 | 215.37 | 220.77 | -2.45% | 34 | no cross-source bar
Thu | 2020-09-17 | 270.32 | 272.82 | -0.92% | 7 | no cross-source bar
Wed | 2020-10-28 | 271.64 | 281.10 | -3.36% | 5 | no cross-source bar
Thu | 2021-02-25 | 312.83 | 319.80 | -2.18% | 2 | no cross-source bar
Tue | 2021-03-02 | 318.40 | 320.52 | -0.66% | 11 | no cross-source bar
Thu | 2021-03-18 | 312.04 | 320.93 | -2.77% | 10 | no cross-source bar
Mon | 2021-05-10 | 325.76 | 325.87 | -0.03% | 8 | no cross-source bar
Mon | 2021-09-20 | 365.70 | 369.73 | -1.09% | 3 | no cross-source bar
Mon | 2021-09-27 | 370.35 | 370.65 | -0.08% | 15 | no cross-source bar
Fri | 2021-12-17 | 384.91 | 386.98 | -0.54% | 2 | ref 384.91 OK
Wed | 2022-01-05 | 384.29 | 393.45 | -2.33% | 52 | ref 384.29 OK
Fri | 2022-04-08 | 349.15 | 349.52 | -0.11% | 68 | ref 349.15 OK
Tue | 2022-08-30 | 301.02 | 304.71 | -1.21% | 7 | ref 301.02 OK
Tue | 2022-09-13 | 293.70 | 307.40 | -4.46% | 42 | ref 293.70 OK
Thu | 2022-12-15 | 276.89 | 278.11 | -0.44% | 17 | ref 276.89 OK
Wed | 2023-08-09 | 367.91 | 368.32 | -0.11% | 3 | ref 367.91 OK
Tue | 2023-08-15 | 366.42 | 369.66 | -0.88% | 10 | ref 366.42 OK
Fri | 2023-09-15 | 370.81 | 372.97 | -0.58% | 17 | ref 370.81 OK
Wed | 2023-10-18 | 363.37 | 366.63 | -0.89% | 12 | ref 363.37 OK
Mon | 2024-04-15 | 431.06 | 437.95 | -1.57% | 15 | ref 431.06 OK
Wed | 2024-07-24 | 463.38 | 472.50 | -1.93% | 16 | ref 463.38 OK
Wed | 2024-08-28 | 471.35 | 474.33 | -0.63% | 2 | ref 471.35 OK
Tue | 2024-09-03 | 461.81 | 473.56 | -2.48% | 7 | ref 461.81 OK
Fri | 2025-01-10 | 507.19 | 513.03 | -1.14% | 3 | ref 507.19 OK
Mon | 2025-02-24 | 519.87 | 523.60 | -0.71% | 47 | ref 519.87 OK
Mon | 2025-11-17 | 603.66 | 606.35 | -0.44% | 6 | ref 603.66 OK
Mon | 2025-12-15 | 610.54 | 613.56 | -0.49% | 4 | ref 610.54 OK
Wed | 2025-12-31 | 614.31 | 616.37 | -0.33% | 2 | ref 614.31 OK
Tue | 2026-01-20 | 608.06 | 615.95 | -1.28% | 1 | ref 608.06 OK
Tue | 2026-02-03 | 616.52 | 618.73 | -0.36% | 15 | ref 616.52 OK
Thu | 2026-02-26 | 609.24 | 615.89 | -1.08% | 28 | ref 609.24 OK
Tue | 2026-07-07 | 709.43 | 711.66 | -0.31% | 2 | ref 709.43 OK
Wed | 2026-07-15 | 717.74 | 718.07 | -0.05% | 14 | ref 717.74 OK
Thu | 2026-08-20 | 710.93 | 713.05 | -0.30% | 5 | ref 710.93 OK
Tue | 2026-09-01 | 707.64 | 710.98 | -0.47% | 2 | ref 707.64 OK
Mon | 2026-09-14 | 709.18 | 710.34 | -0.16% | 3 | ref 709.18 OK
Fri | 2026-10-16 | 709.80 | 726.77 | -2.34% | 8 | ref 709.80 OK
Thu | 2026-10-29 | 715.34 | 725.41 | -1.39% | 21 | ref 715.34 OK

### 50-day SMA episode ledger 2024-to-date: 19 alert(s) of 27 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2024-04-04 | 435.34 | 435.79 | -0.10% | 1 | 1 days | Fri 2024-04-05 | -0.10% on Thu 2024-04-04 | noise (shallow gap -0.10% > -1%; below only 1 day(s) < 2) | ref 435.34 OK
2 | Mon 2024-04-15 | 431.06 | 437.95 | -1.57% | 15 | 21 days | Mon 2024-05-06 | -5.22% on Fri 2024-04-19 | ALERT | ref 431.06 OK
3 | Wed 2024-07-24 | 463.38 | 472.50 | -1.93% | 16 | 22 days | Thu 2024-08-15 | -8.03% on Mon 2024-08-05 | ALERT | ref 463.38 OK
4 | Wed 2024-08-28 | 471.35 | 474.33 | -0.63% | 2 | 2 days | Fri 2024-08-30 | -0.71% on Thu 2024-08-29 | ALERT | ref 471.35 OK
5 | Tue 2024-09-03 | 461.81 | 473.56 | -2.48% | 7 | 9 days | Thu 2024-09-12 | -5.00% on Fri 2024-09-06 | ALERT | ref 461.81 OK
6 | Thu 2025-01-02 | 510.23 | 510.76 | -0.10% | 1 | 1 days | Fri 2025-01-03 | -0.10% on Thu 2025-01-02 | noise (shallow gap -0.10% > -1%; below only 1 day(s) < 2) | ref 510.23 OK
7 | Fri 2025-01-10 | 507.19 | 513.03 | -1.14% | 3 | 5 days | Wed 2025-01-15 | -1.60% on Tue 2025-01-14 | ALERT | ref 507.19 OK
8 | Thu 2025-01-16 | 513.08 | 514.48 | -0.27% | 1 | 1 days | Fri 2025-01-17 | -0.27% on Thu 2025-01-16 | noise (shallow gap -0.27% > -1%; below only 1 day(s) < 2) | ref 513.08 OK
9 | Mon 2025-01-27 | 514.21 | 517.07 | -0.55% | 1 | 1 days | Tue 2025-01-28 | -0.55% on Mon 2025-01-27 | noise (shallow gap -0.55% > -1%; below only 1 day(s) < 2) | ref 514.21 OK
10 | Mon 2025-02-03 | 518.11 | 518.58 | -0.09% | 1 | 1 days | Tue 2025-02-04 | -0.09% on Mon 2025-02-03 | noise (shallow gap -0.09% > -1%; below only 1 day(s) < 2) | ref 518.11 OK
11 | Mon 2025-02-24 | 519.87 | 523.60 | -0.71% | 47 | 66 days | Thu 2025-05-01 | -16.32% on Tue 2025-04-08 | ALERT | ref 519.87 OK
12 | Mon 2025-11-17 | 603.66 | 606.35 | -0.44% | 6 | 8 days | Tue 2025-11-25 | -3.53% on Thu 2025-11-20 | ALERT | ref 603.66 OK
13 | Mon 2025-12-15 | 610.54 | 613.56 | -0.49% | 4 | 4 days | Fri 2025-12-19 | -2.14% on Wed 2025-12-17 | ALERT | ref 610.54 OK
14 | Wed 2025-12-31 | 614.31 | 616.37 | -0.33% | 2 | 5 days | Mon 2026-01-05 | -0.53% on Fri 2026-01-02 | ALERT | ref 614.31 OK
15 | Tue 2026-01-20 | 608.06 | 615.95 | -1.28% | 1 | 1 days | Wed 2026-01-21 | -1.28% on Tue 2026-01-20 | ALERT | ref 608.06 OK
16 | Tue 2026-02-03 | 616.52 | 618.73 | -0.36% | 15 | 22 days | Wed 2026-02-25 | -3.59% on Thu 2026-02-05 | ALERT | ref 616.52 OK
17 | Thu 2026-02-26 | 609.24 | 615.89 | -1.08% | 28 | 41 days | Wed 2026-04-08 | -7.75% on Mon 2026-03-30 | ALERT | ref 609.24 OK
18 | Tue 2026-07-07 | 709.43 | 711.66 | -0.31% | 2 | 2 days | Thu 2026-07-09 | -0.31% on Tue 2026-07-07 | ALERT | ref 709.43 OK
19 | Mon 2026-07-13 | 711.74 | 716.16 | -0.62% | 1 | 1 days | Tue 2026-07-14 | -0.62% on Mon 2026-07-13 | noise (shallow gap -0.62% > -1%; below only 1 day(s) < 2) | ref 711.74 OK
20 | Wed 2026-07-15 | 717.74 | 718.07 | -0.05% | 14 | 20 days | Tue 2026-08-04 | -7.55% on Wed 2026-07-29 | ALERT | ref 717.74 OK
21 | Thu 2026-08-06 | 714.65 | 714.70 | -0.01% | 1 | 1 days | Fri 2026-08-07 | -0.01% on Thu 2026-08-06 | noise (shallow gap -0.01% > -1%; below only 1 day(s) < 2) | ref 714.65 OK
22 | Thu 2026-08-20 | 710.93 | 713.05 | -0.30% | 5 | 7 days | Thu 2026-08-27 | -0.97% on Mon 2026-08-24 | ALERT | ref 710.93 OK
23 | Tue 2026-09-01 | 707.64 | 710.98 | -0.47% | 2 | 2 days | Thu 2026-09-03 | -0.47% on Tue 2026-09-01 | ALERT | ref 707.64 OK
24 | Thu 2026-09-10 | 708.69 | 710.61 | -0.27% | 1 | 1 days | Fri 2026-09-11 | -0.27% on Thu 2026-09-10 | noise (shallow gap -0.27% > -1%; below only 1 day(s) < 2) | ref 708.69 OK
25 | Mon 2026-09-14 | 709.18 | 710.34 | -0.16% | 3 | 3 days | Thu 2026-09-17 | -0.77% on Tue 2026-09-15 | ALERT | ref 709.18 OK
26 | Fri 2026-10-16 | 709.80 | 726.77 | -2.34% | 8 | 12 days | Wed 2026-10-28 | -3.01% on Thu 2026-10-22 | ALERT | ref 709.80 OK
27 | Thu 2026-10-29 | 715.34 | 725.41 | -1.39% | 21 | 29 days so far | ONGOING as of Fri 2026-11-27 | -14.42% on Fri 2026-11-20 | ALERT | ref 715.34 OK

### 50-month SMA episode ledger: 1 alert(s) of 1 raw episode(s)

# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-12-30 | 266.28 | 271.23 | -1.83% | 1 | 32 days | Tue 2023-01-31 (recovered +7.63% above SMA) | -1.83% on Fri 2022-12-30 | ALERT | ref 266.28 OK

### Removed as noise: 19 total (19 daily below; 0 monthly see ledger above)

2019-09-24 (Tue), gap -0.68%, below 1 bars; 2020-09-11 (Fri), gap -0.34%, below 1 bars; 2020-10-02 (Fri), gap -0.31%, below 1 bars; 2020-10-06 (Tue), gap -0.29%, below 1 bars; 2020-10-26 (Mon), gap -0.22%, below 1 bars; 2021-05-21 (Fri), gap -0.31%, below 1 bars; 2021-06-03 (Thu), gap -0.16%, below 1 bars; 2023-01-19 (Thu), gap -0.99%, below 1 bars; 2023-03-10 (Fri), gap -0.35%, below 1 bars; 2023-09-07 (Thu), gap -0.04%, below 1 bars; 2023-10-13 (Fri), gap -0.47%, below 1 bars; 2024-04-04 (Thu), gap -0.10%, below 1 bars; 2025-01-02 (Thu), gap -0.10%, below 1 bars; 2025-01-16 (Thu), gap -0.27%, below 1 bars; 2025-01-27 (Mon), gap -0.55%, below 1 bars; 2025-02-03 (Mon), gap -0.09%, below 1 bars; 2026-07-13 (Mon), gap -0.62%, below 1 bars; 2026-08-06 (Thu), gap -0.01%, below 1 bars; 2026-09-10 (Thu), gap -0.27%, below 1 bars

## ACWI — iShares MSCI ACWI ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 58 of 77 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 71.53 | 73.35 | -2.49% | 8 | no cross-source bar
Tue | 2018-02-20 | 73.25 | 73.55 | -0.40% | 3 | no cross-source bar
Tue | 2018-02-27 | 73.64 | 73.74 | -0.14% | 8 | no cross-source bar
Tue | 2018-03-13 | 73.86 | 73.98 | -0.17% | 23 | no cross-source bar
Fri | 2018-04-20 | 72.46 | 72.49 | -0.04% | 12 | no cross-source bar
Tue | 2018-06-19 | 72.01 | 72.91 | -1.23% | 14 | no cross-source bar
Wed | 2018-07-11 | 71.87 | 72.64 | -1.06% | 4 | no cross-source bar
Fri | 2018-08-10 | 72.65 | 72.76 | -0.15% | 6 | no cross-source bar
Thu | 2018-09-06 | 72.74 | 72.80 | -0.08% | 5 | no cross-source bar
Thu | 2018-10-04 | 73.38 | 73.46 | -0.11% | 41 | no cross-source bar
Tue | 2018-12-04 | 68.75 | 70.30 | -2.21% | 29 | no cross-source bar
Mon | 2019-05-13 | 71.05 | 72.82 | -2.43% | 19 | no cross-source bar
Fri | 2019-06-14 | 72.78 | 72.86 | -0.11% | 2 | no cross-source bar
Thu | 2019-08-01 | 73.16 | 73.31 | -0.20% | 24 | no cross-source bar
Tue | 2019-10-01 | 72.90 | 72.91 | -0.01% | 3 | no cross-source bar
Tue | 2019-10-08 | 71.79 | 72.66 | -1.19% | 2 | no cross-source bar
Fri | 2020-01-31 | 78.11 | 78.91 | -1.02% | 2 | no cross-source bar
Mon | 2020-02-24 | 77.60 | 79.87 | -2.85% | 44 | no cross-source bar
Mon | 2020-09-21 | 78.80 | 79.73 | -1.16% | 8 | no cross-source bar
Mon | 2020-10-26 | 81.05 | 81.09 | -0.04% | 7 | no cross-source bar
Wed | 2021-03-03 | 93.00 | 93.03 | -0.03% | 4 | no cross-source bar
Wed | 2021-03-24 | 93.35 | 94.10 | -0.80% | 2 | no cross-source bar
Mon | 2021-07-19 | 99.44 | 100.57 | -1.12% | 2 | no cross-source bar
Fri | 2021-09-17 | 102.76 | 102.94 | -0.18% | 4 | no cross-source bar
Mon | 2021-09-27 | 102.84 | 102.98 | -0.14% | 13 | no cross-source bar
Tue | 2021-11-30 | 102.88 | 104.10 | -1.17% | 5 | ref 102.88 OK
Mon | 2021-12-13 | 103.57 | 104.54 | -0.93% | 8 | ref 103.57 OK
Wed | 2022-01-05 | 104.52 | 105.24 | -0.68% | 4 | ref 104.52 OK
Thu | 2022-01-13 | 104.44 | 105.15 | -0.68% | 46 | ref 104.44 OK
Mon | 2022-04-11 | 97.51 | 98.53 | -1.03% | 69 | ref 97.51 OK
Fri | 2022-07-22 | 86.53 | 86.82 | -0.33% | 3 | ref 86.53 OK
Tue | 2022-08-30 | 86.46 | 87.41 | -1.09% | 7 | ref 86.46 OK
Tue | 2022-09-13 | 85.30 | 87.69 | -2.72% | 33 | ref 85.30 OK
Wed | 2022-11-02 | 81.15 | 82.58 | -1.73% | 2 | ref 81.15 OK
Tue | 2022-12-27 | 85.03 | 85.07 | -0.05% | 2 | ref 85.03 OK
Fri | 2022-12-30 | 84.88 | 85.36 | -0.57% | 2 | ref 84.88 OK
Fri | 2023-02-24 | 88.16 | 88.68 | -0.58% | 4 | ref 88.16 OK
Tue | 2023-03-07 | 88.75 | 89.11 | -0.41% | 16 | ref 88.75 OK
Tue | 2023-08-15 | 95.12 | 96.19 | -1.11% | 10 | ref 95.12 OK
Tue | 2023-09-05 | 96.21 | 96.34 | -0.14% | 7 | ref 96.21 OK
Fri | 2023-09-15 | 95.82 | 96.46 | -0.66% | 35 | ref 95.82 OK
Mon | 2024-04-15 | 106.29 | 107.35 | -0.99% | 10 | ref 106.29 OK
Tue | 2024-04-30 | 106.22 | 107.73 | -1.40% | 3 | ref 106.22 OK
Wed | 2024-07-24 | 112.02 | 112.77 | -0.67% | 5 | ref 112.02 OK
Thu | 2024-08-01 | 112.10 | 112.89 | -0.70% | 10 | ref 112.10 OK
Fri | 2024-09-06 | 112.31 | 113.69 | -1.22% | 3 | ref 112.31 OK
Thu | 2024-10-31 | 117.05 | 117.77 | -0.61% | 3 | ref 117.05 OK
Wed | 2024-12-18 | 117.19 | 120.36 | -2.63% | 20 | ref 117.19 OK
Mon | 2025-03-03 | 119.55 | 120.32 | -0.64% | 2 | ref 119.55 OK
Thu | 2025-03-06 | 118.70 | 120.38 | -1.39% | 37 | ref 118.70 OK
Mon | 2025-11-17 | 138.58 | 139.03 | -0.32% | 6 | ref 138.58 OK
Tue | 2025-12-16 | 139.99 | 140.17 | -0.13% | 3 | ref 139.99 OK
Tue | 2026-03-03 | 143.68 | 144.95 | -0.88% | 25 | ref 143.68 OK
Fri | 2026-07-17 | 155.00 | 156.19 | -0.76% | 2 | ref 155.00 OK
Wed | 2026-07-22 | 156.19 | 156.23 | -0.03% | 7 | ref 156.19 OK
Tue | 2026-09-15 | 158.20 | 158.74 | -0.34% | 2 | ref 158.20 OK
Tue | 2026-09-29 | 159.46 | 159.49 | -0.02% | 3 | ref 159.46 OK
Wed | 2026-10-14 | 158.75 | 160.46 | -1.07% | 32 | ref 158.75 OK

### 50-day SMA episode ledger 2024-to-date: 17 alert(s) of 21 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 106.29 | 107.35 | -0.99% | 10 | 14 days | Mon 2024-04-29 | -2.72% on Fri 2024-04-19 | ALERT | ref 106.29 OK
2 | Tue 2024-04-30 | 106.22 | 107.73 | -1.40% | 3 | 3 days | Fri 2024-05-03 | -1.68% on Wed 2024-05-01 | ALERT | ref 106.22 OK
3 | Wed 2024-07-24 | 112.02 | 112.77 | -0.67% | 5 | 7 days | Wed 2024-07-31 | -1.19% on Thu 2024-07-25 | ALERT | ref 112.02 OK
4 | Thu 2024-08-01 | 112.10 | 112.89 | -0.70% | 10 | 14 days | Thu 2024-08-15 | -4.89% on Mon 2024-08-05 | ALERT | ref 112.10 OK
5 | Fri 2024-09-06 | 112.31 | 113.69 | -1.22% | 3 | 5 days | Wed 2024-09-11 | -1.22% on Fri 2024-09-06 | ALERT | ref 112.31 OK
6 | Thu 2024-10-31 | 117.05 | 117.77 | -0.61% | 3 | 5 days | Tue 2024-11-05 | -0.61% on Thu 2024-10-31 | ALERT | ref 117.05 OK
7 | Fri 2024-11-15 | 118.64 | 118.72 | -0.07% | 1 | 3 days | Mon 2024-11-18 | -0.07% on Fri 2024-11-15 | noise (shallow gap -0.07% > -1%; below only 1 day(s) < 2) | ref 118.64 OK
8 | Wed 2024-12-18 | 117.19 | 120.36 | -2.63% | 20 | 34 days | Tue 2025-01-21 | -3.00% on Fri 2025-01-10 | ALERT | ref 117.19 OK
9 | Thu 2025-02-27 | 119.67 | 120.40 | -0.61% | 1 | 1 days | Fri 2025-02-28 | -0.61% on Thu 2025-02-27 | noise (shallow gap -0.61% > -1%; below only 1 day(s) < 2) | ref 119.67 OK
10 | Mon 2025-03-03 | 119.55 | 120.32 | -0.64% | 2 | 2 days | Wed 2025-03-05 | -1.33% on Tue 2025-03-04 | ALERT | ref 119.55 OK
11 | Thu 2025-03-06 | 118.70 | 120.38 | -1.39% | 37 | 54 days | Tue 2025-04-29 | -12.89% on Tue 2025-04-08 | ALERT | ref 118.70 OK
12 | Mon 2025-11-17 | 138.58 | 139.03 | -0.32% | 6 | 8 days | Tue 2025-11-25 | -2.59% on Thu 2025-11-20 | ALERT | ref 138.58 OK
13 | Tue 2025-12-16 | 139.99 | 140.17 | -0.13% | 3 | 3 days | Fri 2025-12-19 | -1.14% on Wed 2025-12-17 | ALERT | ref 139.99 OK
14 | Tue 2026-03-03 | 143.68 | 144.95 | -0.88% | 25 | 36 days | Wed 2026-04-08 | -6.65% on Mon 2026-03-30 | ALERT | ref 143.68 OK
15 | Fri 2026-06-26 | 154.28 | 154.44 | -0.10% | 1 | 3 days | Mon 2026-06-29 | -0.10% on Fri 2026-06-26 | noise (shallow gap -0.10% > -1%; below only 1 day(s) < 2) | ref 154.28 OK
16 | Fri 2026-07-17 | 155.00 | 156.19 | -0.76% | 2 | 4 days | Tue 2026-07-21 | -1.08% on Mon 2026-07-20 | ALERT | ref 155.00 OK
17 | Wed 2026-07-22 | 156.19 | 156.23 | -0.03% | 7 | 9 days | Fri 2026-07-31 | -2.33% on Wed 2026-07-29 | ALERT | ref 156.19 OK
18 | Tue 2026-09-15 | 158.20 | 158.74 | -0.34% | 2 | 2 days | Thu 2026-09-17 | -0.73% on Wed 2026-09-16 | ALERT | ref 158.20 OK
19 | Tue 2026-09-29 | 159.46 | 159.49 | -0.02% | 3 | 3 days | Fri 2026-10-02 | -0.53% on Thu 2026-10-01 | ALERT | ref 159.46 OK
20 | Thu 2026-10-08 | 159.79 | 160.26 | -0.29% | 1 | 1 days | Fri 2026-10-09 | -0.29% on Thu 2026-10-08 | noise (shallow gap -0.29% > -1%; below only 1 day(s) < 2) | ref 159.79 OK
21 | Wed 2026-10-14 | 158.75 | 160.46 | -1.07% | 32 | 44 days so far | ONGOING as of Fri 2026-11-27 | -9.53% on Fri 2026-11-20 | ALERT | ref 158.75 OK

### 50-month SMA episode ledger: 2 alert(s) of 2 raw episode(s)

# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 62.57 | 67.72 | -7.61% | 1 | 30 days | Thu 2020-04-30 (recovered +0.98% above SMA) | -7.61% on Tue 2020-03-31 | ALERT | no cross-source bar
2 | Fri 2022-09-30 | 77.83 | 83.54 | -6.84% | 2 | 61 days | Wed 2022-11-30 (recovered +6.71% above SMA) | -6.84% on Fri 2022-09-30 | ALERT | ref 77.83 OK

### Removed as noise: 19 total (19 daily below; 0 monthly see ledger above)

2018-05-29 (Tue), gap -0.70%, below 1 bars; 2018-07-19 (Thu), gap -0.25%, below 1 bars; 2019-05-09 (Thu), gap -0.50%, below 1 bars; 2019-06-12 (Wed), gap -0.03%, below 1 bars; 2020-10-02 (Fri), gap -0.19%, below 1 bars; 2021-02-26 (Fri), gap -0.29%, below 1 bars; 2021-05-12 (Wed), gap -0.16%, below 1 bars; 2021-06-18 (Fri), gap -0.60%, below 1 bars; 2021-08-19 (Thu), gap -0.37%, below 1 bars; 2021-11-26 (Fri), gap -0.64%, below 1 bars; 2022-03-23 (Wed), gap -0.24%, below 1 bars; 2022-10-31 (Mon), gap -0.11%, below 1 bars; 2022-11-09 (Wed), gap -0.09%, below 1 bars; 2022-12-22 (Thu), gap -0.16%, below 1 bars; 2023-01-05 (Thu), gap -0.66%, below 1 bars; 2024-11-15 (Fri), gap -0.07%, below 1 bars; 2025-02-27 (Thu), gap -0.61%, below 1 bars; 2026-06-26 (Fri), gap -0.10%, below 1 bars; 2026-10-08 (Thu), gap -0.29%, below 1 bars

## VTI — Vanguard Total Stock Market ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 53 of 71 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 135.74 | 139.37 | -2.60% | 8 | no cross-source bar
Tue | 2018-02-20 | 139.27 | 139.79 | -0.37% | 3 | no cross-source bar
Wed | 2018-02-28 | 139.00 | 140.20 | -0.86% | 4 | no cross-source bar
Mon | 2018-03-19 | 139.84 | 140.94 | -0.78% | 20 | no cross-source bar
Fri | 2018-04-20 | 137.50 | 138.06 | -0.40% | 12 | no cross-source bar
Wed | 2018-06-27 | 139.46 | 140.35 | -0.63% | 2 | no cross-source bar
Fri | 2018-10-05 | 147.63 | 148.44 | -0.55% | 40 | no cross-source bar
Tue | 2018-12-04 | 138.33 | 141.73 | -2.40% | 29 | no cross-source bar
Mon | 2019-05-13 | 143.80 | 146.47 | -1.82% | 3 | no cross-source bar
Fri | 2019-05-17 | 146.24 | 146.74 | -0.34% | 14 | no cross-source bar
Mon | 2019-08-05 | 145.14 | 149.43 | -2.87% | 3 | no cross-source bar
Fri | 2019-08-09 | 148.92 | 149.83 | -0.61% | 18 | no cross-source bar
Tue | 2019-10-01 | 149.03 | 150.20 | -0.78% | 8 | no cross-source bar
Mon | 2020-02-24 | 164.30 | 166.31 | -1.21% | 43 | no cross-source bar
Fri | 2020-09-18 | 169.09 | 169.36 | -0.16% | 8 | no cross-source bar
Tue | 2020-10-27 | 172.93 | 173.20 | -0.16% | 6 | no cross-source bar
Thu | 2021-03-04 | 197.19 | 199.85 | -1.33% | 1 | no cross-source bar
Mon | 2021-09-20 | 225.07 | 228.68 | -1.58% | 3 | no cross-source bar
Tue | 2021-09-28 | 224.34 | 229.14 | -2.10% | 12 | no cross-source bar
Tue | 2021-11-30 | 233.45 | 233.80 | -0.15% | 4 | ref 233.45 OK
Fri | 2021-12-17 | 235.44 | 236.52 | -0.46% | 3 | ref 235.44 OK
Wed | 2022-01-05 | 237.25 | 238.87 | -0.68% | 50 | ref 237.25 OK
Mon | 2022-04-11 | 221.18 | 222.86 | -0.76% | 2 | ref 221.18 OK
Thu | 2022-04-14 | 220.67 | 222.45 | -0.80% | 2 | ref 220.67 OK
Thu | 2022-04-21 | 220.22 | 222.14 | -0.87% | 60 | ref 220.22 OK
Tue | 2022-08-30 | 200.03 | 200.54 | -0.25% | 7 | ref 200.03 OK
Tue | 2022-09-13 | 197.77 | 202.22 | -2.20% | 33 | ref 197.77 OK
Wed | 2022-11-02 | 188.34 | 191.54 | -1.67% | 3 | ref 188.34 OK
Wed | 2022-11-09 | 187.53 | 189.96 | -1.28% | 1 | ref 187.53 OK
Fri | 2022-12-16 | 192.69 | 193.41 | -0.37% | 15 | ref 192.69 OK
Thu | 2023-03-09 | 196.57 | 200.38 | -1.90% | 16 | ref 196.57 OK
Tue | 2023-08-15 | 220.37 | 220.90 | -0.24% | 10 | ref 220.37 OK
Wed | 2023-09-06 | 221.94 | 222.25 | -0.14% | 3 | ref 221.94 OK
Tue | 2023-09-12 | 221.73 | 222.55 | -0.37% | 2 | ref 221.73 OK
Fri | 2023-09-15 | 221.03 | 222.69 | -0.75% | 35 | ref 221.03 OK
Fri | 2024-04-12 | 253.00 | 253.14 | -0.06% | 16 | ref 253.00 OK
Fri | 2024-08-02 | 262.90 | 267.99 | -1.90% | 9 | ref 262.90 OK
Fri | 2024-09-06 | 266.44 | 270.72 | -1.58% | 3 | ref 266.44 OK
Wed | 2024-12-18 | 290.39 | 292.80 | -0.82% | 2 | ref 290.39 OK
Mon | 2024-12-30 | 290.82 | 293.84 | -1.03% | 4 | ref 290.82 OK
Tue | 2025-01-07 | 291.41 | 294.30 | -0.98% | 7 | ref 291.41 OK
Fri | 2025-02-21 | 295.92 | 296.85 | -0.31% | 48 | ref 295.92 OK
Mon | 2025-11-17 | 326.43 | 329.54 | -0.94% | 6 | ref 326.43 OK
Thu | 2026-02-05 | 333.90 | 338.15 | -1.26% | 1 | ref 333.90 OK
Thu | 2026-02-12 | 336.01 | 338.89 | -0.85% | 5 | ref 336.01 OK
Fri | 2026-02-27 | 338.77 | 339.26 | -0.15% | 27 | ref 338.77 OK
Fri | 2026-07-17 | 367.01 | 367.23 | -0.06% | 2 | ref 367.01 OK
Thu | 2026-07-23 | 364.69 | 367.64 | -0.80% | 6 | ref 364.69 OK
Tue | 2026-09-15 | 372.84 | 374.62 | -0.48% | 2 | ref 372.84 OK
Mon | 2026-09-28 | 375.84 | 375.89 | -0.01% | 4 | ref 375.84 OK
Wed | 2026-10-14 | 376.88 | 378.55 | -0.44% | 5 | ref 376.88 OK
Thu | 2026-10-22 | 374.90 | 378.05 | -0.83% | 3 | ref 374.90 OK
Fri | 2026-10-30 | 371.57 | 377.44 | -1.55% | 20 | ref 371.57 OK

### 50-day SMA episode ledger 2024-to-date: 18 alert(s) of 23 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2024-04-12 | 253.00 | 253.14 | -0.06% | 16 | 24 days | Mon 2024-05-06 | -3.24% on Fri 2024-04-19 | ALERT | ref 253.00 OK
2 | Thu 2024-07-25 | 266.50 | 267.20 | -0.26% | 1 | 1 days | Fri 2024-07-26 | -0.26% on Thu 2024-07-25 | noise (shallow gap -0.26% > -1%; below only 1 day(s) < 2) | ref 266.50 OK
3 | Fri 2024-08-02 | 262.90 | 267.99 | -1.90% | 9 | 13 days | Thu 2024-08-15 | -4.73% on Mon 2024-08-05 | ALERT | ref 262.90 OK
4 | Fri 2024-09-06 | 266.44 | 270.72 | -1.58% | 3 | 5 days | Wed 2024-09-11 | -1.58% on Fri 2024-09-06 | ALERT | ref 266.44 OK
5 | Wed 2024-12-18 | 290.39 | 292.80 | -0.82% | 2 | 2 days | Fri 2024-12-20 | -1.00% on Thu 2024-12-19 | ALERT | ref 290.39 OK
6 | Mon 2024-12-30 | 290.82 | 293.84 | -1.03% | 4 | 7 days | Mon 2025-01-06 | -1.57% on Thu 2025-01-02 | ALERT | ref 290.82 OK
7 | Tue 2025-01-07 | 291.41 | 294.30 | -0.98% | 7 | 10 days | Fri 2025-01-17 | -2.42% on Fri 2025-01-10 | ALERT | ref 291.41 OK
8 | Fri 2025-02-21 | 295.92 | 296.85 | -0.31% | 48 | 69 days | Thu 2025-05-01 | -14.66% on Tue 2025-04-08 | ALERT | ref 295.92 OK
9 | Mon 2025-11-17 | 326.43 | 329.54 | -0.94% | 6 | 8 days | Tue 2025-11-25 | -2.88% on Thu 2025-11-20 | ALERT | ref 326.43 OK
10 | Wed 2025-12-17 | 330.71 | 332.08 | -0.41% | 1 | 1 days | Thu 2025-12-18 | -0.41% on Wed 2025-12-17 | noise (shallow gap -0.41% > -1%; below only 1 day(s) < 2) | ref 330.71 OK
11 | Tue 2026-01-20 | 335.11 | 335.34 | -0.07% | 1 | 1 days | Wed 2026-01-21 | -0.07% on Tue 2026-01-20 | noise (shallow gap -0.07% > -1%; below only 1 day(s) < 2) | ref 335.11 OK
12 | Thu 2026-02-05 | 333.90 | 338.15 | -1.26% | 1 | 1 days | Fri 2026-02-06 | -1.26% on Thu 2026-02-05 | ALERT | ref 333.90 OK
13 | Thu 2026-02-12 | 336.01 | 338.89 | -0.85% | 5 | 8 days | Fri 2026-02-20 | -0.85% on Thu 2026-02-12 | ALERT | ref 336.01 OK
14 | Mon 2026-02-23 | 336.46 | 339.05 | -0.77% | 1 | 1 days | Tue 2026-02-24 | -0.77% on Mon 2026-02-23 | noise (shallow gap -0.77% > -1%; below only 1 day(s) < 2) | ref 336.46 OK
15 | Fri 2026-02-27 | 338.77 | 339.26 | -0.15% | 27 | 40 days | Wed 2026-04-08 | -6.89% on Mon 2026-03-30 | ALERT | ref 338.77 OK
16 | Fri 2026-07-17 | 367.01 | 367.23 | -0.06% | 2 | 4 days | Tue 2026-07-21 | -0.29% on Mon 2026-07-20 | ALERT | ref 367.01 OK
17 | Thu 2026-07-23 | 364.69 | 367.64 | -0.80% | 6 | 8 days | Fri 2026-07-31 | -1.96% on Wed 2026-07-29 | ALERT | ref 364.69 OK
18 | Thu 2026-09-10 | 373.24 | 374.34 | -0.29% | 1 | 1 days | Fri 2026-09-11 | -0.29% on Thu 2026-09-10 | noise (shallow gap -0.29% > -1%; below only 1 day(s) < 2) | ref 373.24 OK
19 | Tue 2026-09-15 | 372.84 | 374.62 | -0.48% | 2 | 2 days | Thu 2026-09-17 | -0.91% on Wed 2026-09-16 | ALERT | ref 372.84 OK
20 | Mon 2026-09-28 | 375.84 | 375.89 | -0.01% | 4 | 4 days | Fri 2026-10-02 | -0.51% on Wed 2026-09-30 | ALERT | ref 375.84 OK
21 | Wed 2026-10-14 | 376.88 | 378.55 | -0.44% | 5 | 7 days | Wed 2026-10-21 | -1.15% on Fri 2026-10-16 | ALERT | ref 376.88 OK
22 | Thu 2026-10-22 | 374.90 | 378.05 | -0.83% | 3 | 5 days | Tue 2026-10-27 | -1.27% on Fri 2026-10-23 | ALERT | ref 374.90 OK
23 | Fri 2026-10-30 | 371.57 | 377.44 | -1.55% | 20 | 28 days so far | ONGOING as of Fri 2026-11-27 | -9.00% on Fri 2026-11-20 | ALERT | ref 371.57 OK

### 50-month SMA episode ledger: 1 alert(s) of 2 raw episode(s)

# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 128.91 | 132.91 | -3.01% | 1 | 30 days | Thu 2020-04-30 (recovered +8.95% above SMA) | -3.01% on Tue 2020-03-31 | ALERT | no cross-source bar
2 | Fri 2022-09-30 | 179.47 | 179.60 | -0.07% | 1 | 31 days | Mon 2022-10-31 (recovered +7.51% above SMA) | -0.07% on Fri 2022-09-30 | noise (shallow gap -0.07% > -1%; below only 1 month(s) < 2) | ref 179.47 OK

### Removed as noise: 19 total (18 daily below; 1 monthly see ledger above)

2018-07-03 (Tue), gap -0.08%, below 1 bars; 2020-10-02 (Fri), gap -0.03%, below 1 bars; 2021-03-08 (Mon), gap -0.19%, below 1 bars; 2021-03-24 (Wed), gap -0.23%, below 1 bars; 2021-05-12 (Wed), gap -0.53%, below 1 bars; 2021-06-18 (Fri), gap -0.03%, below 1 bars; 2021-07-19 (Mon), gap -0.18%, below 1 bars; 2021-12-14 (Tue), gap -0.10%, below 1 bars; 2022-07-26 (Tue), gap -0.06%, below 1 bars; 2023-01-19 (Thu), gap -0.62%, below 1 bars; 2023-04-26 (Wed), gap -0.20%, below 1 bars; 2023-05-04 (Thu), gap -0.05%, below 1 bars; 2023-11-09 (Thu), gap -0.21%, below 1 bars; 2024-07-25 (Thu), gap -0.26%, below 1 bars; 2025-12-17 (Wed), gap -0.41%, below 1 bars; 2026-01-20 (Tue), gap -0.07%, below 1 bars; 2026-02-23 (Mon), gap -0.77%, below 1 bars; 2026-09-10 (Thu), gap -0.29%, below 1 bars

## XLK — Technology Select Sector SPDR Fund

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 55 of 80 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 31.85 | 32.75 | -2.74% | 1 | no cross-source bar
Wed | 2018-02-07 | 32.35 | 32.76 | -1.28% | 5 | no cross-source bar
Thu | 2018-03-22 | 33.02 | 33.77 | -2.22% | 16 | no cross-source bar
Fri | 2018-04-20 | 33.10 | 33.45 | -1.05% | 10 | no cross-source bar
Mon | 2018-07-30 | 35.37 | 35.60 | -0.65% | 2 | no cross-source bar
Fri | 2018-10-05 | 36.81 | 36.99 | -0.48% | 71 | no cross-source bar
Tue | 2019-01-22 | 32.12 | 32.35 | -0.68% | 2 | no cross-source bar
Mon | 2019-05-13 | 36.65 | 37.59 | -2.48% | 3 | no cross-source bar
Fri | 2019-05-17 | 37.69 | 37.78 | -0.23% | 14 | no cross-source bar
Mon | 2019-08-05 | 37.88 | 39.10 | -3.13% | 3 | no cross-source bar
Fri | 2019-08-09 | 39.24 | 39.30 | -0.15% | 2 | no cross-source bar
Wed | 2019-08-14 | 38.48 | 39.49 | -2.55% | 3 | no cross-source bar
Fri | 2019-08-23 | 38.58 | 39.67 | -2.74% | 4 | no cross-source bar
Tue | 2019-09-03 | 39.28 | 39.74 | -1.16% | 1 | no cross-source bar
Tue | 2019-10-01 | 39.89 | 39.95 | -0.15% | 3 | no cross-source bar
Tue | 2019-10-08 | 39.37 | 39.79 | -1.07% | 1 | no cross-source bar
Mon | 2020-02-24 | 47.67 | 47.76 | -0.21% | 35 | no cross-source bar
Tue | 2020-04-21 | 42.08 | 43.38 | -3.01% | 1 | no cross-source bar
Fri | 2020-09-18 | 55.88 | 56.82 | -1.65% | 2 | no cross-source bar
Wed | 2020-09-23 | 55.33 | 56.98 | -2.90% | 3 | no cross-source bar
Mon | 2020-10-26 | 57.94 | 58.82 | -1.50% | 7 | no cross-source bar
Thu | 2021-02-25 | 65.00 | 65.81 | -1.24% | 2 | no cross-source bar
Wed | 2021-03-03 | 64.71 | 66.01 | -1.97% | 6 | no cross-source bar
Thu | 2021-03-18 | 65.00 | 66.17 | -1.77% | 6 | no cross-source bar
Mon | 2021-03-29 | 65.99 | 66.28 | -0.44% | 2 | no cross-source bar
Mon | 2021-05-10 | 67.76 | 67.98 | -0.32% | 8 | no cross-source bar
Mon | 2021-09-20 | 76.19 | 77.49 | -1.68% | 3 | no cross-source bar
Mon | 2021-09-27 | 77.60 | 77.66 | -0.08% | 14 | no cross-source bar
Wed | 2022-01-05 | 84.16 | 84.39 | -0.27% | 52 | ref 84.16 OK
Wed | 2022-04-06 | 77.17 | 77.43 | -0.34% | 70 | ref 77.17 OK
Mon | 2022-08-29 | 69.01 | 69.10 | -0.13% | 9 | ref 69.02 OK
Tue | 2022-09-13 | 66.00 | 69.73 | -5.35% | 33 | ref 66.00 OK
Mon | 2022-10-31 | 63.94 | 64.20 | -0.42% | 8 | ref 63.94 OK
Fri | 2022-12-16 | 63.74 | 63.78 | -0.06% | 16 | ref 63.74 OK
Fri | 2023-08-04 | 85.58 | 85.73 | -0.18% | 17 | ref 85.58 OK
Thu | 2023-09-07 | 86.21 | 86.42 | -0.23% | 2 | ref 86.22 OK
Tue | 2023-09-12 | 85.27 | 86.43 | -1.34% | 20 | ref 85.27 OK
Wed | 2023-10-18 | 83.86 | 84.36 | -0.60% | 11 | ref 83.86 OK
Fri | 2024-04-12 | 102.71 | 103.14 | -0.42% | 16 | ref 102.71 OK
Wed | 2024-07-24 | 107.94 | 111.06 | -2.81% | 17 | ref 107.94 OK
Wed | 2024-08-28 | 109.71 | 110.71 | -0.90% | 10 | ref 109.71 OK
Wed | 2024-12-18 | 116.12 | 116.57 | -0.39% | 2 | ref 116.12 OK
Tue | 2024-12-31 | 116.26 | 117.05 | -0.67% | 2 | ref 116.26 OK
Tue | 2025-01-07 | 116.98 | 117.24 | -0.22% | 8 | ref 116.98 OK
Mon | 2025-01-27 | 113.79 | 117.61 | -3.25% | 10 | ref 113.78 OK
Fri | 2025-02-21 | 117.43 | 117.76 | -0.27% | 48 | ref 117.44 OK
Mon | 2025-11-17 | 141.82 | 142.79 | -0.68% | 10 | ref 141.82 OK
Fri | 2025-12-12 | 143.69 | 144.55 | -0.60% | 5 | ref 143.69 OK
Wed | 2025-12-31 | 143.97 | 144.88 | -0.63% | 3 | ref 143.97 OK
Tue | 2026-01-20 | 141.84 | 144.22 | -1.65% | 2 | ref 141.84 OK
Tue | 2026-02-03 | 142.08 | 144.54 | -1.70% | 44 | ref 142.08 OK
Wed | 2026-07-15 | 181.58 | 182.35 | -0.42% | 14 | ref 181.58 OK
Mon | 2026-08-24 | 180.05 | 182.97 | -1.60% | 2 | ref 180.05 OK
Thu | 2026-10-15 | 189.19 | 189.97 | -0.41% | 9 | ref 189.19 OK
Thu | 2026-10-29 | 188.74 | 189.76 | -0.54% | 21 | ref 188.74 OK

### 50-day SMA episode ledger 2024-to-date: 17 alert(s) of 29 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2024-04-04 | 102.06 | 102.88 | -0.80% | 1 | 1 days | Fri 2024-04-05 | -0.80% on Thu 2024-04-04 | noise (shallow gap -0.80% > -1%; below only 1 day(s) < 2) | ref 102.06 OK
2 | Wed 2024-04-10 | 102.36 | 103.00 | -0.62% | 1 | 1 days | Thu 2024-04-11 | -0.62% on Wed 2024-04-10 | noise (shallow gap -0.62% > -1%; below only 1 day(s) < 2) | ref 102.36 OK
3 | Fri 2024-04-12 | 102.71 | 103.14 | -0.42% | 16 | 24 days | Mon 2024-05-06 | -6.49% on Fri 2024-04-19 | ALERT | ref 102.71 OK
4 | Tue 2024-05-07 | 102.13 | 102.31 | -0.17% | 1 | 1 days | Wed 2024-05-08 | -0.17% on Tue 2024-05-07 | noise (shallow gap -0.17% > -1%; below only 1 day(s) < 2) | ref 102.13 OK
5 | Fri 2024-07-19 | 110.43 | 110.54 | -0.09% | 1 | 3 days | Mon 2024-07-22 | -0.09% on Fri 2024-07-19 | noise (shallow gap -0.09% > -1%; below only 1 day(s) < 2) | ref 110.44 OK
6 | Wed 2024-07-24 | 107.94 | 111.06 | -2.81% | 17 | 23 days | Fri 2024-08-16 | -10.84% on Wed 2024-08-07 | ALERT | ref 107.94 OK
7 | Thu 2024-08-22 | 110.19 | 110.94 | -0.68% | 1 | 1 days | Fri 2024-08-23 | -0.68% on Thu 2024-08-22 | noise (shallow gap -0.68% > -1%; below only 1 day(s) < 2) | ref 110.19 OK
8 | Mon 2024-08-26 | 110.57 | 110.88 | -0.27% | 1 | 1 days | Tue 2024-08-27 | -0.27% on Mon 2024-08-26 | noise (shallow gap -0.27% > -1%; below only 1 day(s) < 2) | ref 110.58 OK
9 | Wed 2024-08-28 | 109.71 | 110.71 | -0.90% | 10 | 15 days | Thu 2024-09-12 | -7.12% on Fri 2024-09-06 | ALERT | ref 109.71 OK
10 | Wed 2024-09-18 | 108.58 | 108.65 | -0.06% | 1 | 1 days | Thu 2024-09-19 | -0.06% on Wed 2024-09-18 | noise (shallow gap -0.06% > -1%; below only 1 day(s) < 2) | ref 108.58 OK
11 | Thu 2024-10-31 | 111.12 | 111.57 | -0.40% | 1 | 1 days | Fri 2024-11-01 | -0.40% on Thu 2024-10-31 | noise (shallow gap -0.40% > -1%; below only 1 day(s) < 2) | ref 111.12 OK
12 | Wed 2024-12-18 | 116.12 | 116.57 | -0.39% | 2 | 2 days | Fri 2024-12-20 | -0.39% on Wed 2024-12-18 | ALERT | ref 116.12 OK
13 | Tue 2024-12-31 | 116.26 | 117.05 | -0.67% | 2 | 3 days | Fri 2025-01-03 | -0.91% on Thu 2025-01-02 | ALERT | ref 116.26 OK
14 | Tue 2025-01-07 | 116.98 | 117.24 | -0.22% | 8 | 14 days | Tue 2025-01-21 | -3.09% on Mon 2025-01-13 | ALERT | ref 116.98 OK
15 | Mon 2025-01-27 | 113.79 | 117.61 | -3.25% | 10 | 14 days | Mon 2025-02-10 | -3.25% on Mon 2025-01-27 | ALERT | ref 113.78 OK
16 | Fri 2025-02-21 | 117.43 | 117.76 | -0.27% | 48 | 69 days | Thu 2025-05-01 | -18.47% on Tue 2025-04-08 | ALERT | ref 117.44 OK
17 | Mon 2025-11-17 | 141.82 | 142.79 | -0.68% | 10 | 15 days | Tue 2025-12-02 | -4.87% on Thu 2025-11-20 | ALERT | ref 141.82 OK
18 | Fri 2025-12-12 | 143.69 | 144.55 | -0.60% | 5 | 7 days | Fri 2025-12-19 | -3.51% on Wed 2025-12-17 | ALERT | ref 143.69 OK
19 | Wed 2025-12-31 | 143.97 | 144.88 | -0.63% | 3 | 6 days | Tue 2026-01-06 | -0.63% on Wed 2025-12-31 | ALERT | ref 143.97 OK
20 | Thu 2026-01-08 | 144.24 | 144.86 | -0.43% | 1 | 1 days | Fri 2026-01-09 | -0.43% on Thu 2026-01-08 | noise (shallow gap -0.43% > -1%; below only 1 day(s) < 2) | ref 144.24 OK
21 | Tue 2026-01-20 | 141.84 | 144.22 | -1.65% | 2 | 2 days | Thu 2026-01-22 | -1.65% on Tue 2026-01-20 | ALERT | ref 141.84 OK
22 | Fri 2026-01-30 | 143.88 | 144.39 | -0.35% | 1 | 3 days | Mon 2026-02-02 | -0.35% on Fri 2026-01-30 | noise (shallow gap -0.35% > -1%; below only 1 day(s) < 2) | ref 143.88 OK
23 | Tue 2026-02-03 | 142.08 | 144.54 | -1.70% | 44 | 64 days | Wed 2026-04-08 | -9.02% on Mon 2026-03-30 | ALERT | ref 142.08 OK
24 | Tue 2026-07-07 | 179.18 | 179.55 | -0.21% | 1 | 1 days | Wed 2026-07-08 | -0.21% on Tue 2026-07-07 | noise (shallow gap -0.21% > -1%; below only 1 day(s) < 2) | ref 179.18 OK
25 | Mon 2026-07-13 | 181.28 | 181.47 | -0.11% | 1 | 1 days | Tue 2026-07-14 | -0.11% on Mon 2026-07-13 | noise (shallow gap -0.11% > -1%; below only 1 day(s) < 2) | ref 181.28 OK
26 | Wed 2026-07-15 | 181.58 | 182.35 | -0.42% | 14 | 20 days | Tue 2026-08-04 | -8.93% on Wed 2026-07-29 | ALERT | ref 181.58 OK
27 | Mon 2026-08-24 | 180.05 | 182.97 | -1.60% | 2 | 2 days | Wed 2026-08-26 | -1.60% on Mon 2026-08-24 | ALERT | ref 180.05 OK
28 | Thu 2026-10-15 | 189.19 | 189.97 | -0.41% | 9 | 13 days | Wed 2026-10-28 | -3.93% on Thu 2026-10-22 | ALERT | ref 189.19 OK
29 | Thu 2026-10-29 | 188.74 | 189.76 | -0.54% | 21 | 29 days so far | ONGOING as of Fri 2026-11-27 | -19.20% on Fri 2026-11-20 | ALERT | ref 188.74 OK

### 50-month SMA episode ledger: 0 alert(s) of 0 raw episode(s)

No monthly episode in the window.

### Removed as noise: 25 total (25 daily below; 0 monthly see ledger above)

2018-06-27 (Wed), gap -0.90%, below 1 bars; 2018-07-03 (Tue), gap -0.36%, below 1 bars; 2019-08-20 (Tue), gap -0.17%, below 1 bars; 2019-09-24 (Tue), gap -0.28%, below 1 bars; 2019-09-27 (Fri), gap -0.31%, below 1 bars; 2020-04-15 (Wed), gap -0.83%, below 1 bars; 2020-10-02 (Fri), gap -0.06%, below 1 bars; 2021-03-12 (Fri), gap -0.49%, below 1 bars; 2021-05-21 (Fri), gap -0.44%, below 1 bars; 2021-06-03 (Thu), gap -0.32%, below 1 bars; 2022-03-23 (Wed), gap -0.54%, below 1 bars; 2023-01-19 (Thu), gap -0.94%, below 1 bars; 2023-10-13 (Fri), gap -0.12%, below 1 bars; 2024-04-04 (Thu), gap -0.80%, below 1 bars; 2024-04-10 (Wed), gap -0.62%, below 1 bars; 2024-05-07 (Tue), gap -0.17%, below 1 bars; 2024-07-19 (Fri), gap -0.09%, below 1 bars; 2024-08-22 (Thu), gap -0.68%, below 1 bars; 2024-08-26 (Mon), gap -0.27%, below 1 bars; 2024-09-18 (Wed), gap -0.06%, below 1 bars; 2024-10-31 (Thu), gap -0.40%, below 1 bars; 2026-01-08 (Thu), gap -0.43%, below 1 bars; 2026-01-30 (Fri), gap -0.35%, below 1 bars; 2026-07-07 (Tue), gap -0.21%, below 1 bars; 2026-07-13 (Mon), gap -0.11%, below 1 bars

## SPYM — SPDR Portfolio S&P 500 ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 57 of 74 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 31.07 | 31.80 | -2.29% | 8 | no cross-source bar
Tue | 2018-02-20 | 31.77 | 31.90 | -0.40% | 3 | no cross-source bar
Wed | 2018-02-28 | 31.78 | 31.99 | -0.67% | 6 | no cross-source bar
Fri | 2018-03-16 | 32.15 | 32.16 | -0.03% | 21 | no cross-source bar
Fri | 2018-04-20 | 31.30 | 31.47 | -0.53% | 12 | no cross-source bar
Wed | 2018-06-27 | 31.66 | 31.91 | -0.79% | 3 | no cross-source bar
Fri | 2018-10-05 | 33.70 | 33.75 | -0.13% | 40 | no cross-source bar
Tue | 2018-12-04 | 31.62 | 32.34 | -2.24% | 29 | no cross-source bar
Mon | 2019-05-13 | 33.06 | 33.60 | -1.61% | 3 | no cross-source bar
Fri | 2019-05-17 | 33.66 | 33.68 | -0.05% | 14 | no cross-source bar
Mon | 2019-08-05 | 33.44 | 34.45 | -2.93% | 3 | no cross-source bar
Fri | 2019-08-09 | 34.36 | 34.55 | -0.54% | 18 | no cross-source bar
Tue | 2019-10-01 | 34.40 | 34.65 | -0.71% | 8 | no cross-source bar
Mon | 2020-02-24 | 37.91 | 38.44 | -1.37% | 38 | no cross-source bar
Mon | 2020-04-20 | 33.08 | 33.49 | -1.23% | 4 | no cross-source bar
Fri | 2020-09-18 | 39.01 | 39.22 | -0.55% | 9 | no cross-source bar
Mon | 2020-10-26 | 39.89 | 39.98 | -0.22% | 7 | no cross-source bar
Thu | 2021-03-04 | 44.29 | 44.78 | -1.10% | 1 | no cross-source bar
Mon | 2021-09-20 | 51.04 | 52.05 | -1.95% | 3 | no cross-source bar
Mon | 2021-09-27 | 52.07 | 52.12 | -0.09% | 14 | no cross-source bar
Mon | 2021-12-20 | 53.52 | 54.09 | -1.05% | 1 | ref 53.52 OK
Fri | 2022-01-07 | 54.82 | 54.85 | -0.06% | 2 | ref 54.82 OK
Thu | 2022-01-13 | 54.64 | 54.93 | -0.52% | 44 | ref 54.64 OK
Mon | 2022-04-11 | 51.75 | 51.94 | -0.36% | 2 | ref 51.75 OK
Thu | 2022-04-14 | 51.51 | 51.84 | -0.64% | 2 | ref 51.51 OK
Thu | 2022-04-21 | 51.53 | 51.78 | -0.48% | 60 | ref 51.53 OK
Tue | 2022-08-30 | 46.82 | 47.02 | -0.44% | 7 | ref 46.82 OK
Tue | 2022-09-13 | 46.24 | 47.40 | -2.44% | 33 | ref 46.24 OK
Wed | 2022-11-02 | 44.08 | 44.84 | -1.69% | 3 | ref 44.08 OK
Wed | 2022-11-09 | 43.97 | 44.47 | -1.12% | 1 | ref 43.97 OK
Fri | 2022-12-16 | 45.29 | 45.36 | -0.15% | 15 | ref 45.29 OK
Tue | 2023-02-28 | 46.60 | 46.65 | -0.12% | 2 | ref 46.60 OK
Thu | 2023-03-09 | 46.03 | 46.90 | -1.86% | 14 | ref 46.03 OK
Tue | 2023-08-15 | 52.10 | 52.16 | -0.11% | 10 | ref 52.10 OK
Wed | 2023-09-06 | 52.49 | 52.50 | -0.02% | 3 | ref 52.49 OK
Tue | 2023-09-12 | 52.44 | 52.58 | -0.26% | 2 | ref 52.44 OK
Fri | 2023-09-15 | 52.30 | 52.61 | -0.59% | 35 | ref 52.30 OK
Mon | 2024-04-15 | 59.32 | 60.00 | -1.13% | 15 | ref 59.32 OK
Wed | 2024-07-24 | 63.64 | 63.70 | -0.09% | 2 | ref 63.64 OK
Thu | 2024-08-01 | 63.86 | 63.93 | -0.12% | 10 | ref 63.86 OK
Fri | 2024-09-06 | 63.55 | 64.57 | -1.58% | 3 | ref 63.55 OK
Wed | 2024-12-18 | 68.97 | 69.50 | -0.77% | 2 | ref 68.97 OK
Mon | 2024-12-30 | 69.20 | 69.75 | -0.79% | 4 | ref 69.20 OK
Tue | 2025-01-07 | 69.27 | 69.84 | -0.81% | 7 | ref 69.27 OK
Mon | 2025-02-24 | 70.26 | 70.49 | -0.32% | 47 | ref 70.26 OK
Mon | 2025-11-17 | 78.32 | 78.70 | -0.49% | 6 | ref 78.32 OK
Thu | 2026-02-05 | 79.71 | 80.74 | -1.28% | 1 | ref 79.71 OK
Thu | 2026-02-12 | 80.16 | 80.89 | -0.90% | 5 | ref 80.16 OK
Mon | 2026-02-23 | 80.29 | 80.90 | -0.76% | 2 | ref 80.29 OK
Fri | 2026-02-27 | 80.76 | 80.94 | -0.23% | 27 | ref 80.76 OK
Thu | 2026-06-25 | 86.31 | 86.35 | -0.04% | 2 | ref 86.31 OK
Fri | 2026-07-17 | 87.48 | 87.59 | -0.13% | 2 | ref 87.48 OK
Thu | 2026-07-23 | 86.91 | 87.67 | -0.87% | 6 | ref 86.91 OK
Mon | 2026-09-14 | 89.32 | 89.32 | -0.00% | 3 | ref 89.32 OK
Fri | 2026-10-16 | 89.83 | 90.43 | -0.67% | 2 | ref 89.83 OK
Thu | 2026-10-22 | 89.93 | 90.39 | -0.51% | 3 | ref 89.93 OK
Fri | 2026-10-30 | 88.95 | 90.31 | -1.51% | 20 | ref 88.95 OK

### 50-day SMA episode ledger 2024-to-date: 20 alert(s) of 25 raw episode(s)

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 59.32 | 60.00 | -1.13% | 15 | 21 days | Mon 2024-05-06 | -3.00% on Fri 2024-04-19 | ALERT | ref 59.32 OK
2 | Wed 2024-07-24 | 63.64 | 63.70 | -0.09% | 2 | 2 days | Fri 2024-07-26 | -0.66% on Thu 2024-07-25 | ALERT | ref 63.64 OK
3 | Tue 2024-07-30 | 63.74 | 63.86 | -0.18% | 1 | 1 days | Wed 2024-07-31 | -0.18% on Tue 2024-07-30 | noise (shallow gap -0.18% > -1%; below only 1 day(s) < 2) | ref 63.74 OK
4 | Thu 2024-08-01 | 63.86 | 63.93 | -0.12% | 10 | 14 days | Thu 2024-08-15 | -4.80% on Mon 2024-08-05 | ALERT | ref 63.86 OK
5 | Fri 2024-09-06 | 63.55 | 64.57 | -1.58% | 3 | 5 days | Wed 2024-09-11 | -1.58% on Fri 2024-09-06 | ALERT | ref 63.55 OK
6 | Wed 2024-12-18 | 68.97 | 69.50 | -0.77% | 2 | 2 days | Fri 2024-12-20 | -0.83% on Thu 2024-12-19 | ALERT | ref 68.97 OK
7 | Mon 2024-12-30 | 69.20 | 69.75 | -0.79% | 4 | 7 days | Mon 2025-01-06 | -1.41% on Thu 2025-01-02 | ALERT | ref 69.20 OK
8 | Tue 2025-01-07 | 69.27 | 69.84 | -0.81% | 7 | 10 days | Fri 2025-01-17 | -2.24% on Fri 2025-01-10 | ALERT | ref 69.27 OK
9 | Mon 2025-02-03 | 70.31 | 70.31 | -0.00% | 1 | 1 days | Tue 2025-02-04 | -0.00% on Mon 2025-02-03 | noise (shallow gap -0.00% > -1%; below only 1 day(s) < 2) | ref 70.31 OK
10 | Mon 2025-02-24 | 70.26 | 70.49 | -0.32% | 47 | 66 days | Thu 2025-05-01 | -14.22% on Tue 2025-04-08 | ALERT | ref 70.26 OK
11 | Mon 2025-11-17 | 78.32 | 78.70 | -0.49% | 6 | 8 days | Tue 2025-11-25 | -2.50% on Thu 2025-11-20 | ALERT | ref 78.32 OK
12 | Wed 2025-12-17 | 78.96 | 79.39 | -0.54% | 1 | 1 days | Thu 2025-12-18 | -0.54% on Wed 2025-12-17 | noise (shallow gap -0.54% > -1%; below only 1 day(s) < 2) | ref 78.96 OK
13 | Tue 2026-01-20 | 79.72 | 80.15 | -0.54% | 1 | 1 days | Wed 2026-01-21 | -0.54% on Tue 2026-01-20 | noise (shallow gap -0.54% > -1%; below only 1 day(s) < 2) | ref 79.72 OK
14 | Thu 2026-02-05 | 79.71 | 80.74 | -1.28% | 1 | 1 days | Fri 2026-02-06 | -1.28% on Thu 2026-02-05 | ALERT | ref 79.71 OK
15 | Thu 2026-02-12 | 80.16 | 80.89 | -0.90% | 5 | 8 days | Fri 2026-02-20 | -0.90% on Thu 2026-02-12 | ALERT | ref 80.16 OK
16 | Mon 2026-02-23 | 80.29 | 80.90 | -0.76% | 2 | 2 days | Wed 2026-02-25 | -0.76% on Mon 2026-02-23 | ALERT | ref 80.29 OK
17 | Fri 2026-02-27 | 80.76 | 80.94 | -0.23% | 27 | 40 days | Wed 2026-04-08 | -6.79% on Mon 2026-03-30 | ALERT | ref 80.76 OK
18 | Thu 2026-06-25 | 86.31 | 86.35 | -0.04% | 2 | 4 days | Mon 2026-06-29 | -0.76% on Fri 2026-06-26 | ALERT | ref 86.31 OK
19 | Fri 2026-07-17 | 87.48 | 87.59 | -0.13% | 2 | 4 days | Tue 2026-07-21 | -0.29% on Mon 2026-07-20 | ALERT | ref 87.48 OK
20 | Thu 2026-07-23 | 86.91 | 87.67 | -0.87% | 6 | 8 days | Fri 2026-07-31 | -1.94% on Wed 2026-07-29 | ALERT | ref 86.91 OK
21 | Thu 2026-09-10 | 89.21 | 89.25 | -0.05% | 1 | 1 days | Fri 2026-09-11 | -0.05% on Thu 2026-09-10 | noise (shallow gap -0.05% > -1%; below only 1 day(s) < 2) | ref 89.21 OK
22 | Mon 2026-09-14 | 89.32 | 89.32 | -0.00% | 3 | 3 days | Thu 2026-09-17 | -0.91% on Wed 2026-09-16 | ALERT | ref 89.32 OK
23 | Fri 2026-10-16 | 89.83 | 90.43 | -0.67% | 2 | 4 days | Tue 2026-10-20 | -0.67% on Fri 2026-10-16 | ALERT | ref 89.83 OK
24 | Thu 2026-10-22 | 89.93 | 90.39 | -0.51% | 3 | 5 days | Tue 2026-10-27 | -1.00% on Fri 2026-10-23 | ALERT | ref 89.93 OK
25 | Fri 2026-10-30 | 88.95 | 90.31 | -1.51% | 20 | 28 days so far | ONGOING as of Fri 2026-11-27 | -9.15% on Fri 2026-11-20 | ALERT | ref 88.95 OK

### 50-month SMA episode ledger: 0 alert(s) of 1 raw episode(s)

# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 30.25 | 30.45 | -0.65% | 1 | 30 days | Thu 2020-04-30 (recovered +11.20% above SMA) | -0.65% on Tue 2020-03-31 | noise (shallow gap -0.65% > -1%; below only 1 month(s) < 2) | no cross-source bar

### Removed as noise: 18 total (17 daily below; 1 monthly see ledger above)

2018-06-25 (Mon), gap -0.13%, below 1 bars; 2018-07-03 (Tue), gap -0.36%, below 1 bars; 2019-09-27 (Fri), gap -0.01%, below 1 bars; 2020-10-02 (Fri), gap -0.55%, below 1 bars; 2020-10-06 (Tue), gap -0.40%, below 1 bars; 2021-01-29 (Fri), gap -0.10%, below 1 bars; 2021-06-18 (Fri), gap -0.22%, below 1 bars; 2021-12-01 (Wed), gap -0.46%, below 1 bars; 2022-07-26 (Tue), gap -0.07%, below 1 bars; 2023-01-19 (Thu), gap -0.80%, below 1 bars; 2023-02-24 (Fri), gap -0.11%, below 1 bars; 2023-03-07 (Tue), gap -0.01%, below 1 bars; 2024-07-30 (Tue), gap -0.18%, below 1 bars; 2025-02-03 (Mon), gap -0.00%, below 1 bars; 2025-12-17 (Wed), gap -0.54%, below 1 bars; 2026-01-20 (Tue), gap -0.54%, below 1 bars; 2026-09-10 (Thu), gap -0.05%, below 1 bars

## Current status (fresh data at run time)

Ticker | As of | Close | 50d SMA | Gap now | 50m SMA | Gap now | Cross-source
--- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2026-11-27 | 92.68 | 87.04 | +6.48% | 78.71 | +17.74% | 92.68 (0.00%)
RSP | Fri 2026-11-27 | 218.38 | 214.93 | +1.61% | 174.70 | +25.00% | 218.38 (0.00%)
SOXX | Fri 2026-11-27 | 134.07 | 165.28 | -18.89% | 86.64 | +54.75% | 134.07 (0.00%)
QQQ | Fri 2026-11-27 | 650.99 | 705.73 | -7.76% | 494.58 | +31.62% | 650.99 (0.00%)
ACWI | Fri 2026-11-27 | 150.58 | 156.84 | -3.99% | 119.52 | +25.98% | 150.58 (0.00%)
VTI | Fri 2026-11-27 | 359.40 | 372.19 | -3.44% | 280.91 | +27.94% | 359.40 (0.00%)
XLK | Fri 2026-11-27 | 160.15 | 182.32 | -12.16% | 117.06 | +36.81% | 160.15 (0.00%)
SPYM | Fri 2026-11-27 | 85.75 | 89.13 | -3.79% | 66.82 | +28.32% | 85.75 (0.00%)

## Summary

Ticker | 50d raw | 50d alerts | 50m raw | 50m alerts | Noise removed
--- | --- | --- | --- | --- | ---
XLP | 79 | 57 | 4 | 4 | 22
RSP | 70 | 51 | 1 | 1 | 19
SOXX | 80 | 69 | 0 | 0 | 11
QQQ | 69 | 50 | 1 | 1 | 19
ACWI | 77 | 58 | 2 | 2 | 19
VTI | 71 | 53 | 2 | 1 | 19
XLK | 80 | 55 | 0 | 0 | 25
SPYM | 74 | 57 | 1 | 0 | 18
