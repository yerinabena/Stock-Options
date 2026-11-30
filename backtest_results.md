# 50-SMA Crossing Backtest 2018-to-date — Forensic Edition

Window: 2018-01-01 to 2026-11-30.
Crossing = close falls below its 50 SMA after being at or above it the prior bar.
Alert = de-noised crossing. Daily tier: below for 4+ trading bars AND a span of 4+
calendar days. Monthly tier (primary focus): depth <= -1% OR below for 2+ month-ends.
Data: Yahoo daily (10y)
monthly (max); every event verified against stockanalysis.com full daily history.

## TradingView anchor verification (user's screenshots)

## XLP — Consumer Staples Select Sector SPDR Fund

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 334 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- XLP 50m SMA at 2026-11 (incl. live month): computed 79.11 (bar close 92.68) vs TradingView 78.71 (deviation 0.512%)
- XLP 50m SMA at 2026-11 (completed months only): computed 78.71 (bar close 92.68) vs TradingView 78.71 (deviation 0.005%) MATCH
- XLP 50m SMA at 2022-04 (incl. live month): computed 62.26 (bar close 77.64) vs TradingView 62.26 (deviation 0.001%) MATCH
- XLP 50m SMA at 2022-04 (completed months only): computed 61.78 (bar close 77.64) vs TradingView 62.26 (deviation 0.777%)
- XLP 50m SMA at 2023-04 (incl. live month): computed 67.22 (bar close 77.44) vs TradingView 67.22 (deviation 0.002%) MATCH
- XLP 50m SMA at 2023-04 (completed months only): computed 66.76 (bar close 77.44) vs TradingView 67.22 (deviation 0.685%)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 4 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-04-30 | 50.45 | 50.93 | -0.95% | 2 | 60 days | Fri 2018-06-29 (recovered +0.63% above SMA) | -2.75% on Thu 2018-05-31 | ref 50.45 OK (sealed)
2 | Mon 2018-12-31 | 50.78 | 52.28 | -2.87% | 1 | 31 days | Thu 2019-01-31 (recovered +1.96% above SMA) | -2.87% on Mon 2018-12-31 | ref 50.78 OK (sealed)
3 | Tue 2020-03-31 | 54.47 | 55.16 | -1.25% | 1 | 30 days | Thu 2020-04-30 (recovered +5.34% above SMA) | -1.25% on Tue 2020-03-31 | ref 54.47 OK (sealed)
4 | Tue 2023-10-31 | 67.86 | 68.91 | -1.52% | 1 | 30 days | Thu 2023-11-30 (recovered +2.27% above SMA) | -1.52% on Tue 2023-10-31 | ref 67.86 OK

### 50-month SMA episode ledger 2023-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2023-10-31 | 67.86 | 68.91 | -1.52% | 1 | 30 days | Thu 2023-11-30 (recovered +2.27% above SMA) | -1.52% on Tue 2023-10-31 | ref 67.86 OK

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: -1.52% on Tue 2023-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +0.55% on Fri 2025-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 38 of 79 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Fri | 2018-02-02 | 56.47 | 56.85 | -0.67% | 87 | ref 56.47 OK (sealed)
Tue | 2018-09-25 | 53.86 | 53.95 | -0.16% | 5 | ref 53.86 OK (sealed)
Tue | 2018-10-09 | 54.06 | 54.14 | -0.14% | 8 | ref 54.06 OK (sealed)
Fri | 2018-12-14 | 54.50 | 54.93 | -0.78% | 31 | ref 54.50 OK (sealed)
Wed | 2019-05-29 | 56.17 | 56.49 | -0.56% | 4 | ref 56.17 OK (sealed)
Thu | 2019-11-07 | 60.80 | 60.91 | -0.19% | 4 | ref 60.80 OK (sealed)
Mon | 2020-02-24 | 63.16 | 63.42 | -0.41% | 7 | ref 63.16 OK (sealed)
Thu | 2020-03-05 | 62.03 | 63.11 | -1.71% | 27 | ref 62.03 OK (sealed)
Wed | 2020-06-24 | 57.91 | 58.66 | -1.28% | 4 | ref 57.91 OK (sealed)
Mon | 2020-09-21 | 62.83 | 63.66 | -1.31% | 7 | ref 62.83 OK (sealed)
Mon | 2020-10-26 | 64.55 | 64.76 | -0.33% | 8 | ref 64.55 OK (sealed)
Mon | 2021-01-11 | 66.33 | 66.54 | -0.32% | 40 | ref 66.33 OK (sealed)
Wed | 2021-06-16 | 69.79 | 70.21 | -0.60% | 19 | ref 69.79 OK (sealed)
Fri | 2021-09-17 | 71.36 | 71.64 | -0.39% | 25 | ref 71.36 OK (sealed)
Fri | 2022-02-11 | 75.25 | 75.61 | -0.47% | 4 | ref 75.25 OK
Tue | 2022-02-22 | 75.44 | 75.99 | -0.72% | 23 | ref 75.44 OK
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
Tue | 2025-03-18 | 79.75 | 79.82 | -0.09% | 7 | ref 79.75 OK
Fri | 2025-04-04 | 78.46 | 80.64 | -2.70% | 6 | ref 78.46 OK
Tue | 2025-06-24 | 81.33 | 81.44 | -0.13% | 5 | ref 81.33 OK
Tue | 2025-07-08 | 81.35 | 81.45 | -0.12% | 10 | ref 81.35 OK
Mon | 2025-07-28 | 80.66 | 81.44 | -0.96% | 7 | ref 80.66 OK
Mon | 2025-08-25 | 81.06 | 81.34 | -0.34% | 65 | ref 81.06 OK
Wed | 2025-12-31 | 77.68 | 77.95 | -0.34% | 5 | ref 77.68 OK
Tue | 2026-03-17 | 84.70 | 84.86 | -0.19% | 31 | ref 84.70 OK
Fri | 2026-05-29 | 82.91 | 83.04 | -0.16% | 5 | ref 82.91 OK
Fri | 2026-09-04 | 84.58 | 85.03 | -0.53% | 25 | ref 84.58 OK

### 50-day SMA episode ledger 2024-01-01 to date: 16 verified alert(s); 20 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2024-04-04 | 74.21 | 74.50 | -0.39% | 12 | 18 days | Mon 2024-04-22 | -2.11% on Mon 2024-04-15 | ref 74.21 OK
2 | Fri 2024-06-28 | 76.58 | 76.82 | -0.32% | 4 | 7 days | Fri 2024-07-05 | -1.08% on Mon 2024-07-01 | ref 76.58 OK
3 | Mon 2024-10-07 | 80.66 | 81.48 | -1.00% | 5 | 7 days | Mon 2024-10-14 | -1.00% on Mon 2024-10-07 | ref 80.66 OK
4 | Mon 2024-10-21 | 81.55 | 82.15 | -0.73% | 24 | 32 days | Fri 2024-11-22 | -3.13% on Wed 2024-11-06 | ref 81.55 OK
5 | Tue 2024-12-17 | 81.47 | 81.48 | -0.01% | 25 | 41 days | Mon 2025-01-27 | -5.22% on Fri 2025-01-10 | ref 81.47 OK
6 | Tue 2025-01-28 | 78.76 | 79.92 | -1.45% | 9 | 13 days | Mon 2025-02-10 | -1.45% on Tue 2025-02-04 | ref 78.76 OK
7 | Tue 2025-03-18 | 79.75 | 79.82 | -0.09% | 7 | 9 days | Thu 2025-03-27 | -1.67% on Tue 2025-03-25 | ref 79.75 OK
8 | Fri 2025-04-04 | 78.46 | 80.64 | -2.70% | 6 | 10 days | Mon 2025-04-14 | -5.22% on Tue 2025-04-08 | ref 78.46 OK
9 | Tue 2025-06-24 | 81.33 | 81.44 | -0.13% | 5 | 7 days | Tue 2025-07-01 | -1.52% on Thu 2025-06-26 | ref 81.33 OK
10 | Tue 2025-07-08 | 81.35 | 81.45 | -0.12% | 10 | 14 days | Tue 2025-07-22 | -1.65% on Tue 2025-07-15 | ref 81.35 OK
11 | Mon 2025-07-28 | 80.66 | 81.44 | -0.96% | 7 | 9 days | Wed 2025-08-06 | -1.94% on Thu 2025-07-31 | ref 80.66 OK
12 | Mon 2025-08-25 | 81.06 | 81.34 | -0.34% | 65 | 92 days | Tue 2025-11-25 | -4.25% on Mon 2025-11-03 | ref 81.06 OK
13 | Wed 2025-12-31 | 77.68 | 77.95 | -0.34% | 5 | 8 days | Thu 2026-01-08 | -1.49% on Wed 2026-01-07 | ref 77.68 OK
14 | Tue 2026-03-17 | 84.70 | 84.86 | -0.19% | 31 | 44 days | Thu 2026-04-30 | -4.85% on Tue 2026-03-24 | ref 84.70 OK
15 | Fri 2026-05-29 | 82.91 | 83.04 | -0.16% | 5 | 7 days | Fri 2026-06-05 | -1.48% on Tue 2026-06-02 | ref 82.91 OK
16 | Fri 2026-09-04 | 84.58 | 85.03 | -0.53% | 25 | 38 days | Mon 2026-10-12 | -4.87% on Thu 2026-10-01 | ref 84.58 OK

_Noise: 41 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-09-04 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Thu 2026-09-03 | 85.26 | 85.02 | +0.28% | no | 85.26 | +0.000%
Fri 2026-09-04 | 84.58 | 85.03 | -0.53% | YES | 84.58 | +0.000%
Tue 2026-09-08 | 84.02 | 85.02 | -1.17% | YES | 84.02 | -0.000%
Wed 2026-09-09 | 83.05 | 84.99 | -2.28% | YES | 83.05 | +0.000%
Thu 2026-09-10 | 83.09 | 84.99 | -2.24% | YES | 83.09 | -0.000%
Fri 2026-09-11 | 83.38 | 84.99 | -1.90% | YES | 83.38 | -0.000%
Mon 2026-09-14 | 84.42 | 84.98 | -0.66% | YES | 84.42 | -0.000%
Tue 2026-09-15 | 83.73 | 84.98 | -1.47% | YES | 83.73 | +0.000%
Wed 2026-09-16 | 83.33 | 84.94 | -1.90% | YES | 83.33 | +0.000%
Thu 2026-09-17 | 83.49 | 84.93 | -1.69% | YES | 83.49 | -0.000%
Fri 2026-09-18 | 82.80 | 84.92 | -2.49% | YES | 82.80 | +0.000%
Mon 2026-09-21 | 81.92 | 84.87 | -3.48% | YES | 81.92 | -0.000%
Tue 2026-09-22 | 82.73 | 84.84 | -2.48% | YES | 82.73 | +0.000%
Wed 2026-09-23 | 82.43 | 84.82 | -2.81% | YES | 82.43 | +0.000%
Thu 2026-09-24 | 81.70 | 84.78 | -3.64% | YES | 81.70 | -0.000%
Fri 2026-09-25 | 82.06 | 84.71 | -3.13% | YES | 82.06 | -0.000%
Mon 2026-09-28 | 82.28 | 84.65 | -2.80% | YES | 82.28 | -0.000%
Tue 2026-09-29 | 81.85 | 84.59 | -3.24% | YES | 81.85 | -0.000%
Wed 2026-09-30 | 80.60 | 84.52 | -4.64% | YES | 80.60 | -0.000%
Thu 2026-10-01 | 80.33 | 84.44 | -4.87% | YES | 80.33 | +0.000%
Fri 2026-10-02 | 80.53 | 84.38 | -4.57% | YES | 80.53 | -0.000%
Mon 2026-10-05 | 81.04 | 84.32 | -3.89% | YES | 81.04 | +0.000%
Tue 2026-10-06 | 81.80 | 84.25 | -2.91% | YES | 81.80 | +0.000%
Wed 2026-10-07 | 81.70 | 84.14 | -2.91% | YES | 81.70 | -0.000%
Thu 2026-10-08 | 83.42 | 84.07 | -0.77% | YES | 83.42 | -0.000%
Fri 2026-10-09 | 83.43 | 84.03 | -0.71% | YES | 83.43 | +0.000%
Mon 2026-10-12 | 84.41 | 84.01 | +0.47% | no | 84.41 | +0.000%

## RSP — Invesco S&P 500 Equal Weight ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 282 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- RSP 50m SMA at 2026-11 (incl. live month): computed 176.28 (bar close 218.38) vs TradingView 174.70 (deviation 0.903%)
- RSP 50m SMA at 2026-11 (completed months only): computed 174.70 (bar close 218.38) vs TradingView 174.70 (deviation 0.001%) MATCH

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 84.02 | 96.62 | -13.04% | 2 | 59 days | Fri 2020-05-29 (recovered +3.27% above SMA) | -13.04% on Tue 2020-03-31 | ref 84.02 OK (sealed)

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +1.11% on Tue 2023-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +8.68% on Wed 2025-04-30 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 38 of 70 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 99.23 | 102.21 | -2.92% | 13 | ref 99.23 OK (sealed)
Tue | 2018-02-27 | 101.94 | 102.56 | -0.60% | 8 | ref 101.94 OK (sealed)
Wed | 2018-03-14 | 102.72 | 102.82 | -0.09% | 22 | ref 102.72 OK (sealed)
Fri | 2018-04-20 | 100.28 | 100.60 | -0.32% | 5 | ref 100.28 OK (sealed)
Mon | 2018-04-30 | 99.85 | 100.67 | -0.82% | 7 | ref 99.85 OK (sealed)
Thu | 2018-10-04 | 105.93 | 106.38 | -0.42% | 41 | ref 105.93 OK (sealed)
Tue | 2018-12-04 | 99.80 | 101.61 | -1.78% | 29 | ref 99.80 OK (sealed)
Mon | 2019-05-13 | 103.35 | 105.53 | -2.07% | 19 | ref 103.35 OK (sealed)
Fri | 2019-08-02 | 106.46 | 106.96 | -0.47% | 23 | ref 106.46 OK (sealed)
Tue | 2019-10-01 | 106.40 | 106.82 | -0.39% | 8 | ref 106.40 OK (sealed)
Mon | 2020-02-24 | 114.01 | 116.31 | -1.98% | 44 | ref 114.01 OK (sealed)
Mon | 2020-09-21 | 106.56 | 108.93 | -2.18% | 10 | ref 106.56 OK (sealed)
Tue | 2020-10-27 | 110.15 | 110.60 | -0.41% | 5 | ref 110.15 OK (sealed)
Thu | 2021-07-15 | 150.43 | 150.46 | -0.02% | 4 | ref 150.43 OK (sealed)
Fri | 2021-09-17 | 153.04 | 153.51 | -0.30% | 4 | ref 153.04 OK (sealed)
Tue | 2021-09-28 | 152.00 | 153.75 | -1.14% | 12 | ref 152.00 OK (sealed)
Tue | 2021-11-30 | 153.59 | 156.71 | -1.99% | 5 | ref 153.59 OK
Tue | 2022-01-18 | 159.01 | 159.93 | -0.57% | 16 | ref 159.01 OK
Thu | 2022-02-10 | 157.40 | 158.30 | -0.57% | 24 | ref 157.40 OK
Fri | 2022-04-22 | 152.39 | 154.99 | -1.68% | 60 | ref 152.39 OK
Wed | 2022-08-31 | 140.76 | 141.91 | -0.81% | 4 | ref 140.76 OK
Tue | 2022-09-13 | 141.28 | 143.05 | -1.24% | 32 | ref 141.28 OK
Thu | 2022-12-22 | 140.39 | 141.09 | -0.50% | 7 | ref 140.39 OK
Fri | 2023-02-24 | 146.85 | 147.24 | -0.27% | 4 | ref 146.85 OK
Tue | 2023-03-07 | 146.43 | 147.90 | -1.00% | 28 | ref 146.43 OK
Tue | 2023-05-02 | 142.84 | 143.63 | -0.55% | 12 | ref 142.84 OK
Tue | 2023-05-23 | 141.55 | 142.41 | -0.61% | 7 | ref 141.55 OK
Tue | 2023-08-15 | 149.25 | 150.06 | -0.54% | 11 | ref 149.25 OK
Thu | 2023-08-31 | 149.92 | 150.49 | -0.38% | 52 | ref 149.92 OK
Fri | 2024-04-12 | 161.98 | 163.42 | -0.88% | 17 | ref 161.98 OK
Wed | 2024-06-26 | 163.96 | 164.28 | -0.19% | 9 | ref 163.96 OK
Mon | 2024-12-16 | 181.56 | 181.90 | -0.19% | 22 | ref 181.56 OK
Mon | 2025-03-03 | 178.26 | 179.03 | -0.43% | 43 | ref 178.26 OK
Wed | 2025-10-29 | 188.33 | 188.86 | -0.28% | 9 | ref 188.33 OK
Thu | 2025-11-13 | 188.03 | 188.86 | -0.44% | 8 | ref 188.03 OK
Fri | 2026-03-06 | 198.15 | 199.27 | -0.56% | 23 | ref 198.15 OK
Tue | 2026-09-08 | 216.73 | 217.25 | -0.24% | 30 | ref 216.73 OK
Thu | 2026-11-19 | 211.63 | 214.95 | -1.54% | 4 | ref 211.63 OK

### 50-day SMA episode ledger 2024-01-01 to date: 9 verified alert(s); 15 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2024-04-12 | 161.98 | 163.42 | -0.88% | 17 | 25 days | Tue 2024-05-07 | -2.67% on Thu 2024-04-18 | ref 161.98 OK
2 | Wed 2024-06-26 | 163.96 | 164.28 | -0.19% | 9 | 14 days | Wed 2024-07-10 | -0.97% on Mon 2024-07-01 | ref 163.96 OK
3 | Mon 2024-12-16 | 181.56 | 181.90 | -0.19% | 22 | 36 days | Tue 2025-01-21 | -4.17% on Thu 2024-12-19 | ref 181.56 OK
4 | Mon 2025-03-03 | 178.26 | 179.03 | -0.43% | 43 | 60 days | Fri 2025-05-02 | -13.10% on Tue 2025-04-08 | ref 178.26 OK
5 | Wed 2025-10-29 | 188.33 | 188.86 | -0.28% | 9 | 13 days | Tue 2025-11-11 | -1.47% on Thu 2025-11-06 | ref 188.33 OK
6 | Thu 2025-11-13 | 188.03 | 188.86 | -0.44% | 8 | 12 days | Tue 2025-11-25 | -3.35% on Thu 2025-11-20 | ref 188.03 OK
7 | Fri 2026-03-06 | 198.15 | 199.27 | -0.56% | 23 | 34 days | Thu 2026-04-09 | -5.30% on Mon 2026-03-30 | ref 198.15 OK
8 | Tue 2026-09-08 | 216.73 | 217.25 | -0.24% | 30 | 42 days | Tue 2026-10-20 | -4.04% on Wed 2026-09-30 | ref 216.73 OK
9 | Thu 2026-11-19 | 211.63 | 214.95 | -1.54% | 4 | 6 days | Wed 2026-11-25 | -3.43% on Fri 2026-11-20 | ref 211.63 OK

_Noise: 32 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-09-08 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Fri 2026-09-04 | 219.00 | 217.12 | +0.87% | no | 219.00 | +0.000%
Tue 2026-09-08 | 216.73 | 217.25 | -0.24% | YES | 216.73 | -0.000%
Wed 2026-09-09 | 214.64 | 217.28 | -1.22% | YES | 214.64 | -0.000%
Thu 2026-09-10 | 213.17 | 217.29 | -1.90% | YES | 213.17 | -0.000%
Fri 2026-09-11 | 214.87 | 217.32 | -1.13% | YES | 214.87 | -0.000%
Mon 2026-09-14 | 215.01 | 217.32 | -1.06% | YES | 215.01 | -0.000%
Tue 2026-09-15 | 213.96 | 217.30 | -1.54% | YES | 213.96 | +0.000%
Wed 2026-09-16 | 212.28 | 217.25 | -2.29% | YES | 212.28 | -0.000%
Thu 2026-09-17 | 213.31 | 217.27 | -1.82% | YES | 213.31 | -0.000%
Fri 2026-09-18 | 212.29 | 217.25 | -2.28% | YES | 212.29 | -0.000%
Mon 2026-09-21 | 212.68 | 217.22 | -2.09% | YES | 212.68 | -0.000%
Tue 2026-09-22 | 212.80 | 217.19 | -2.02% | YES | 212.80 | +0.000%
Wed 2026-09-23 | 211.31 | 217.14 | -2.69% | YES | 211.31 | -0.000%
Thu 2026-09-24 | 210.26 | 217.09 | -3.15% | YES | 210.26 | -0.000%
Fri 2026-09-25 | 211.11 | 217.01 | -2.72% | YES | 211.11 | +0.000%
Mon 2026-09-28 | 209.74 | 216.94 | -3.32% | YES | 209.74 | +0.000%
Tue 2026-09-29 | 209.50 | 216.88 | -3.40% | YES | 209.50 | +0.000%
Wed 2026-09-30 | 208.02 | 216.79 | -4.04% | YES | 208.02 | +0.000%
Thu 2026-10-01 | 209.00 | 216.71 | -3.56% | YES | 209.00 | +0.000%
Fri 2026-10-02 | 209.73 | 216.67 | -3.20% | YES | 209.73 | -0.000%
Mon 2026-10-05 | 211.12 | 216.62 | -2.54% | YES | 211.12 | -0.000%
Tue 2026-10-06 | 212.33 | 216.56 | -1.95% | YES | 212.33 | +0.000%
Wed 2026-10-07 | 210.60 | 216.42 | -2.69% | YES | 210.60 | +0.000%
Thu 2026-10-08 | 211.87 | 216.34 | -2.07% | YES | 211.87 | -0.000%
Fri 2026-10-09 | 213.04 | 216.30 | -1.51% | YES | 213.04 | -0.000%
Mon 2026-10-12 | 213.19 | 216.26 | -1.42% | YES | 213.19 | +0.000%
Tue 2026-10-13 | 213.30 | 216.18 | -1.33% | YES | 213.30 | +0.000%
Wed 2026-10-14 | 212.09 | 216.02 | -1.82% | YES | 212.09 | -0.000%
Thu 2026-10-15 | 215.00 | 215.93 | -0.43% | YES | 215.00 | +0.000%
Fri 2026-10-16 | 214.09 | 215.84 | -0.81% | YES | 214.09 | -0.000%
Mon 2026-10-19 | 213.40 | 215.70 | -1.07% | YES | 213.40 | -0.000%
Tue 2026-10-20 | 215.86 | 215.61 | +0.11% | no | 215.86 | +0.000%

Episode from 2026-11-19 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-11-18 | 215.43 | 214.98 | +0.21% | no | 215.43 | -0.000%
Thu 2026-11-19 | 211.63 | 214.95 | -1.54% | YES | 211.63 | +0.000%
Fri 2026-11-20 | 207.44 | 214.80 | -3.43% | YES | 207.44 | +0.000%
Mon 2026-11-23 | 212.82 | 214.75 | -0.90% | YES | 212.82 | +0.000%
Tue 2026-11-24 | 213.96 | 214.75 | -0.37% | YES | 213.96 | +0.000%
Wed 2026-11-25 | 215.74 | 214.82 | +0.43% | no | 215.74 | +0.000%

## SOXX — iShares Semiconductor ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 303 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- SOXX 50m SMA at 2026-11 (incl. live month): computed 88.59 (bar close 134.07) vs TradingView 86.64 (deviation 2.255%)
- SOXX 50m SMA at 2026-11 (completed months only): computed 86.64 (bar close 134.07) vs TradingView 86.64 (deviation 0.002%) MATCH
- SOXX 50m SMA at 2016-04 (incl. live month): computed 8.30 (bar close 9.71) vs TradingView 8.30 (deviation 0.002%) MATCH
- SOXX 50m SMA at 2016-04 (completed months only): computed 8.23 (bar close 9.71) vs TradingView 8.30 (deviation 0.793%)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No verified monthly alert in the window.

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +7.92% on Wed 2025-04-30 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +7.92% on Wed 2025-04-30 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 39 of 80 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Wed | 2018-02-07 | 19.18 | 19.56 | -1.98% | 5 | ref 19.18 OK (sealed)
Tue | 2018-03-27 | 20.01 | 20.42 | -2.00% | 14 | ref 20.01 OK (sealed)
Wed | 2018-04-18 | 20.24 | 20.24 | -0.02% | 15 | ref 20.24 OK (sealed)
Mon | 2018-06-25 | 20.09 | 20.38 | -1.43% | 10 | ref 20.09 OK (sealed)
Wed | 2018-07-11 | 20.15 | 20.55 | -1.93% | 11 | ref 20.15 OK (sealed)
Fri | 2018-07-27 | 20.68 | 20.68 | -0.02% | 4 | ref 20.68 OK (sealed)
Fri | 2018-08-10 | 20.44 | 20.70 | -1.25% | 10 | ref 20.44 OK (sealed)
Tue | 2018-09-25 | 20.66 | 20.68 | -0.08% | 48 | ref 20.66 OK (sealed)
Tue | 2018-12-04 | 18.27 | 18.77 | -2.67% | 23 | ref 18.27 OK (sealed)
Mon | 2019-05-13 | 21.31 | 21.98 | -3.06% | 31 | ref 21.31 OK (sealed)
Fri | 2019-08-23 | 21.87 | 22.38 | -2.28% | 4 | ref 21.87 OK (sealed)
Mon | 2020-02-24 | 27.18 | 28.28 | -3.88% | 35 | ref 27.18 OK (sealed)
Wed | 2021-03-03 | 44.95 | 45.06 | -0.26% | 8 | ref 44.95 OK (sealed)
Fri | 2021-04-30 | 46.89 | 46.89 | -0.00% | 5 | ref 46.89 OK (sealed)
Mon | 2021-05-10 | 44.83 | 46.78 | -4.16% | 10 | ref 44.83 OK (sealed)
Tue | 2021-08-17 | 49.41 | 49.47 | -0.13% | 4 | ref 49.41 OK (sealed)
Tue | 2021-09-28 | 50.36 | 51.08 | -1.41% | 14 | ref 50.36 OK (sealed)
Tue | 2022-01-18 | 56.80 | 58.99 | -3.71% | 44 | ref 56.80 OK
Tue | 2022-04-05 | 49.99 | 51.99 | -3.83% | 40 | ref 49.99 OK
Wed | 2022-06-08 | 46.23 | 46.75 | -1.12% | 27 | ref 46.23 OK
Mon | 2022-08-29 | 42.00 | 42.75 | -1.76% | 50 | ref 42.00 OK
Thu | 2022-12-22 | 38.73 | 39.11 | -0.96% | 9 | ref 38.73 OK
Wed | 2023-04-19 | 46.70 | 46.88 | -0.39% | 18 | ref 46.70 OK
Wed | 2023-08-09 | 55.64 | 56.16 | -0.92% | 15 | ref 55.64 OK
Thu | 2023-09-07 | 55.17 | 56.30 | -2.01% | 25 | ref 55.17 OK
Fri | 2023-10-13 | 52.97 | 54.20 | -2.27% | 17 | ref 52.97 OK
Mon | 2024-04-15 | 71.77 | 72.65 | -1.21% | 15 | ref 71.77 OK
Tue | 2024-07-23 | 80.86 | 81.29 | -0.53% | 41 | ref 80.86 OK
Thu | 2024-10-31 | 72.75 | 75.29 | -3.38% | 4 | ref 72.75 OK
Tue | 2024-11-12 | 74.37 | 75.22 | -1.13% | 23 | ref 74.37 OK
Wed | 2024-12-18 | 71.86 | 74.36 | -3.36% | 4 | ref 71.86 OK
Mon | 2025-01-27 | 70.85 | 73.41 | -3.49% | 7 | ref 70.85 OK
Thu | 2025-02-06 | 73.43 | 73.47 | -0.04% | 5 | ref 73.43 OK
Mon | 2025-02-24 | 72.91 | 73.83 | -1.25% | 48 | ref 72.91 OK
Tue | 2025-11-18 | 92.33 | 94.48 | -2.28% | 6 | ref 92.33 OK
Thu | 2026-03-05 | 112.59 | 113.00 | -0.36% | 4 | ref 112.59 OK
Thu | 2026-03-12 | 110.06 | 113.96 | -3.42% | 16 | ref 110.06 OK
Wed | 2026-07-15 | 185.09 | 188.07 | -1.59% | 46 | ref 185.09 OK
Wed | 2026-10-14 | 173.14 | 179.48 | -3.53% | 32 | ref 173.14 OK

### 50-day SMA episode ledger 2024-01-01 to date: 13 verified alert(s); 11 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 71.77 | 72.65 | -1.21% | 15 | 21 days | Mon 2024-05-06 | -9.23% on Fri 2024-04-19 | ref 71.77 OK
2 | Tue 2024-07-23 | 80.86 | 81.29 | -0.53% | 41 | 58 days | Thu 2024-09-19 | -17.43% on Wed 2024-08-07 | ref 80.86 OK
3 | Thu 2024-10-31 | 72.75 | 75.29 | -3.38% | 4 | 6 days | Wed 2024-11-06 | -3.38% on Thu 2024-10-31 | ref 72.75 OK
4 | Tue 2024-11-12 | 74.37 | 75.22 | -1.13% | 23 | 34 days | Mon 2024-12-16 | -6.54% on Fri 2024-11-15 | ref 74.37 OK
5 | Wed 2024-12-18 | 71.86 | 74.36 | -3.36% | 4 | 6 days | Tue 2024-12-24 | -4.78% on Thu 2024-12-19 | ref 71.86 OK
6 | Mon 2025-01-27 | 70.85 | 73.41 | -3.49% | 7 | 9 days | Wed 2025-02-05 | -3.49% on Mon 2025-01-27 | ref 70.85 OK
7 | Thu 2025-02-06 | 73.43 | 73.47 | -0.04% | 5 | 7 days | Thu 2025-02-13 | -1.61% on Fri 2025-02-07 | ref 73.43 OK
8 | Mon 2025-02-24 | 72.91 | 73.83 | -1.25% | 48 | 67 days | Fri 2025-05-02 | -24.37% on Tue 2025-04-08 | ref 72.91 OK
9 | Tue 2025-11-18 | 92.33 | 94.48 | -2.28% | 6 | 8 days | Wed 2025-11-26 | -5.68% on Thu 2025-11-20 | ref 92.33 OK
10 | Thu 2026-03-05 | 112.59 | 113.00 | -0.36% | 4 | 6 days | Wed 2026-03-11 | -4.68% on Fri 2026-03-06 | ref 112.59 OK
11 | Thu 2026-03-12 | 110.06 | 113.96 | -3.42% | 16 | 25 days | Mon 2026-04-06 | -10.09% on Mon 2026-03-30 | ref 110.06 OK
12 | Wed 2026-07-15 | 185.09 | 188.07 | -1.59% | 46 | 65 days | Fri 2026-09-18 | -18.04% on Wed 2026-07-29 | ref 185.09 OK
13 | Wed 2026-10-14 | 173.14 | 179.48 | -3.53% | 32 | 44 days so far | ONGOING as of Fri 2026-11-27 | -26.60% on Fri 2026-11-20 | ref 173.14 OK

_Noise: 41 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-10-14 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Tue 2026-10-13 | 181.30 | 179.63 | +0.93% | no | 181.30 | +0.000%
Wed 2026-10-14 | 173.14 | 179.48 | -3.53% | YES | 173.14 | -0.000%
Thu 2026-10-15 | 171.57 | 179.37 | -4.35% | YES | 171.57 | +0.000%
Fri 2026-10-16 | 164.46 | 179.11 | -8.18% | YES | 164.46 | +0.000%
Mon 2026-10-19 | 167.31 | 178.83 | -6.44% | YES | 167.31 | -0.000%
Tue 2026-10-20 | 166.67 | 178.64 | -6.70% | YES | 166.67 | -0.000%
Wed 2026-10-21 | 170.12 | 178.48 | -4.68% | YES | 170.12 | -0.000%
Thu 2026-10-22 | 158.56 | 178.01 | -10.92% | YES | 158.56 | +0.000%
Fri 2026-10-23 | 159.40 | 177.52 | -10.21% | YES | 159.40 | -0.000%
Mon 2026-10-26 | 163.94 | 177.13 | -7.45% | YES | 163.94 | +0.000%
Tue 2026-10-27 | 170.35 | 176.81 | -3.65% | YES | 170.35 | +0.000%
Wed 2026-10-28 | 173.98 | 176.75 | -1.57% | YES | 173.98 | -0.000%
Thu 2026-10-29 | 171.29 | 176.71 | -3.07% | YES | 171.29 | -0.000%
Fri 2026-10-30 | 157.17 | 176.37 | -10.89% | YES | 157.17 | -0.000%
Mon 2026-11-02 | 151.22 | 175.93 | -14.05% | YES | 151.22 | -0.000%
Tue 2026-11-03 | 155.00 | 175.65 | -11.76% | YES | 155.00 | +0.000%
Wed 2026-11-04 | 150.14 | 175.23 | -14.32% | YES | 150.14 | -0.000%
Thu 2026-11-05 | 131.90 | 174.43 | -24.38% | YES | 131.90 | -0.000%
Fri 2026-11-06 | 136.53 | 173.66 | -21.38% | YES | 136.53 | -0.000%
Mon 2026-11-09 | 146.76 | 173.20 | -15.27% | YES | 146.76 | -0.000%
Tue 2026-11-10 | 146.59 | 172.73 | -15.13% | YES | 146.59 | -0.000%
Wed 2026-11-11 | 155.40 | 172.50 | -9.91% | YES | 155.40 | -0.000%
Thu 2026-11-12 | 154.99 | 172.26 | -10.02% | YES | 154.99 | +0.000%
Fri 2026-11-13 | 149.30 | 171.90 | -13.15% | YES | 149.30 | +0.000%
Mon 2026-11-16 | 141.22 | 171.26 | -17.54% | YES | 141.22 | +0.000%
Tue 2026-11-17 | 141.46 | 170.56 | -17.06% | YES | 141.46 | +0.000%
Wed 2026-11-18 | 141.85 | 169.85 | -16.49% | YES | 141.85 | +0.000%
Thu 2026-11-19 | 137.95 | 169.16 | -18.45% | YES | 137.95 | -0.000%
Fri 2026-11-20 | 123.40 | 168.12 | -26.60% | YES | 123.40 | +0.000%
Mon 2026-11-23 | 140.22 | 167.60 | -16.34% | YES | 140.22 | +0.000%
Tue 2026-11-24 | 128.62 | 166.85 | -22.91% | YES | 128.62 | -0.000%
Wed 2026-11-25 | 127.98 | 166.06 | -22.93% | YES | 127.98 | +0.000%
Fri 2026-11-27 | 134.07 | 165.28 | -18.89% | YES | 134.07 | +0.000%

## QQQ — Invesco QQQ Trust

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 331 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- QQQ 50m SMA at 2026-11 (incl. live month): computed 502.05 (bar close 650.99) vs TradingView 494.54 (deviation 1.518%)
- QQQ 50m SMA at 2026-11 (completed months only): computed 494.58 (bar close 650.99) vs TradingView 494.54 (deviation 0.009%) MATCH
- QQQ 50m SMA at 2025-11 (incl. live month): computed 414.28 (bar close 619.25) vs TradingView 494.54 (deviation 16.229%)
- QQQ 50m SMA at 2025-11 (completed months only): computed 409.06 (bar close 619.25) vs TradingView 494.54 (deviation 17.285%)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-12-30 | 266.28 | 271.23 | -1.83% | 1 | 32 days | Tue 2023-01-31 (recovered +7.63% above SMA) | -1.83% on Fri 2022-12-30 | ref 266.28 OK

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

Boundary episode(s) — slid below before 2023-01-01, recovered inside the window:
# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-12-30 | 266.28 | 271.23 | -1.83% | 1 | 32 days | Tue 2023-01-31 (recovered +7.63% above SMA) | -1.83% on Fri 2022-12-30 | ref 266.28 OK

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +6.16% on Tue 2023-02-28 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +23.75% on Mon 2025-03-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 34 of 69 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Wed | 2018-02-07 | 160.21 | 160.48 | -0.17% | 5 | ref 160.21 OK (sealed)
Thu | 2018-03-22 | 162.80 | 166.25 | -2.07% | 17 | ref 162.80 OK (sealed)
Fri | 2018-04-20 | 162.30 | 164.16 | -1.13% | 10 | ref 162.30 OK (sealed)
Fri | 2018-10-05 | 180.15 | 182.30 | -1.18% | 68 | ref 180.15 OK (sealed)
Fri | 2019-05-17 | 183.04 | 183.49 | -0.25% | 20 | ref 183.04 OK (sealed)
Wed | 2019-08-14 | 182.76 | 188.11 | -2.85% | 15 | ref 182.76 OK (sealed)
Fri | 2019-09-27 | 187.03 | 189.02 | -1.06% | 5 | ref 187.03 OK (sealed)
Tue | 2020-02-25 | 215.37 | 220.77 | -2.45% | 34 | ref 215.37 OK (sealed)
Thu | 2020-09-17 | 270.32 | 272.82 | -0.92% | 7 | ref 270.32 OK (sealed)
Wed | 2020-10-28 | 271.64 | 281.10 | -3.36% | 5 | ref 271.64 OK (sealed)
Tue | 2021-03-02 | 318.40 | 320.52 | -0.66% | 11 | ref 318.40 OK (sealed)
Thu | 2021-03-18 | 312.04 | 320.93 | -2.77% | 10 | ref 312.04 OK (sealed)
Mon | 2021-05-10 | 325.76 | 325.87 | -0.03% | 8 | ref 325.76 OK (sealed)
Mon | 2021-09-27 | 370.35 | 370.65 | -0.08% | 15 | ref 370.35 OK (sealed)
Wed | 2022-01-05 | 384.29 | 393.45 | -2.33% | 52 | ref 384.29 OK
Fri | 2022-04-08 | 349.15 | 349.52 | -0.11% | 68 | ref 349.15 OK
Tue | 2022-08-30 | 301.02 | 304.71 | -1.21% | 7 | ref 301.02 OK
Tue | 2022-09-13 | 293.70 | 307.40 | -4.46% | 42 | ref 293.70 OK
Thu | 2022-12-15 | 276.89 | 278.11 | -0.44% | 17 | ref 276.89 OK
Tue | 2023-08-15 | 366.42 | 369.66 | -0.88% | 10 | ref 366.42 OK
Fri | 2023-09-15 | 370.81 | 372.97 | -0.58% | 17 | ref 370.81 OK
Wed | 2023-10-18 | 363.37 | 366.63 | -0.89% | 12 | ref 363.37 OK
Mon | 2024-04-15 | 431.06 | 437.95 | -1.57% | 15 | ref 431.06 OK
Wed | 2024-07-24 | 463.38 | 472.50 | -1.93% | 16 | ref 463.38 OK
Tue | 2024-09-03 | 461.81 | 473.56 | -2.48% | 7 | ref 461.81 OK
Mon | 2025-02-24 | 519.87 | 523.60 | -0.71% | 47 | ref 519.87 OK
Mon | 2025-11-17 | 603.66 | 606.35 | -0.44% | 6 | ref 603.66 OK
Mon | 2025-12-15 | 610.54 | 613.56 | -0.49% | 4 | ref 610.54 OK
Tue | 2026-02-03 | 616.52 | 618.73 | -0.36% | 15 | ref 616.52 OK
Thu | 2026-02-26 | 609.24 | 615.89 | -1.08% | 28 | ref 609.24 OK
Wed | 2026-07-15 | 717.74 | 718.07 | -0.05% | 14 | ref 717.74 OK
Thu | 2026-08-20 | 710.93 | 713.05 | -0.30% | 5 | ref 710.93 OK
Fri | 2026-10-16 | 709.80 | 726.77 | -2.34% | 8 | ref 709.80 OK
Thu | 2026-10-29 | 715.34 | 725.41 | -1.39% | 21 | ref 715.34 OK

### 50-day SMA episode ledger 2024-01-01 to date: 12 verified alert(s); 15 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 431.06 | 437.95 | -1.57% | 15 | 21 days | Mon 2024-05-06 | -5.22% on Fri 2024-04-19 | ref 431.06 OK
2 | Wed 2024-07-24 | 463.38 | 472.50 | -1.93% | 16 | 22 days | Thu 2024-08-15 | -8.03% on Mon 2024-08-05 | ref 463.38 OK
3 | Tue 2024-09-03 | 461.81 | 473.56 | -2.48% | 7 | 9 days | Thu 2024-09-12 | -5.00% on Fri 2024-09-06 | ref 461.81 OK
4 | Mon 2025-02-24 | 519.87 | 523.60 | -0.71% | 47 | 66 days | Thu 2025-05-01 | -16.32% on Tue 2025-04-08 | ref 519.87 OK
5 | Mon 2025-11-17 | 603.66 | 606.35 | -0.44% | 6 | 8 days | Tue 2025-11-25 | -3.53% on Thu 2025-11-20 | ref 603.66 OK
6 | Mon 2025-12-15 | 610.54 | 613.56 | -0.49% | 4 | 4 days | Fri 2025-12-19 | -2.14% on Wed 2025-12-17 | ref 610.54 OK
7 | Tue 2026-02-03 | 616.52 | 618.73 | -0.36% | 15 | 22 days | Wed 2026-02-25 | -3.59% on Thu 2026-02-05 | ref 616.52 OK
8 | Thu 2026-02-26 | 609.24 | 615.89 | -1.08% | 28 | 41 days | Wed 2026-04-08 | -7.75% on Mon 2026-03-30 | ref 609.24 OK
9 | Wed 2026-07-15 | 717.74 | 718.07 | -0.05% | 14 | 20 days | Tue 2026-08-04 | -7.55% on Wed 2026-07-29 | ref 717.74 OK
10 | Thu 2026-08-20 | 710.93 | 713.05 | -0.30% | 5 | 7 days | Thu 2026-08-27 | -0.97% on Mon 2026-08-24 | ref 710.93 OK
11 | Fri 2026-10-16 | 709.80 | 726.77 | -2.34% | 8 | 12 days | Wed 2026-10-28 | -3.01% on Thu 2026-10-22 | ref 709.80 OK
12 | Thu 2026-10-29 | 715.34 | 725.41 | -1.39% | 21 | 29 days so far | ONGOING as of Fri 2026-11-27 | -14.42% on Fri 2026-11-20 | ref 715.34 OK

_Noise: 35 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-10-16 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Thu 2026-10-15 | 728.00 | 726.87 | +0.16% | no | 728.00 | +0.000%
Fri 2026-10-16 | 709.80 | 726.77 | -2.34% | YES | 709.80 | -0.000%
Mon 2026-10-19 | 718.36 | 726.68 | -1.14% | YES | 718.36 | -0.000%
Tue 2026-10-20 | 717.63 | 726.62 | -1.24% | YES | 717.63 | +0.000%
Wed 2026-10-21 | 725.20 | 726.75 | -0.21% | YES | 725.20 | +0.000%
Thu 2026-10-22 | 704.47 | 726.37 | -3.01% | YES | 704.47 | -0.000%
Fri 2026-10-23 | 704.40 | 725.81 | -2.95% | YES | 704.40 | +0.000%
Mon 2026-10-26 | 712.20 | 725.43 | -1.82% | YES | 712.20 | +0.000%
Tue 2026-10-27 | 721.25 | 725.26 | -0.55% | YES | 721.25 | +0.000%
Wed 2026-10-28 | 725.61 | 725.42 | +0.03% | no | 725.61 | -0.000%

Episode from 2026-10-29 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-28 | 725.61 | 725.42 | +0.03% | no | 725.61 | -0.000%
Thu 2026-10-29 | 715.34 | 725.41 | -1.39% | YES | 715.34 | +0.000%
Fri 2026-10-30 | 690.49 | 725.00 | -4.76% | YES | 690.49 | -0.000%
Mon 2026-11-02 | 681.09 | 724.35 | -5.97% | YES | 681.09 | +0.000%
Tue 2026-11-03 | 685.28 | 723.93 | -5.34% | YES | 685.28 | +0.000%
Wed 2026-11-04 | 691.95 | 723.56 | -4.37% | YES | 691.95 | +0.000%
Thu 2026-11-05 | 647.05 | 722.27 | -10.41% | YES | 647.05 | -0.000%
Fri 2026-11-06 | 656.10 | 720.97 | -9.00% | YES | 656.10 | -0.000%
Mon 2026-11-09 | 679.35 | 720.23 | -5.68% | YES | 679.35 | -0.000%
Tue 2026-11-10 | 674.76 | 719.39 | -6.20% | YES | 674.76 | +0.000%
Wed 2026-11-11 | 690.38 | 719.04 | -3.99% | YES | 690.38 | +0.000%
Thu 2026-11-12 | 688.17 | 718.62 | -4.24% | YES | 688.17 | -0.000%
Fri 2026-11-13 | 679.89 | 717.87 | -5.29% | YES | 679.89 | +0.000%
Mon 2026-11-16 | 661.75 | 716.72 | -7.67% | YES | 661.75 | +0.000%
Tue 2026-11-17 | 656.95 | 715.49 | -8.18% | YES | 656.95 | +0.000%
Wed 2026-11-18 | 659.51 | 714.36 | -7.68% | YES | 659.51 | +0.000%
Thu 2026-11-19 | 645.04 | 713.09 | -9.54% | YES | 645.04 | -0.000%
Fri 2026-11-20 | 608.45 | 710.96 | -14.42% | YES | 608.45 | +0.000%
Mon 2026-11-23 | 651.03 | 709.79 | -8.28% | YES | 651.03 | +0.000%
Tue 2026-11-24 | 638.10 | 708.47 | -9.93% | YES | 638.10 | -0.000%
Wed 2026-11-25 | 633.93 | 707.05 | -10.34% | YES | 633.93 | -0.000%
Fri 2026-11-27 | 650.99 | 705.73 | -7.76% | YES | 650.99 | -0.000%

## ACWI — iShares MSCI ACWI ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 223 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 2 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 62.57 | 67.72 | -7.61% | 1 | 30 days | Thu 2020-04-30 (recovered +0.98% above SMA) | -7.61% on Tue 2020-03-31 | ref 62.57 OK (sealed)
2 | Fri 2022-09-30 | 77.83 | 83.54 | -6.84% | 2 | 61 days | Wed 2022-11-30 (recovered +6.71% above SMA) | -6.84% on Fri 2022-09-30 | ref 77.83 OK

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +1.47% on Tue 2023-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +13.12% on Wed 2024-01-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 39 of 77 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 71.53 | 73.35 | -2.49% | 8 | ref 71.53 OK (sealed)
Tue | 2018-02-27 | 73.64 | 73.74 | -0.14% | 8 | ref 73.64 OK (sealed)
Tue | 2018-03-13 | 73.86 | 73.98 | -0.17% | 23 | ref 73.86 OK (sealed)
Fri | 2018-04-20 | 72.46 | 72.49 | -0.04% | 12 | ref 72.46 OK (sealed)
Tue | 2018-06-19 | 72.01 | 72.91 | -1.23% | 14 | ref 72.01 OK (sealed)
Wed | 2018-07-11 | 71.87 | 72.64 | -1.06% | 4 | ref 71.87 OK (sealed)
Fri | 2018-08-10 | 72.65 | 72.76 | -0.15% | 6 | ref 72.65 OK (sealed)
Thu | 2018-09-06 | 72.74 | 72.80 | -0.08% | 5 | ref 72.74 OK (sealed)
Thu | 2018-10-04 | 73.38 | 73.46 | -0.11% | 41 | ref 73.38 OK (sealed)
Tue | 2018-12-04 | 68.75 | 70.30 | -2.21% | 29 | ref 68.75 OK (sealed)
Mon | 2019-05-13 | 71.05 | 72.82 | -2.43% | 19 | ref 71.05 OK (sealed)
Thu | 2019-08-01 | 73.16 | 73.31 | -0.20% | 24 | ref 73.16 OK (sealed)
Mon | 2020-02-24 | 77.60 | 79.87 | -2.85% | 44 | ref 77.60 OK (sealed)
Mon | 2020-09-21 | 78.80 | 79.73 | -1.16% | 8 | ref 78.80 OK (sealed)
Mon | 2020-10-26 | 81.05 | 81.09 | -0.04% | 7 | ref 81.05 OK (sealed)
Wed | 2021-03-03 | 93.00 | 93.03 | -0.03% | 4 | ref 93.00 OK (sealed)
Fri | 2021-09-17 | 102.76 | 102.94 | -0.18% | 4 | ref 102.76 OK (sealed)
Mon | 2021-09-27 | 102.84 | 102.98 | -0.14% | 13 | ref 102.84 OK (sealed)
Tue | 2021-11-30 | 102.88 | 104.10 | -1.17% | 5 | ref 102.88 OK
Mon | 2021-12-13 | 103.57 | 104.54 | -0.93% | 8 | ref 103.57 OK
Wed | 2022-01-05 | 104.52 | 105.24 | -0.68% | 4 | ref 104.52 OK
Thu | 2022-01-13 | 104.44 | 105.15 | -0.68% | 46 | ref 104.44 OK
Mon | 2022-04-11 | 97.51 | 98.53 | -1.03% | 69 | ref 97.51 OK
Tue | 2022-08-30 | 86.46 | 87.41 | -1.09% | 7 | ref 86.46 OK
Tue | 2022-09-13 | 85.30 | 87.69 | -2.72% | 33 | ref 85.30 OK
Fri | 2023-02-24 | 88.16 | 88.68 | -0.58% | 4 | ref 88.16 OK
Tue | 2023-03-07 | 88.75 | 89.11 | -0.41% | 16 | ref 88.75 OK
Tue | 2023-08-15 | 95.12 | 96.19 | -1.11% | 10 | ref 95.12 OK
Tue | 2023-09-05 | 96.21 | 96.34 | -0.14% | 7 | ref 96.21 OK
Fri | 2023-09-15 | 95.82 | 96.46 | -0.66% | 35 | ref 95.82 OK
Mon | 2024-04-15 | 106.29 | 107.35 | -0.99% | 10 | ref 106.29 OK
Wed | 2024-07-24 | 112.02 | 112.77 | -0.67% | 5 | ref 112.02 OK
Thu | 2024-08-01 | 112.10 | 112.89 | -0.70% | 10 | ref 112.10 OK
Wed | 2024-12-18 | 117.19 | 120.36 | -2.63% | 20 | ref 117.19 OK
Thu | 2025-03-06 | 118.70 | 120.38 | -1.39% | 37 | ref 118.70 OK
Mon | 2025-11-17 | 138.58 | 139.03 | -0.32% | 6 | ref 138.58 OK
Tue | 2026-03-03 | 143.68 | 144.95 | -0.88% | 25 | ref 143.68 OK
Wed | 2026-07-22 | 156.19 | 156.23 | -0.03% | 7 | ref 156.19 OK
Wed | 2026-10-14 | 158.75 | 160.46 | -1.07% | 32 | ref 158.75 OK

### 50-day SMA episode ledger 2024-01-01 to date: 9 verified alert(s); 12 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 106.29 | 107.35 | -0.99% | 10 | 14 days | Mon 2024-04-29 | -2.72% on Fri 2024-04-19 | ref 106.29 OK
2 | Wed 2024-07-24 | 112.02 | 112.77 | -0.67% | 5 | 7 days | Wed 2024-07-31 | -1.19% on Thu 2024-07-25 | ref 112.02 OK
3 | Thu 2024-08-01 | 112.10 | 112.89 | -0.70% | 10 | 14 days | Thu 2024-08-15 | -4.89% on Mon 2024-08-05 | ref 112.10 OK
4 | Wed 2024-12-18 | 117.19 | 120.36 | -2.63% | 20 | 34 days | Tue 2025-01-21 | -3.00% on Fri 2025-01-10 | ref 117.19 OK
5 | Thu 2025-03-06 | 118.70 | 120.38 | -1.39% | 37 | 54 days | Tue 2025-04-29 | -12.89% on Tue 2025-04-08 | ref 118.70 OK
6 | Mon 2025-11-17 | 138.58 | 139.03 | -0.32% | 6 | 8 days | Tue 2025-11-25 | -2.59% on Thu 2025-11-20 | ref 138.58 OK
7 | Tue 2026-03-03 | 143.68 | 144.95 | -0.88% | 25 | 36 days | Wed 2026-04-08 | -6.65% on Mon 2026-03-30 | ref 143.68 OK
8 | Wed 2026-07-22 | 156.19 | 156.23 | -0.03% | 7 | 9 days | Fri 2026-07-31 | -2.33% on Wed 2026-07-29 | ref 156.19 OK
9 | Wed 2026-10-14 | 158.75 | 160.46 | -1.07% | 32 | 44 days so far | ONGOING as of Fri 2026-11-27 | -9.53% on Fri 2026-11-20 | ref 158.75 OK

_Noise: 38 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-09-29 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Mon 2026-09-28 | 159.68 | 159.39 | +0.18% | no | 159.68 | -0.000%
Tue 2026-09-29 | 159.46 | 159.49 | -0.02% | YES | 159.46 | +0.000%
Wed 2026-09-30 | 158.77 | 159.54 | -0.48% | YES | 158.76 | +0.003%
Thu 2026-10-01 | 158.74 | 159.59 | -0.53% | YES | 158.74 | +0.000%
Fri 2026-10-02 | 160.09 | 159.71 | +0.24% | no | 160.09 | -0.000%

Episode from 2026-10-08 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-07 | 160.71 | 160.11 | +0.37% | no | 160.71 | +0.000%
Thu 2026-10-08 | 159.79 | 160.26 | -0.29% | YES | 159.79 | -0.000%
Fri 2026-10-09 | 160.90 | 160.36 | +0.33% | no | 160.90 | -0.000%

Episode from 2026-10-14 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Tue 2026-10-13 | 160.69 | 160.50 | +0.12% | no | 160.69 | +0.000%
Wed 2026-10-14 | 158.75 | 160.46 | -1.07% | YES | 158.75 | +0.000%
Thu 2026-10-15 | 159.23 | 160.44 | -0.75% | YES | 159.23 | -0.000%
Fri 2026-10-16 | 157.74 | 160.39 | -1.65% | YES | 157.74 | +0.000%
Mon 2026-10-19 | 158.12 | 160.33 | -1.38% | YES | 158.12 | -0.000%
Tue 2026-10-20 | 158.77 | 160.28 | -0.94% | YES | 158.77 | +0.000%
Wed 2026-10-21 | 159.56 | 160.25 | -0.43% | YES | 159.56 | -0.000%
Thu 2026-10-22 | 157.41 | 160.17 | -1.72% | YES | 157.41 | +0.000%
Fri 2026-10-23 | 156.80 | 160.05 | -2.03% | YES | 156.80 | +0.000%
Mon 2026-10-26 | 157.57 | 159.96 | -1.49% | YES | 157.57 | +0.000%
Tue 2026-10-27 | 158.61 | 159.90 | -0.80% | YES | 158.61 | +0.000%
Wed 2026-10-28 | 159.22 | 159.88 | -0.41% | YES | 159.22 | +0.000%
Thu 2026-10-29 | 158.81 | 159.84 | -0.64% | YES | 158.81 | -0.000%
Fri 2026-10-30 | 156.04 | 159.76 | -2.33% | YES | 156.04 | -0.000%
Mon 2026-11-02 | 155.84 | 159.66 | -2.39% | YES | 155.84 | -0.000%
Tue 2026-11-03 | 155.87 | 159.58 | -2.32% | YES | 155.87 | -0.000%
Wed 2026-11-04 | 158.48 | 159.52 | -0.65% | YES | 158.48 | -0.000%
Thu 2026-11-05 | 152.43 | 159.35 | -4.35% | YES | 152.43 | -0.000%
Fri 2026-11-06 | 152.37 | 159.17 | -4.27% | YES | 152.37 | -0.000%
Mon 2026-11-09 | 156.35 | 159.08 | -1.71% | YES | 156.35 | +0.000%
Tue 2026-11-10 | 155.62 | 158.98 | -2.11% | YES | 155.62 | -0.000%
Wed 2026-11-11 | 157.43 | 158.94 | -0.95% | YES | 157.43 | -0.000%
Thu 2026-11-12 | 156.53 | 158.86 | -1.47% | YES | 156.53 | -0.000%
Fri 2026-11-13 | 156.10 | 158.75 | -1.67% | YES | 156.10 | +0.000%
Mon 2026-11-16 | 153.00 | 158.57 | -3.51% | YES | 153.00 | +0.000%
Tue 2026-11-17 | 151.34 | 158.37 | -4.44% | YES | 151.34 | -0.000%
Wed 2026-11-18 | 150.68 | 158.18 | -4.74% | YES | 150.68 | -0.000%
Thu 2026-11-19 | 147.74 | 157.96 | -6.47% | YES | 147.74 | +0.000%
Fri 2026-11-20 | 142.59 | 157.61 | -9.53% | YES | 142.59 | -0.000%
Mon 2026-11-23 | 148.94 | 157.41 | -5.38% | YES | 148.94 | +0.000%
Tue 2026-11-24 | 148.14 | 157.21 | -5.77% | YES | 148.14 | -0.000%
Wed 2026-11-25 | 148.00 | 157.01 | -5.74% | YES | 148.00 | +0.000%
Fri 2026-11-27 | 150.58 | 156.84 | -3.99% | YES | 150.58 | +0.000%

## VTI — Vanguard Total Stock Market ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 304 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 1 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 128.91 | 132.91 | -3.01% | 1 | 30 days | Thu 2020-04-30 (recovered +8.95% above SMA) | -3.01% on Tue 2020-03-31 | ref 128.91 OK (sealed)

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +5.44% on Tue 2023-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +17.00% on Wed 2025-04-30 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 34 of 71 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 135.74 | 139.37 | -2.60% | 8 | ref 135.74 OK (sealed)
Wed | 2018-02-28 | 139.00 | 140.20 | -0.86% | 4 | ref 139.00 OK (sealed)
Mon | 2018-03-19 | 139.84 | 140.94 | -0.78% | 20 | ref 139.84 OK (sealed)
Fri | 2018-04-20 | 137.50 | 138.06 | -0.40% | 12 | ref 137.50 OK (sealed)
Fri | 2018-10-05 | 147.63 | 148.44 | -0.55% | 40 | ref 147.63 OK (sealed)
Tue | 2018-12-04 | 138.33 | 141.73 | -2.40% | 29 | ref 138.33 OK (sealed)
Fri | 2019-05-17 | 146.24 | 146.74 | -0.34% | 14 | ref 146.24 OK (sealed)
Fri | 2019-08-09 | 148.92 | 149.83 | -0.61% | 18 | ref 148.92 OK (sealed)
Tue | 2019-10-01 | 149.03 | 150.20 | -0.78% | 8 | ref 149.03 OK (sealed)
Mon | 2020-02-24 | 164.30 | 166.31 | -1.21% | 43 | ref 164.30 OK (sealed)
Fri | 2020-09-18 | 169.09 | 169.36 | -0.16% | 8 | ref 169.09 OK (sealed)
Tue | 2020-10-27 | 172.93 | 173.20 | -0.16% | 6 | ref 172.93 OK (sealed)
Tue | 2021-09-28 | 224.34 | 229.14 | -2.10% | 12 | ref 224.34 OK (sealed)
Tue | 2021-11-30 | 233.45 | 233.80 | -0.15% | 4 | ref 233.45 OK
Wed | 2022-01-05 | 237.25 | 238.87 | -0.68% | 50 | ref 237.25 OK
Thu | 2022-04-21 | 220.22 | 222.14 | -0.87% | 60 | ref 220.22 OK
Tue | 2022-08-30 | 200.03 | 200.54 | -0.25% | 7 | ref 200.03 OK
Tue | 2022-09-13 | 197.77 | 202.22 | -2.20% | 33 | ref 197.77 OK
Fri | 2022-12-16 | 192.69 | 193.41 | -0.37% | 15 | ref 192.69 OK
Thu | 2023-03-09 | 196.57 | 200.38 | -1.90% | 16 | ref 196.57 OK
Tue | 2023-08-15 | 220.37 | 220.90 | -0.24% | 10 | ref 220.37 OK
Fri | 2023-09-15 | 221.03 | 222.69 | -0.75% | 35 | ref 221.03 OK
Fri | 2024-04-12 | 253.00 | 253.14 | -0.06% | 16 | ref 253.00 OK
Fri | 2024-08-02 | 262.90 | 267.99 | -1.90% | 9 | ref 262.90 OK
Mon | 2024-12-30 | 290.82 | 293.84 | -1.03% | 4 | ref 290.82 OK
Tue | 2025-01-07 | 291.41 | 294.30 | -0.98% | 7 | ref 291.41 OK
Fri | 2025-02-21 | 295.92 | 296.85 | -0.31% | 48 | ref 295.92 OK
Mon | 2025-11-17 | 326.43 | 329.54 | -0.94% | 6 | ref 326.43 OK
Thu | 2026-02-12 | 336.01 | 338.89 | -0.85% | 5 | ref 336.01 OK
Fri | 2026-02-27 | 338.77 | 339.26 | -0.15% | 27 | ref 338.77 OK
Thu | 2026-07-23 | 364.69 | 367.64 | -0.80% | 6 | ref 364.69 OK
Mon | 2026-09-28 | 375.84 | 375.89 | -0.01% | 4 | ref 375.84 OK
Wed | 2026-10-14 | 376.88 | 378.55 | -0.44% | 5 | ref 376.88 OK
Fri | 2026-10-30 | 371.57 | 377.44 | -1.55% | 20 | ref 371.57 OK

### 50-day SMA episode ledger 2024-01-01 to date: 12 verified alert(s); 11 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2024-04-12 | 253.00 | 253.14 | -0.06% | 16 | 24 days | Mon 2024-05-06 | -3.24% on Fri 2024-04-19 | ref 253.00 OK
2 | Fri 2024-08-02 | 262.90 | 267.99 | -1.90% | 9 | 13 days | Thu 2024-08-15 | -4.73% on Mon 2024-08-05 | ref 262.90 OK
3 | Mon 2024-12-30 | 290.82 | 293.84 | -1.03% | 4 | 7 days | Mon 2025-01-06 | -1.57% on Thu 2025-01-02 | ref 290.82 OK
4 | Tue 2025-01-07 | 291.41 | 294.30 | -0.98% | 7 | 10 days | Fri 2025-01-17 | -2.42% on Fri 2025-01-10 | ref 291.41 OK
5 | Fri 2025-02-21 | 295.92 | 296.85 | -0.31% | 48 | 69 days | Thu 2025-05-01 | -14.66% on Tue 2025-04-08 | ref 295.92 OK
6 | Mon 2025-11-17 | 326.43 | 329.54 | -0.94% | 6 | 8 days | Tue 2025-11-25 | -2.88% on Thu 2025-11-20 | ref 326.43 OK
7 | Thu 2026-02-12 | 336.01 | 338.89 | -0.85% | 5 | 8 days | Fri 2026-02-20 | -0.85% on Thu 2026-02-12 | ref 336.01 OK
8 | Fri 2026-02-27 | 338.77 | 339.26 | -0.15% | 27 | 40 days | Wed 2026-04-08 | -6.89% on Mon 2026-03-30 | ref 338.77 OK
9 | Thu 2026-07-23 | 364.69 | 367.64 | -0.80% | 6 | 8 days | Fri 2026-07-31 | -1.96% on Wed 2026-07-29 | ref 364.69 OK
10 | Mon 2026-09-28 | 375.84 | 375.89 | -0.01% | 4 | 4 days | Fri 2026-10-02 | -0.51% on Wed 2026-09-30 | ref 375.84 OK
11 | Wed 2026-10-14 | 376.88 | 378.55 | -0.44% | 5 | 7 days | Wed 2026-10-21 | -1.15% on Fri 2026-10-16 | ref 376.88 OK
12 | Fri 2026-10-30 | 371.57 | 377.44 | -1.55% | 20 | 28 days so far | ONGOING as of Fri 2026-11-27 | -9.00% on Fri 2026-11-20 | ref 371.57 OK

_Noise: 37 daily + 1 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-09-28 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Fri 2026-09-25 | 379.77 | 375.71 | +1.08% | no | 379.77 | -0.000%
Mon 2026-09-28 | 375.84 | 375.89 | -0.01% | YES | 375.84 | -0.000%
Tue 2026-09-29 | 375.26 | 376.07 | -0.21% | YES | 375.26 | +0.000%
Wed 2026-09-30 | 374.24 | 376.16 | -0.51% | YES | 374.24 | -0.000%
Thu 2026-10-01 | 375.18 | 376.29 | -0.29% | YES | 375.18 | -0.000%
Fri 2026-10-02 | 377.99 | 376.56 | +0.38% | no | 377.99 | -0.000%

Episode from 2026-10-14 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Tue 2026-10-13 | 381.32 | 378.63 | +0.71% | no | 381.32 | +0.000%
Wed 2026-10-14 | 376.88 | 378.55 | -0.44% | YES | 376.88 | +0.000%
Thu 2026-10-15 | 378.42 | 378.53 | -0.03% | YES | 378.42 | +0.000%
Fri 2026-10-16 | 374.07 | 378.43 | -1.15% | YES | 374.07 | +0.000%
Mon 2026-10-19 | 375.54 | 378.30 | -0.73% | YES | 375.54 | +0.000%
Tue 2026-10-20 | 377.09 | 378.21 | -0.30% | YES | 377.09 | -0.000%
Wed 2026-10-21 | 379.15 | 378.18 | +0.26% | no | 379.15 | -0.000%

Episode from 2026-10-22 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-21 | 379.15 | 378.18 | +0.26% | no | 379.15 | -0.000%
Thu 2026-10-22 | 374.90 | 378.05 | -0.83% | YES | 374.90 | -0.000%
Fri 2026-10-23 | 373.01 | 377.82 | -1.27% | YES | 373.01 | +0.000%
Mon 2026-10-26 | 375.59 | 377.65 | -0.55% | YES | 375.59 | -0.000%
Tue 2026-10-27 | 377.92 | 377.57 | +0.09% | no | 377.92 | +0.000%

Episode from 2026-10-30 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Thu 2026-10-29 | 378.24 | 377.54 | +0.19% | no | 378.24 | -0.000%
Fri 2026-10-30 | 371.57 | 377.44 | -1.55% | YES | 371.57 | +0.000%
Mon 2026-11-02 | 370.00 | 377.27 | -1.93% | YES | 370.00 | +0.000%
Tue 2026-11-03 | 371.21 | 377.16 | -1.58% | YES | 371.21 | -0.000%
Wed 2026-11-04 | 376.92 | 377.13 | -0.06% | YES | 376.92 | +0.000%
Thu 2026-11-05 | 360.52 | 376.78 | -4.31% | YES | 360.52 | -0.000%
Fri 2026-11-06 | 361.93 | 376.40 | -3.84% | YES | 361.93 | -0.000%
Mon 2026-11-09 | 370.90 | 376.23 | -1.42% | YES | 370.90 | -0.000%
Tue 2026-11-10 | 369.55 | 376.06 | -1.73% | YES | 369.55 | -0.000%
Wed 2026-11-11 | 374.25 | 376.04 | -0.48% | YES | 374.25 | +0.000%
Thu 2026-11-12 | 372.62 | 375.96 | -0.89% | YES | 372.62 | -0.000%
Fri 2026-11-13 | 371.11 | 375.76 | -1.24% | YES | 371.11 | -0.000%
Mon 2026-11-16 | 364.30 | 375.45 | -2.97% | YES | 364.30 | -0.000%
Tue 2026-11-17 | 360.19 | 375.10 | -3.98% | YES | 360.19 | +0.000%
Wed 2026-11-18 | 359.48 | 374.78 | -4.08% | YES | 359.48 | +0.000%
Thu 2026-11-19 | 352.41 | 374.37 | -5.86% | YES | 352.41 | +0.000%
Fri 2026-11-20 | 340.02 | 373.64 | -9.00% | YES | 340.02 | -0.000%
Mon 2026-11-23 | 355.27 | 373.25 | -4.82% | YES | 355.27 | -0.000%
Tue 2026-11-24 | 353.84 | 372.87 | -5.10% | YES | 353.84 | -0.000%
Wed 2026-11-25 | 353.20 | 372.51 | -5.18% | YES | 353.20 | +0.000%
Fri 2026-11-27 | 359.40 | 372.19 | -3.44% | YES | 359.40 | -0.000%

## XLK — Technology Select Sector SPDR Fund

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 334 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- XLK 50m SMA at 2026-11 (incl. live month): computed 118.98 (bar close 160.15) vs TradingView 117.06 (deviation 1.642%)
- XLK 50m SMA at 2026-11 (completed months only): computed 117.06 (bar close 160.15) vs TradingView 117.06 (deviation 0.002%) MATCH

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No verified monthly alert in the window.

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +14.84% on Tue 2023-02-28 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +20.62% on Mon 2025-03-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 33 of 80 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Wed | 2018-02-07 | 32.35 | 32.76 | -1.28% | 5 | ref 32.34 OK (sealed)
Thu | 2018-03-22 | 33.02 | 33.77 | -2.22% | 16 | ref 33.02 OK (sealed)
Fri | 2018-04-20 | 33.10 | 33.45 | -1.05% | 10 | ref 33.10 OK (sealed)
Fri | 2018-10-05 | 36.81 | 36.99 | -0.48% | 71 | ref 36.81 OK (sealed)
Fri | 2019-05-17 | 37.69 | 37.78 | -0.23% | 14 | ref 37.69 OK (sealed)
Fri | 2019-08-23 | 38.58 | 39.67 | -2.74% | 4 | ref 38.59 OK (sealed)
Mon | 2020-02-24 | 47.67 | 47.76 | -0.21% | 35 | ref 47.66 OK (sealed)
Mon | 2020-10-26 | 57.94 | 58.82 | -1.50% | 7 | ref 57.94 OK (sealed)
Wed | 2021-03-03 | 64.71 | 66.01 | -1.97% | 6 | ref 64.71 OK (sealed)
Thu | 2021-03-18 | 65.00 | 66.17 | -1.77% | 6 | ref 65.00 OK (sealed)
Mon | 2021-05-10 | 67.76 | 67.98 | -0.32% | 8 | ref 67.76 OK (sealed)
Mon | 2021-09-27 | 77.60 | 77.66 | -0.08% | 14 | ref 77.59 OK (sealed)
Wed | 2022-01-05 | 84.16 | 84.39 | -0.27% | 52 | ref 84.16 OK
Wed | 2022-04-06 | 77.17 | 77.43 | -0.34% | 70 | ref 77.17 OK
Mon | 2022-08-29 | 69.01 | 69.10 | -0.13% | 9 | ref 69.02 OK
Tue | 2022-09-13 | 66.00 | 69.73 | -5.35% | 33 | ref 66.00 OK
Mon | 2022-10-31 | 63.94 | 64.20 | -0.42% | 8 | ref 63.94 OK
Fri | 2022-12-16 | 63.74 | 63.78 | -0.06% | 16 | ref 63.74 OK
Fri | 2023-08-04 | 85.58 | 85.73 | -0.18% | 17 | ref 85.58 OK
Tue | 2023-09-12 | 85.27 | 86.43 | -1.34% | 20 | ref 85.27 OK
Wed | 2023-10-18 | 83.86 | 84.36 | -0.60% | 11 | ref 83.86 OK
Fri | 2024-04-12 | 102.71 | 103.14 | -0.42% | 16 | ref 102.71 OK
Wed | 2024-07-24 | 107.94 | 111.06 | -2.81% | 17 | ref 107.94 OK
Wed | 2024-08-28 | 109.71 | 110.71 | -0.90% | 10 | ref 109.71 OK
Tue | 2025-01-07 | 116.98 | 117.24 | -0.22% | 8 | ref 116.98 OK
Mon | 2025-01-27 | 113.79 | 117.61 | -3.25% | 10 | ref 113.78 OK
Fri | 2025-02-21 | 117.43 | 117.76 | -0.27% | 48 | ref 117.44 OK
Mon | 2025-11-17 | 141.82 | 142.79 | -0.68% | 10 | ref 141.82 OK
Fri | 2025-12-12 | 143.69 | 144.55 | -0.60% | 5 | ref 143.69 OK
Tue | 2026-02-03 | 142.08 | 144.54 | -1.70% | 44 | ref 142.08 OK
Wed | 2026-07-15 | 181.58 | 182.35 | -0.42% | 14 | ref 181.58 OK
Thu | 2026-10-15 | 189.19 | 189.97 | -0.41% | 9 | ref 189.19 OK
Thu | 2026-10-29 | 188.74 | 189.76 | -0.54% | 21 | ref 188.74 OK

### 50-day SMA episode ledger 2024-01-01 to date: 12 verified alert(s); 17 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2024-04-12 | 102.71 | 103.14 | -0.42% | 16 | 24 days | Mon 2024-05-06 | -6.49% on Fri 2024-04-19 | ref 102.71 OK
2 | Wed 2024-07-24 | 107.94 | 111.06 | -2.81% | 17 | 23 days | Fri 2024-08-16 | -10.84% on Wed 2024-08-07 | ref 107.94 OK
3 | Wed 2024-08-28 | 109.71 | 110.71 | -0.90% | 10 | 15 days | Thu 2024-09-12 | -7.12% on Fri 2024-09-06 | ref 109.71 OK
4 | Tue 2025-01-07 | 116.98 | 117.24 | -0.22% | 8 | 14 days | Tue 2025-01-21 | -3.09% on Mon 2025-01-13 | ref 116.98 OK
5 | Mon 2025-01-27 | 113.79 | 117.61 | -3.25% | 10 | 14 days | Mon 2025-02-10 | -3.25% on Mon 2025-01-27 | ref 113.78 OK
6 | Fri 2025-02-21 | 117.43 | 117.76 | -0.27% | 48 | 69 days | Thu 2025-05-01 | -18.47% on Tue 2025-04-08 | ref 117.44 OK
7 | Mon 2025-11-17 | 141.82 | 142.79 | -0.68% | 10 | 15 days | Tue 2025-12-02 | -4.87% on Thu 2025-11-20 | ref 141.82 OK
8 | Fri 2025-12-12 | 143.69 | 144.55 | -0.60% | 5 | 7 days | Fri 2025-12-19 | -3.51% on Wed 2025-12-17 | ref 143.69 OK
9 | Tue 2026-02-03 | 142.08 | 144.54 | -1.70% | 44 | 64 days | Wed 2026-04-08 | -9.02% on Mon 2026-03-30 | ref 142.08 OK
10 | Wed 2026-07-15 | 181.58 | 182.35 | -0.42% | 14 | 20 days | Tue 2026-08-04 | -8.93% on Wed 2026-07-29 | ref 181.58 OK
11 | Thu 2026-10-15 | 189.19 | 189.97 | -0.41% | 9 | 13 days | Wed 2026-10-28 | -3.93% on Thu 2026-10-22 | ref 189.19 OK
12 | Thu 2026-10-29 | 188.74 | 189.76 | -0.54% | 21 | 29 days so far | ONGOING as of Fri 2026-11-27 | -19.20% on Fri 2026-11-20 | ref 188.74 OK

_Noise: 47 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-10-15 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-14 | 190.43 | 189.90 | +0.28% | no | 190.43 | -0.000%
Thu 2026-10-15 | 189.19 | 189.97 | -0.41% | YES | 189.19 | +0.000%
Fri 2026-10-16 | 183.47 | 189.93 | -3.40% | YES | 183.47 | +0.000%
Mon 2026-10-19 | 185.96 | 189.89 | -2.07% | YES | 185.96 | +0.000%
Tue 2026-10-20 | 185.44 | 189.87 | -2.34% | YES | 185.44 | +0.000%
Wed 2026-10-21 | 188.54 | 189.92 | -0.73% | YES | 188.54 | -0.000%
Thu 2026-10-22 | 182.34 | 189.79 | -3.93% | YES | 182.34 | -0.000%
Fri 2026-10-23 | 183.23 | 189.64 | -3.38% | YES | 183.23 | -0.000%
Mon 2026-10-26 | 186.32 | 189.57 | -1.71% | YES | 186.32 | +0.000%
Tue 2026-10-27 | 189.49 | 189.55 | -0.03% | YES | 189.49 | +0.000%
Wed 2026-10-28 | 191.00 | 189.66 | +0.71% | no | 191.00 | +0.000%

Episode from 2026-10-29 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-28 | 191.00 | 189.66 | +0.71% | no | 191.00 | +0.000%
Thu 2026-10-29 | 188.74 | 189.76 | -0.54% | YES | 188.74 | +0.000%
Fri 2026-10-30 | 179.51 | 189.69 | -5.37% | YES | 179.51 | -0.000%
Mon 2026-11-02 | 174.22 | 189.51 | -8.07% | YES | 174.22 | +0.000%
Tue 2026-11-03 | 176.51 | 189.44 | -6.82% | YES | 176.51 | -0.000%
Wed 2026-11-04 | 176.50 | 189.33 | -6.78% | YES | 176.50 | +0.000%
Thu 2026-11-05 | 162.38 | 188.92 | -14.05% | YES | 162.38 | +0.000%
Fri 2026-11-06 | 164.74 | 188.45 | -12.58% | YES | 164.74 | +0.000%
Mon 2026-11-09 | 170.88 | 188.15 | -9.18% | YES | 170.88 | +0.000%
Tue 2026-11-10 | 168.91 | 187.80 | -10.06% | YES | 168.91 | +0.000%
Wed 2026-11-11 | 174.36 | 187.61 | -7.06% | YES | 174.36 | +0.000%
Thu 2026-11-12 | 173.77 | 187.42 | -7.28% | YES | 173.77 | +0.000%
Fri 2026-11-13 | 170.28 | 187.10 | -8.99% | YES | 170.28 | -0.000%
Mon 2026-11-16 | 164.76 | 186.65 | -11.73% | YES | 164.76 | -0.000%
Tue 2026-11-17 | 163.26 | 186.16 | -12.30% | YES | 163.26 | -0.000%
Wed 2026-11-18 | 163.81 | 185.68 | -11.78% | YES | 163.81 | -0.000%
Thu 2026-11-19 | 160.69 | 185.19 | -13.23% | YES | 160.69 | +0.000%
Fri 2026-11-20 | 149.01 | 184.41 | -19.20% | YES | 149.01 | -0.000%
Mon 2026-11-23 | 162.38 | 183.98 | -11.74% | YES | 162.38 | +0.000%
Tue 2026-11-24 | 157.09 | 183.44 | -14.37% | YES | 157.09 | -0.000%
Wed 2026-11-25 | 155.79 | 182.88 | -14.81% | YES | 155.79 | -0.000%
Fri 2026-11-27 | 160.15 | 182.32 | -12.16% | YES | 160.15 | -0.000%

## SPYM — SPDR Portfolio S&P 500 ETF

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 251 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 0 verified alert(s); 1 noise episode(s) excluded

No verified monthly alert in the window.

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +8.21% on Tue 2023-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +19.13% on Wed 2025-04-30 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 32 of 74 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 31.07 | 31.80 | -2.29% | 8 | ref 31.07 OK (sealed)
Wed | 2018-02-28 | 31.78 | 31.99 | -0.67% | 6 | ref 31.78 OK (sealed)
Fri | 2018-03-16 | 32.15 | 32.16 | -0.03% | 21 | ref 32.15 OK (sealed)
Fri | 2018-04-20 | 31.30 | 31.47 | -0.53% | 12 | ref 31.30 OK (sealed)
Fri | 2018-10-05 | 33.70 | 33.75 | -0.13% | 40 | ref 33.70 OK (sealed)
Tue | 2018-12-04 | 31.62 | 32.34 | -2.24% | 29 | ref 31.62 OK (sealed)
Fri | 2019-05-17 | 33.66 | 33.68 | -0.05% | 14 | ref 33.66 OK (sealed)
Fri | 2019-08-09 | 34.36 | 34.55 | -0.54% | 18 | ref 34.36 OK (sealed)
Tue | 2019-10-01 | 34.40 | 34.65 | -0.71% | 8 | ref 34.40 OK (sealed)
Mon | 2020-02-24 | 37.91 | 38.44 | -1.37% | 38 | ref 37.91 OK (sealed)
Mon | 2020-04-20 | 33.08 | 33.49 | -1.23% | 4 | ref 33.08 OK (sealed)
Fri | 2020-09-18 | 39.01 | 39.22 | -0.55% | 9 | ref 39.01 OK (sealed)
Mon | 2020-10-26 | 39.89 | 39.98 | -0.22% | 7 | ref 39.89 OK (sealed)
Mon | 2021-09-27 | 52.07 | 52.12 | -0.09% | 14 | ref 52.07 OK (sealed)
Thu | 2022-01-13 | 54.64 | 54.93 | -0.52% | 44 | ref 54.64 OK
Thu | 2022-04-21 | 51.53 | 51.78 | -0.48% | 60 | ref 51.53 OK
Tue | 2022-08-30 | 46.82 | 47.02 | -0.44% | 7 | ref 46.82 OK
Tue | 2022-09-13 | 46.24 | 47.40 | -2.44% | 33 | ref 46.24 OK
Fri | 2022-12-16 | 45.29 | 45.36 | -0.15% | 15 | ref 45.29 OK
Thu | 2023-03-09 | 46.03 | 46.90 | -1.86% | 14 | ref 46.03 OK
Tue | 2023-08-15 | 52.10 | 52.16 | -0.11% | 10 | ref 52.10 OK
Fri | 2023-09-15 | 52.30 | 52.61 | -0.59% | 35 | ref 52.30 OK
Mon | 2024-04-15 | 59.32 | 60.00 | -1.13% | 15 | ref 59.32 OK
Thu | 2024-08-01 | 63.86 | 63.93 | -0.12% | 10 | ref 63.86 OK
Mon | 2024-12-30 | 69.20 | 69.75 | -0.79% | 4 | ref 69.20 OK
Tue | 2025-01-07 | 69.27 | 69.84 | -0.81% | 7 | ref 69.27 OK
Mon | 2025-02-24 | 70.26 | 70.49 | -0.32% | 47 | ref 70.26 OK
Mon | 2025-11-17 | 78.32 | 78.70 | -0.49% | 6 | ref 78.32 OK
Thu | 2026-02-12 | 80.16 | 80.89 | -0.90% | 5 | ref 80.16 OK
Fri | 2026-02-27 | 80.76 | 80.94 | -0.23% | 27 | ref 80.76 OK
Thu | 2026-07-23 | 86.91 | 87.67 | -0.87% | 6 | ref 86.91 OK
Fri | 2026-10-30 | 88.95 | 90.31 | -1.51% | 20 | ref 88.95 OK

### 50-day SMA episode ledger 2024-01-01 to date: 10 verified alert(s); 15 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2024-04-15 | 59.32 | 60.00 | -1.13% | 15 | 21 days | Mon 2024-05-06 | -3.00% on Fri 2024-04-19 | ref 59.32 OK
2 | Thu 2024-08-01 | 63.86 | 63.93 | -0.12% | 10 | 14 days | Thu 2024-08-15 | -4.80% on Mon 2024-08-05 | ref 63.86 OK
3 | Mon 2024-12-30 | 69.20 | 69.75 | -0.79% | 4 | 7 days | Mon 2025-01-06 | -1.41% on Thu 2025-01-02 | ref 69.20 OK
4 | Tue 2025-01-07 | 69.27 | 69.84 | -0.81% | 7 | 10 days | Fri 2025-01-17 | -2.24% on Fri 2025-01-10 | ref 69.27 OK
5 | Mon 2025-02-24 | 70.26 | 70.49 | -0.32% | 47 | 66 days | Thu 2025-05-01 | -14.22% on Tue 2025-04-08 | ref 70.26 OK
6 | Mon 2025-11-17 | 78.32 | 78.70 | -0.49% | 6 | 8 days | Tue 2025-11-25 | -2.50% on Thu 2025-11-20 | ref 78.32 OK
7 | Thu 2026-02-12 | 80.16 | 80.89 | -0.90% | 5 | 8 days | Fri 2026-02-20 | -0.90% on Thu 2026-02-12 | ref 80.16 OK
8 | Fri 2026-02-27 | 80.76 | 80.94 | -0.23% | 27 | 40 days | Wed 2026-04-08 | -6.79% on Mon 2026-03-30 | ref 80.76 OK
9 | Thu 2026-07-23 | 86.91 | 87.67 | -0.87% | 6 | 8 days | Fri 2026-07-31 | -1.94% on Wed 2026-07-29 | ref 86.91 OK
10 | Fri 2026-10-30 | 88.95 | 90.31 | -1.51% | 20 | 28 days so far | ONGOING as of Fri 2026-11-27 | -9.15% on Fri 2026-11-20 | ref 88.95 OK

_Noise: 42 daily + 1 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-10-16 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Thu 2026-10-15 | 90.84 | 90.45 | +0.44% | no | 90.84 | -0.000%
Fri 2026-10-16 | 89.83 | 90.43 | -0.67% | YES | 89.83 | +0.000%
Mon 2026-10-19 | 90.23 | 90.42 | -0.21% | YES | 90.23 | +0.000%
Tue 2026-10-20 | 90.53 | 90.41 | +0.13% | no | 90.53 | -0.000%

Episode from 2026-10-22 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-21 | 90.99 | 90.41 | +0.64% | no | 90.99 | -0.000%
Thu 2026-10-22 | 89.93 | 90.39 | -0.51% | YES | 89.93 | +0.000%
Fri 2026-10-23 | 89.45 | 90.35 | -1.00% | YES | 89.45 | -0.000%
Mon 2026-10-26 | 90.06 | 90.32 | -0.29% | YES | 90.06 | -0.000%
Tue 2026-10-27 | 90.60 | 90.32 | +0.31% | no | 90.60 | -0.000%

Episode from 2026-10-30 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Thu 2026-10-29 | 90.59 | 90.33 | +0.29% | no | 90.59 | -0.000%
Fri 2026-10-30 | 88.95 | 90.31 | -1.51% | YES | 88.95 | -0.000%
Mon 2026-11-02 | 88.52 | 90.28 | -1.95% | YES | 88.52 | -0.000%
Tue 2026-11-03 | 88.78 | 90.26 | -1.64% | YES | 88.78 | -0.000%
Wed 2026-11-04 | 90.25 | 90.26 | -0.01% | YES | 90.25 | +0.000%
Thu 2026-11-05 | 86.30 | 90.18 | -4.31% | YES | 86.30 | +0.000%
Fri 2026-11-06 | 86.56 | 90.10 | -3.93% | YES | 86.56 | -0.000%
Mon 2026-11-09 | 88.59 | 90.06 | -1.63% | YES | 88.59 | -0.000%
Tue 2026-11-10 | 88.28 | 90.02 | -1.93% | YES | 88.28 | -0.000%
Wed 2026-11-11 | 89.42 | 90.02 | -0.66% | YES | 89.42 | -0.000%
Thu 2026-11-12 | 89.13 | 90.00 | -0.96% | YES | 89.13 | -0.000%
Fri 2026-11-13 | 88.77 | 89.95 | -1.31% | YES | 88.77 | -0.000%
Mon 2026-11-16 | 87.10 | 89.88 | -3.09% | YES | 87.10 | -0.000%
Tue 2026-11-17 | 86.22 | 89.80 | -3.99% | YES | 86.22 | +0.000%
Wed 2026-11-18 | 85.97 | 89.73 | -4.19% | YES | 85.97 | +0.000%
Thu 2026-11-19 | 84.26 | 89.63 | -5.99% | YES | 84.26 | +0.000%
Fri 2026-11-20 | 81.27 | 89.46 | -9.15% | YES | 81.27 | -0.000%
Mon 2026-11-23 | 85.04 | 89.37 | -4.85% | YES | 85.04 | +0.000%
Tue 2026-11-24 | 84.61 | 89.29 | -5.24% | YES | 84.61 | +0.000%
Wed 2026-11-25 | 84.37 | 89.20 | -5.42% | YES | 84.37 | +0.000%
Fri 2026-11-27 | 85.75 | 89.13 | -3.79% | YES | 85.75 | +0.000%

## XLV — Health Care Select Sector SPDR Fund

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: 334 sealed baseline bars, 0 alarm(s) on this ticker
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- XLV 50m SMA at 2018-01 (incl. live month): computed 70.65 (bar close 88.10) vs TradingView 70.76 (deviation 0.162%) MATCH
- XLV 50m SMA at 2018-01 (completed months only): computed 69.99 (bar close 88.10) vs TradingView 70.76 (deviation 1.090%)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2025-05-30 | 132.64 | 135.75 | -2.29% | 3 | 91 days | Fri 2025-08-29 (recovered +0.77% above SMA) | -4.21% on Thu 2025-07-31 | ref 132.64 OK

### 50-month SMA episode ledger 2023-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2025-05-30 | 132.64 | 135.75 | -2.29% | 3 | 91 days | Fri 2025-08-29 (recovered +0.77% above SMA) | -4.21% on Thu 2025-07-31 | ref 132.64 OK

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: -4.21% on Thu 2025-07-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2025-05-30 | 132.64 | 135.75 | -2.29% | 3 | 91 days | Fri 2025-08-29 (recovered +0.77% above SMA) | -4.21% on Thu 2025-07-31 | ref 132.64 OK

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: -4.21% on Thu 2025-07-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 39 of 79 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 83.04 | 84.98 | -2.29% | 9 | ref 83.04 OK (sealed)
Wed | 2018-02-28 | 84.14 | 85.42 | -1.50% | 7 | ref 84.14 OK (sealed)
Thu | 2018-03-15 | 85.69 | 85.81 | -0.14% | 30 | ref 85.69 OK (sealed)
Mon | 2018-04-30 | 82.26 | 83.16 | -1.08% | 9 | ref 82.26 OK (sealed)
Wed | 2018-10-10 | 92.18 | 92.44 | -0.29% | 4 | ref 92.18 OK (sealed)
Thu | 2018-10-18 | 92.35 | 92.68 | -0.36% | 14 | ref 92.35 OK (sealed)
Mon | 2018-11-12 | 91.69 | 92.27 | -0.63% | 11 | ref 91.69 OK (sealed)
Fri | 2018-12-14 | 88.96 | 91.36 | -2.63% | 23 | ref 88.96 OK (sealed)
Thu | 2019-01-24 | 88.81 | 89.01 | -0.22% | 4 | ref 88.81 OK (sealed)
Thu | 2019-04-11 | 90.64 | 91.38 | -0.81% | 16 | ref 90.64 OK (sealed)
Tue | 2019-05-07 | 88.88 | 90.43 | -1.71% | 20 | ref 88.88 OK (sealed)
Wed | 2019-07-31 | 91.14 | 91.55 | -0.45% | 29 | ref 91.14 OK (sealed)
Tue | 2019-09-24 | 90.67 | 91.02 | -0.38% | 15 | ref 90.67 OK (sealed)
Mon | 2020-02-24 | 100.17 | 102.61 | -2.38% | 32 | ref 100.17 OK (sealed)
Wed | 2020-06-24 | 97.75 | 100.03 | -2.28% | 4 | ref 97.75 OK (sealed)
Thu | 2020-09-17 | 105.70 | 105.93 | -0.22% | 12 | ref 105.70 OK (sealed)
Tue | 2020-10-27 | 105.89 | 106.08 | -0.18% | 6 | ref 105.89 OK (sealed)
Fri | 2021-02-19 | 114.41 | 114.82 | -0.36% | 16 | ref 114.41 OK (sealed)
Tue | 2021-03-16 | 115.32 | 115.39 | -0.06% | 4 | ref 115.32 OK (sealed)
Mon | 2021-09-20 | 131.15 | 132.95 | -1.35% | 25 | ref 131.15 OK (sealed)
Tue | 2021-11-30 | 129.73 | 130.81 | -0.83% | 4 | ref 129.73 OK
Thu | 2022-01-13 | 134.30 | 135.07 | -0.57% | 41 | ref 134.30 OK
Tue | 2022-04-26 | 132.20 | 134.12 | -1.43% | 46 | ref 132.20 OK
Fri | 2022-08-26 | 127.29 | 129.78 | -1.92% | 9 | ref 127.29 OK
Tue | 2022-09-13 | 127.03 | 130.03 | -2.31% | 29 | ref 127.03 OK
Mon | 2023-01-09 | 133.40 | 135.31 | -1.41% | 58 | ref 133.40 OK
Tue | 2023-05-23 | 130.00 | 131.26 | -0.96% | 16 | ref 130.00 OK
Mon | 2023-06-26 | 131.25 | 131.64 | -0.30% | 4 | ref 131.25 OK
Thu | 2023-07-06 | 130.52 | 131.24 | -0.55% | 6 | ref 130.52 OK
Tue | 2023-09-05 | 132.19 | 133.16 | -0.73% | 54 | ref 132.19 OK
Tue | 2024-04-02 | 144.19 | 144.50 | -0.21% | 27 | ref 144.19 OK
Wed | 2024-10-02 | 152.90 | 153.17 | -0.17% | 7 | ref 152.90 OK
Tue | 2024-10-15 | 152.85 | 153.68 | -0.54% | 65 | ref 152.85 OK
Tue | 2025-03-25 | 145.27 | 146.02 | -0.51% | 53 | ref 145.27 OK
Tue | 2025-06-17 | 133.47 | 134.75 | -0.95% | 8 | ref 133.47 OK
Thu | 2025-07-17 | 132.72 | 133.76 | -0.78% | 4 | ref 132.72 OK
Thu | 2025-07-31 | 130.43 | 133.93 | -2.61% | 10 | ref 130.43 OK
Thu | 2026-03-05 | 153.91 | 156.60 | -1.72% | 52 | ref 153.91 OK
Thu | 2026-10-01 | 166.20 | 168.44 | -1.33% | 4 | ref 166.20 OK

### 50-day SMA episode ledger 2024-01-01 to date: 9 verified alert(s); 17 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2024-04-02 | 144.19 | 144.50 | -0.21% | 27 | 37 days | Thu 2024-05-09 | -4.30% on Wed 2024-04-17 | ref 144.19 OK
2 | Wed 2024-10-02 | 152.90 | 153.17 | -0.17% | 7 | 9 days | Fri 2024-10-11 | -1.50% on Mon 2024-10-07 | ref 152.90 OK
3 | Tue 2024-10-15 | 152.85 | 153.68 | -0.54% | 65 | 98 days | Tue 2025-01-21 | -7.05% on Thu 2024-12-19 | ref 152.85 OK
4 | Tue 2025-03-25 | 145.27 | 146.02 | -0.51% | 53 | 77 days | Tue 2025-06-10 | -8.80% on Tue 2025-04-08 | ref 145.27 OK
5 | Tue 2025-06-17 | 133.47 | 134.75 | -0.95% | 8 | 13 days | Mon 2025-06-30 | -1.80% on Mon 2025-06-23 | ref 133.47 OK
6 | Thu 2025-07-17 | 132.72 | 133.76 | -0.78% | 4 | 6 days | Wed 2025-07-23 | -1.90% on Mon 2025-07-21 | ref 132.72 OK
7 | Thu 2025-07-31 | 130.43 | 133.93 | -2.61% | 10 | 14 days | Thu 2025-08-14 | -3.63% on Thu 2025-08-07 | ref 130.43 OK
8 | Thu 2026-03-05 | 153.91 | 156.60 | -1.72% | 52 | 75 days | Tue 2026-05-19 | -7.01% on Fri 2026-03-27 | ref 153.91 OK
9 | Thu 2026-10-01 | 166.20 | 168.44 | -1.33% | 4 | 6 days | Wed 2026-10-07 | -1.40% on Fri 2026-10-02 | ref 166.20 OK

_Noise: 40 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-10-01 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-09-30 | 168.42 | 168.30 | +0.07% | no | 168.42 | -0.000%
Thu 2026-10-01 | 166.20 | 168.44 | -1.33% | YES | 166.20 | -0.000%
Fri 2026-10-02 | 166.18 | 168.53 | -1.40% | YES | 166.18 | -0.000%
Mon 2026-10-05 | 167.37 | 168.63 | -0.75% | YES | 167.37 | -0.000%
Tue 2026-10-06 | 167.09 | 168.70 | -0.96% | YES | 167.09 | -0.000%
Wed 2026-10-07 | 168.81 | 168.73 | +0.05% | no | 168.81 | -0.000%

Episode from 2026-10-08 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-10-07 | 168.81 | 168.73 | +0.05% | no | 168.81 | -0.000%
Thu 2026-10-08 | 168.16 | 168.77 | -0.36% | YES | 168.16 | +0.000%
Fri 2026-10-09 | 170.81 | 168.92 | +1.12% | no | 170.81 | -0.000%

## XLI — Industrial Select Sector SPDR Fund

- cross-source coverage: 2021-11-29 to 2026-11-27 (stockanalysis range 10Y)
- drift-guard: no sealed baseline for this ticker yet
- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-month SMA episode ledger (PRIMARY FOCUS), 2018-01-01 to date: 2 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 59.01 | 69.67 | -15.30% | 4 | 122 days | Fri 2020-07-31 (recovered +1.42% above SMA) | -15.30% on Tue 2020-03-31 | no cross-source bar
2 | Fri 2022-09-30 | 82.84 | 84.62 | -2.11% | 1 | 31 days | Mon 2022-10-31 (recovered +11.04% above SMA) | -2.11% on Fri 2022-09-30 | ref 82.84 OK

### 50-month SMA episode ledger 2023-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2023-01-01.

_Closest approach of any month-end close to the 50m SMA since 2023-01-01: +7.25% on Tue 2023-10-31 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2024-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2024-01-01.

_Closest approach of any month-end close to the 50m SMA since 2024-01-01: +19.58% on Wed 2025-04-30 — a positive gap means the close stayed above the line._

### 50-month SMA episode ledger 2026-11-29 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2026-11-29.

### 50-day SMA alerts (de-noised): 42 of 79 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Mon | 2018-02-05 | 74.45 | 76.44 | -2.60% | 8 | no cross-source bar
Wed | 2018-02-28 | 76.65 | 77.30 | -0.84% | 7 | no cross-source bar
Mon | 2018-03-12 | 77.48 | 77.49 | -0.02% | 26 | no cross-source bar
Tue | 2018-04-24 | 73.40 | 75.46 | -2.73% | 12 | no cross-source bar
Tue | 2018-06-19 | 73.23 | 74.58 | -1.82% | 20 | no cross-source bar
Wed | 2018-10-10 | 75.40 | 77.52 | -2.74% | 67 | no cross-source bar
Mon | 2019-05-13 | 74.10 | 75.96 | -2.45% | 25 | no cross-source bar
Thu | 2019-08-01 | 76.31 | 76.35 | -0.05% | 24 | no cross-source bar
Tue | 2019-10-01 | 75.77 | 76.48 | -0.93% | 8 | no cross-source bar
Mon | 2020-02-24 | 81.21 | 82.88 | -2.02% | 46 | no cross-source bar
Fri | 2020-05-01 | 62.27 | 63.66 | -2.18% | 5 | no cross-source bar
Tue | 2020-05-12 | 60.57 | 61.43 | -1.40% | 4 | no cross-source bar
Tue | 2020-10-27 | 77.41 | 78.40 | -1.26% | 5 | no cross-source bar
Mon | 2021-01-25 | 87.91 | 88.28 | -0.42% | 8 | no cross-source bar
Wed | 2021-06-16 | 102.50 | 102.82 | -0.31% | 11 | no cross-source bar
Tue | 2021-07-13 | 102.63 | 103.27 | -0.62% | 6 | no cross-source bar
Tue | 2021-09-07 | 102.78 | 103.39 | -0.59% | 28 | no cross-source bar
Tue | 2021-11-30 | 100.77 | 103.23 | -2.39% | 4 | ref 100.77 OK
Fri | 2021-12-17 | 102.44 | 104.24 | -1.73% | 5 | ref 102.44 OK
Tue | 2022-01-18 | 104.63 | 104.94 | -0.30% | 40 | ref 104.63 OK
Wed | 2022-04-06 | 99.82 | 100.54 | -0.72% | 8 | ref 99.82 OK
Fri | 2022-04-22 | 98.43 | 100.36 | -1.92% | 31 | ref 98.43 OK
Wed | 2022-06-08 | 95.48 | 96.76 | -1.32% | 29 | ref 95.48 OK
Tue | 2022-09-13 | 92.25 | 93.49 | -1.32% | 30 | ref 92.25 OK
Thu | 2023-03-09 | 100.88 | 101.14 | -0.25% | 16 | ref 100.88 OK
Tue | 2023-04-04 | 99.09 | 100.66 | -1.56% | 8 | ref 99.09 OK
Tue | 2023-05-02 | 99.49 | 99.73 | -0.24% | 11 | ref 99.49 OK
Tue | 2023-05-23 | 98.56 | 99.06 | -0.51% | 7 | ref 98.56 OK
Wed | 2023-08-16 | 106.94 | 107.19 | -0.23% | 9 | ref 106.94 OK
Tue | 2023-09-05 | 106.97 | 108.07 | -1.02% | 48 | ref 106.97 OK
Wed | 2024-04-17 | 121.11 | 121.68 | -0.47% | 4 | ref 121.11 OK
Tue | 2024-05-28 | 122.94 | 123.86 | -0.74% | 16 | ref 122.94 OK
Fri | 2024-06-21 | 122.97 | 123.10 | -0.10% | 13 | ref 122.97 OK
Fri | 2024-08-02 | 122.73 | 123.38 | -0.53% | 4 | ref 122.73 OK
Wed | 2024-12-11 | 138.68 | 138.83 | -0.10% | 24 | ref 138.68 OK
Fri | 2025-02-21 | 134.84 | 136.33 | -1.09% | 5 | ref 134.84 OK
Mon | 2025-03-03 | 134.39 | 135.92 | -1.13% | 41 | ref 134.39 OK
Thu | 2025-11-13 | 152.00 | 153.14 | -0.75% | 10 | ref 152.00 OK
Thu | 2026-03-12 | 165.24 | 168.62 | -2.00% | 18 | ref 165.24 OK
Thu | 2026-08-20 | 179.77 | 181.59 | -1.00% | 52 | ref 179.77 OK
Wed | 2026-11-04 | 169.46 | 170.15 | -0.40% | 5 | ref 169.46 OK
Fri | 2026-11-13 | 168.78 | 168.96 | -0.11% | 10 | ref 168.78 OK

### 50-day SMA episode ledger 2024-01-01 to date: 12 verified alert(s); 17 noise episode(s) excluded

# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2024-04-17 | 121.11 | 121.68 | -0.47% | 4 | 6 days | Tue 2024-04-23 | -1.13% on Fri 2024-04-19 | ref 121.11 OK
2 | Tue 2024-05-28 | 122.94 | 123.86 | -0.74% | 16 | 23 days | Thu 2024-06-20 | -2.13% on Wed 2024-05-29 | ref 122.94 OK
3 | Fri 2024-06-21 | 122.97 | 123.10 | -0.10% | 13 | 20 days | Thu 2024-07-11 | -2.03% on Mon 2024-07-01 | ref 122.97 OK
4 | Fri 2024-08-02 | 122.73 | 123.38 | -0.53% | 4 | 6 days | Thu 2024-08-08 | -2.18% on Mon 2024-08-05 | ref 122.73 OK
5 | Wed 2024-12-11 | 138.68 | 138.83 | -0.10% | 24 | 37 days | Fri 2025-01-17 | -4.83% on Thu 2025-01-02 | ref 138.68 OK
6 | Fri 2025-02-21 | 134.84 | 136.33 | -1.09% | 5 | 7 days | Fri 2025-02-28 | -1.47% on Mon 2025-02-24 | ref 134.84 OK
7 | Mon 2025-03-03 | 134.39 | 135.92 | -1.13% | 41 | 58 days | Wed 2025-04-30 | -12.82% on Tue 2025-04-08 | ref 134.39 OK
8 | Thu 2025-11-13 | 152.00 | 153.14 | -0.75% | 10 | 15 days | Fri 2025-11-28 | -3.39% on Thu 2025-11-20 | ref 152.00 OK
9 | Thu 2026-03-12 | 165.24 | 168.62 | -2.00% | 18 | 27 days | Wed 2026-04-08 | -7.42% on Mon 2026-03-30 | ref 165.24 OK
10 | Thu 2026-08-20 | 179.77 | 181.59 | -1.00% | 52 | 75 days | Tue 2026-11-03 | -6.04% on Tue 2026-09-15 | ref 179.77 OK
11 | Wed 2026-11-04 | 169.46 | 170.15 | -0.40% | 5 | 7 days | Wed 2026-11-11 | -4.31% on Thu 2026-11-05 | ref 169.46 OK
12 | Fri 2026-11-13 | 168.78 | 168.96 | -0.11% | 10 | 14 days so far | ONGOING as of Fri 2026-11-27 | -6.88% on Fri 2026-11-20 | ref 168.78 OK

_Noise: 37 daily + 0 monthly crossing(s) excluded by the de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% OR below >= 2 bars); counts in Summary._

#### Autopsy: bar-by-bar evidence, recent and ongoing episodes

Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; the crossing bar is the first close below after a close at or above.

Episode from 2026-08-20 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Wed 2026-08-19 | 181.95 | 181.50 | +0.25% | no | 181.95 | -0.000%
Thu 2026-08-20 | 179.77 | 181.59 | -1.00% | YES | 179.77 | +0.000%
Fri 2026-08-21 | 180.25 | 181.80 | -0.85% | YES | 180.25 | +0.000%
Mon 2026-08-24 | 179.00 | 181.88 | -1.58% | YES | 179.00 | +0.000%
Tue 2026-08-25 | 178.40 | 181.92 | -1.94% | YES | 178.40 | -0.000%
Wed 2026-08-26 | 180.34 | 181.95 | -0.89% | YES | 180.34 | -0.000%
Thu 2026-08-27 | 178.80 | 181.93 | -1.72% | YES | 178.80 | +0.000%
Fri 2026-08-28 | 177.14 | 181.88 | -2.61% | YES | 177.14 | -0.000%
Mon 2026-08-31 | 175.13 | 181.77 | -3.65% | YES | 175.13 | +0.000%
Tue 2026-09-01 | 172.73 | 181.59 | -4.88% | YES | 172.73 | -0.000%
Wed 2026-09-02 | 172.78 | 181.48 | -4.79% | YES | 172.78 | -0.000%
Thu 2026-09-03 | 174.56 | 181.37 | -3.75% | YES | 174.56 | -0.000%
Fri 2026-09-04 | 175.27 | 181.19 | -3.27% | YES | 175.27 | +0.000%
Tue 2026-09-08 | 174.42 | 181.05 | -3.66% | YES | 174.42 | -0.000%
Wed 2026-09-09 | 171.79 | 180.83 | -5.00% | YES | 171.79 | -0.000%
Thu 2026-09-10 | 170.55 | 180.54 | -5.53% | YES | 170.55 | +0.000%
Fri 2026-09-11 | 172.37 | 180.32 | -4.41% | YES | 172.37 | -0.000%
Mon 2026-09-14 | 169.93 | 180.04 | -5.62% | YES | 169.93 | -0.000%
Tue 2026-09-15 | 168.85 | 179.71 | -6.04% | YES | 168.85 | +0.000%
Wed 2026-09-16 | 168.71 | 179.43 | -5.98% | YES | 168.71 | +0.000%
Thu 2026-09-17 | 169.01 | 179.20 | -5.69% | YES | 169.01 | -0.000%
Fri 2026-09-18 | 169.75 | 178.98 | -5.16% | YES | 169.75 | +0.000%
Mon 2026-09-21 | 169.98 | 178.74 | -4.90% | YES | 169.98 | -0.000%
Tue 2026-09-22 | 170.27 | 178.54 | -4.63% | YES | 170.27 | +0.000%
Wed 2026-09-23 | 170.10 | 178.33 | -4.62% | YES | 170.10 | +0.000%
Thu 2026-09-24 | 168.83 | 178.11 | -5.21% | YES | 168.83 | +0.000%
Fri 2026-09-25 | 170.43 | 177.91 | -4.20% | YES | 170.43 | -0.000%
Mon 2026-09-28 | 168.78 | 177.70 | -5.02% | YES | 168.78 | -0.000%
Tue 2026-09-29 | 169.13 | 177.52 | -4.73% | YES | 169.13 | +0.000%
Wed 2026-09-30 | 166.98 | 177.28 | -5.81% | YES | 166.98 | -0.000%
Thu 2026-10-01 | 168.64 | 177.08 | -4.77% | YES | 168.64 | -0.000%
Fri 2026-10-02 | 169.95 | 176.84 | -3.90% | YES | 169.95 | -0.000%
Mon 2026-10-05 | 170.10 | 176.59 | -3.68% | YES | 170.10 | +0.000%
Tue 2026-10-06 | 171.58 | 176.36 | -2.71% | YES | 171.58 | +0.000%
Wed 2026-10-07 | 167.84 | 176.06 | -4.67% | YES | 167.84 | -0.000%
Thu 2026-10-08 | 168.40 | 175.90 | -4.26% | YES | 168.40 | -0.000%
Fri 2026-10-09 | 169.25 | 175.72 | -3.68% | YES | 169.25 | +0.000%
Mon 2026-10-12 | 169.15 | 175.50 | -3.62% | YES | 169.15 | -0.000%
Tue 2026-10-13 | 168.67 | 175.21 | -3.73% | YES | 168.67 | -0.000%
Wed 2026-10-14 | 167.04 | 174.83 | -4.45% | YES | 167.04 | -0.000%
Thu 2026-10-15 | 167.89 | 174.46 | -3.76% | YES | 167.89 | -0.000%
Fri 2026-10-16 | 167.76 | 174.12 | -3.65% | YES | 167.76 | -0.000%
Mon 2026-10-19 | 166.68 | 173.75 | -4.07% | YES | 166.68 | -0.000%
Tue 2026-10-20 | 166.80 | 173.39 | -3.80% | YES | 166.80 | +0.000%
Wed 2026-10-21 | 168.31 | 173.04 | -2.73% | YES | 168.31 | -0.000%
Thu 2026-10-22 | 166.73 | 172.66 | -3.43% | YES | 166.73 | -0.000%
Fri 2026-10-23 | 164.62 | 172.24 | -4.42% | YES | 164.62 | -0.000%
Mon 2026-10-26 | 166.96 | 171.85 | -2.84% | YES | 166.96 | +0.000%
Tue 2026-10-27 | 167.92 | 171.48 | -2.07% | YES | 167.92 | -0.000%
Wed 2026-10-28 | 168.49 | 171.18 | -1.57% | YES | 168.49 | +0.000%
Thu 2026-10-29 | 170.13 | 170.94 | -0.47% | YES | 170.13 | +0.000%
Fri 2026-10-30 | 167.40 | 170.69 | -1.93% | YES | 167.40 | -0.000%
Mon 2026-11-02 | 169.71 | 170.48 | -0.45% | YES | 169.71 | +0.000%
Tue 2026-11-03 | 171.32 | 170.33 | +0.58% | no | 171.32 | +0.000%

Episode from 2026-11-04 (recovered): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Tue 2026-11-03 | 171.32 | 170.33 | +0.58% | no | 171.32 | +0.000%
Wed 2026-11-04 | 169.46 | 170.15 | -0.40% | YES | 169.46 | +0.000%
Thu 2026-11-05 | 162.47 | 169.79 | -4.31% | YES | 162.47 | +0.000%
Fri 2026-11-06 | 162.67 | 169.47 | -4.01% | YES | 162.67 | -0.000%
Mon 2026-11-09 | 168.89 | 169.30 | -0.24% | YES | 168.89 | -0.000%
Tue 2026-11-10 | 168.73 | 169.18 | -0.26% | YES | 168.73 | -0.000%
Wed 2026-11-11 | 170.97 | 169.14 | +1.08% | no | 170.97 | +0.000%

Episode from 2026-11-13 (ONGOING): prior bar + every bar of the episode:

Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev
--- | --- | --- | --- | --- | --- | ---
Thu 2026-11-12 | 169.44 | 169.07 | +0.22% | no | 169.44 | +0.000%
Fri 2026-11-13 | 168.78 | 168.96 | -0.11% | YES | 168.78 | -0.000%
Mon 2026-11-16 | 165.66 | 168.77 | -1.84% | YES | 165.66 | +0.000%
Tue 2026-11-17 | 164.75 | 168.57 | -2.27% | YES | 164.75 | +0.000%
Wed 2026-11-18 | 164.66 | 168.43 | -2.24% | YES | 164.66 | +0.000%
Thu 2026-11-19 | 161.36 | 168.25 | -4.09% | YES | 161.36 | +0.000%
Fri 2026-11-20 | 156.37 | 167.93 | -6.88% | YES | 156.37 | -0.000%
Mon 2026-11-23 | 162.47 | 167.78 | -3.16% | YES | 162.47 | +0.000%
Tue 2026-11-24 | 161.61 | 167.63 | -3.59% | YES | 161.61 | +0.000%
Wed 2026-11-25 | 162.95 | 167.52 | -2.73% | YES | 162.95 | -0.000%
Fri 2026-11-27 | 165.56 | 167.45 | -1.13% | YES | 165.56 | -0.000%

## All 10 ETFs — consolidated 50-month SMA episode ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | 1 | Mon 2018-04-30 | 50.45 | 50.93 | -0.95% | 2 | 60 days | Fri 2018-06-29 (recovered +0.63% above SMA) | -2.75% on Thu 2018-05-31 | ref 50.45 OK (sealed)
XLP | 2 | Mon 2018-12-31 | 50.78 | 52.28 | -2.87% | 1 | 31 days | Thu 2019-01-31 (recovered +1.96% above SMA) | -2.87% on Mon 2018-12-31 | ref 50.78 OK (sealed)
ACWI | 3 | Tue 2020-03-31 | 62.57 | 67.72 | -7.61% | 1 | 30 days | Thu 2020-04-30 (recovered +0.98% above SMA) | -7.61% on Tue 2020-03-31 | ref 62.57 OK (sealed)
RSP | 4 | Tue 2020-03-31 | 84.02 | 96.62 | -13.04% | 2 | 59 days | Fri 2020-05-29 (recovered +3.27% above SMA) | -13.04% on Tue 2020-03-31 | ref 84.02 OK (sealed)
VTI | 5 | Tue 2020-03-31 | 128.91 | 132.91 | -3.01% | 1 | 30 days | Thu 2020-04-30 (recovered +8.95% above SMA) | -3.01% on Tue 2020-03-31 | ref 128.91 OK (sealed)
XLI | 6 | Tue 2020-03-31 | 59.01 | 69.67 | -15.30% | 4 | 122 days | Fri 2020-07-31 (recovered +1.42% above SMA) | -15.30% on Tue 2020-03-31 | no cross-source bar
XLP | 7 | Tue 2020-03-31 | 54.47 | 55.16 | -1.25% | 1 | 30 days | Thu 2020-04-30 (recovered +5.34% above SMA) | -1.25% on Tue 2020-03-31 | ref 54.47 OK (sealed)
ACWI | 8 | Fri 2022-09-30 | 77.83 | 83.54 | -6.84% | 2 | 61 days | Wed 2022-11-30 (recovered +6.71% above SMA) | -6.84% on Fri 2022-09-30 | ref 77.83 OK
XLI | 9 | Fri 2022-09-30 | 82.84 | 84.62 | -2.11% | 1 | 31 days | Mon 2022-10-31 (recovered +11.04% above SMA) | -2.11% on Fri 2022-09-30 | ref 82.84 OK
QQQ | 10 | Fri 2022-12-30 | 266.28 | 271.23 | -1.83% | 1 | 32 days | Tue 2023-01-31 (recovered +7.63% above SMA) | -1.83% on Fri 2022-12-30 | ref 266.28 OK
XLP | 11 | Tue 2023-10-31 | 67.86 | 68.91 | -1.52% | 1 | 30 days | Thu 2023-11-30 (recovered +2.27% above SMA) | -1.52% on Tue 2023-10-31 | ref 67.86 OK
XLV | 12 | Fri 2025-05-30 | 132.64 | 135.75 | -2.29% | 3 | 91 days | Fri 2025-08-29 (recovered +0.77% above SMA) | -4.21% on Thu 2025-07-31 | ref 132.64 OK

Consolidated: 12 verified alerts across all 10 ETFs, 2 noise episode(s) excluded by the de-noise rule (monthly: depth <= -1% OR below for 2+ month-ends).

Noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
SPYM | — | Tue 2020-03-31 | 30.25 | 30.45 | -0.65% | 1 | 30 days | Thu 2020-04-30 (recovered +11.20% above SMA) | -0.65% on Tue 2020-03-31 | ref 30.25 OK (sealed)
VTI | — | Fri 2022-09-30 | 179.47 | 179.60 | -0.07% | 1 | 31 days | Mon 2022-10-31 (recovered +7.51% above SMA) | -0.07% on Fri 2022-09-30 | ref 179.47 OK

## Consolidated 50-month SMA episode ledger (2026-11-29 → rolling, no end date)

Window opens Sun 2026-11-29 and never closes; the first month-end captured is Mon 2026-11-30. Every future run appends any new episode here; boundary and ongoing episodes that began earlier but are live inside the window are listed too.

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No 50-month SMA episode has begun on or after 2026-11-29. All 10 ETFs closed above their 50-month SMA; tightest current margin +17.74%. This table fills automatically the moment any month-end close crosses below.
## Current status (fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA.

Ticker | As of | Close | 50m SMA | Gap now | 20m SMA | Price>20m | Price>50m | 50m<20m | 200m SMA | Price>200m | 20m>200m | 50m>200m | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2026-11-27 | 92.68 | 78.71 | +17.74% | 82.82 | yes | yes | yes | 57.27 | yes | yes | yes | 92.68 (0.00%)
RSP | Fri 2026-11-27 | 218.38 | 174.70 | +25.00% | 197.97 | yes | yes | yes | 109.51 | yes | yes | yes | 218.38 (0.00%)
SOXX | Fri 2026-11-27 | 134.07 | 86.64 | +54.75% | 124.09 | yes | yes | yes | 35.41 | yes | yes | yes | 134.07 (0.00%)
QQQ | Fri 2026-11-27 | 650.99 | 494.58 | +31.62% | 628.97 | yes | yes | yes | 237.28 | yes | yes | yes | 650.99 (0.00%)
ACWI | Fri 2026-11-27 | 150.58 | 119.52 | +25.98% | 143.80 | yes | yes | yes | 78.35 | yes | yes | yes | 150.58 (0.00%)
VTI | Fri 2026-11-27 | 359.40 | 280.91 | +27.94% | 338.97 | yes | yes | yes | 162.49 | yes | yes | yes | 359.40 (0.00%)
XLK | Fri 2026-11-27 | 160.15 | 117.06 | +36.81% | 152.09 | yes | yes | yes | 53.14 | yes | yes | yes | 160.15 (0.00%)
SPYM | Fri 2026-11-27 | 85.75 | 66.82 | +28.32% | 80.97 | yes | yes | yes | 37.85 | yes | yes | yes | 85.75 (0.00%)
XLV | Fri 2026-11-27 | 184.20 | 144.70 | +27.30% | 152.89 | yes | yes | yes | 92.08 | yes | yes | yes | 184.20 (0.00%)
XLI | Fri 2026-11-27 | 165.56 | 134.29 | +23.28% | 161.79 | yes | yes | yes | 79.75 | yes | yes | yes | 165.56 (0.00%)

Rule check: all 10 ETFs hold price above the 20m, 50m and 200m SMAs, with the 20m SMA above the 50m SMA and both the 20m and 50m SMAs above the 200m SMA.

## Summary

Ticker | 50d raw | 50d alerts | 50m raw | 50m alerts | Noise removed
--- | --- | --- | --- | --- | ---
XLP | 79 | 38 | 4 | 4 | 41
RSP | 70 | 38 | 1 | 1 | 32
SOXX | 80 | 39 | 0 | 0 | 41
QQQ | 69 | 34 | 1 | 1 | 35
ACWI | 77 | 39 | 2 | 2 | 38
VTI | 71 | 34 | 2 | 1 | 38
XLK | 80 | 33 | 0 | 0 | 47
SPYM | 74 | 32 | 1 | 0 | 43
XLV | 79 | 39 | 1 | 1 | 40
XLI | 79 | 42 | 2 | 2 | 37

## Validation (self-checks at run time)

- engine selftest: PASS (fresh-cross 4+ bars/4+ day span, standing-below, short-span and shallow rejections, dedupe scenarios)
- reconciliation: daily 368 alerts + 390 noise = 758 raw; monthly 12 alerts + 2 noise = 14 raw
- TradingView anchors (per-anchor convention): XLP 2026-11 0.005% MATCH; XLP 2022-04 0.001% MATCH; XLP 2023-04 0.002% MATCH; RSP 2026-11 0.001% MATCH; SOXX 2026-11 0.002% MATCH; SOXX 2016-04 0.002% MATCH; QQQ 2026-11 0.009% MATCH; QQQ 2025-11 17.285% negative-control PASS; XLK 2026-11 0.002% MATCH; XLV 2018-01 0.162% MATCH
- cross-source: 493 verified OK, 0 mismatches, 19 unverified (pre-cap rows beyond the stockanalysis.com 5-year history limit)
- parameters in force: SMA_WINDOW=50, MIN_HISTORY=51, DENOISE_MIN_GAP=1%, DENOISE_MIN_BARS_BELOW=2 (monthly), DENOISE_MIN_BARS_BELOW_DAILY=4, DENOISE_MIN_SPAN_DAYS=4, FRESH_WINDOW_DAILY=8, FRESH_WINDOW_MONTHLY=2, MAX_CROSS_SOURCE_DEVIATION=0.5%, ANCHOR_MATCH_MAX_DEVIATION=0.15%, MONTHLY_LEDGER_START=2023-01-01, MONTHLY_LEDGER_START_2024=2024-01-01

