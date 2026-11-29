# 5-Year 50-SMA Crossing Backtest — Forensic Edition

Window: 2021-11-30 to 2026-11-29.
Crossing = close falls below its 50 SMA after being at or above it the prior bar.
Alert = de-noised crossing: depth <= -1% OR below for 2+ bars. Data: Yahoo daily (5y)
and monthly (15y); every event verified against stockanalysis.com full daily history.

## TradingView anchor verification (user's screenshots)

## XLP — Consumer Staples Select Sector SPDR Fund

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- XLP 50m SMA at 2026-11 (incl. live month): computed 79.11 vs TradingView 78.71 (deviation 0.512%)
- XLP 50m SMA at 2026-11 (completed months only): computed 78.71 vs TradingView 78.71 (deviation 0.005%) MATCH

### 50-day SMA alerts (de-noised): 35 of 46 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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

### 50-month SMA alerts (de-noised): 1 of 1 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2023-10-01 | 67.86 | 68.91 | -1.52% | 1 | ref 67.86 OK

### Removed as noise: 11

2023-01-05 (Thu), gap -0.86%, below 1 bars; 2024-07-15 (Mon), gap -0.22%, below 1 bars; 2024-10-03 (Thu), gap -0.19%, below 1 bars; 2025-04-16 (Wed), gap -0.68%, below 1 bars; 2025-06-13 (Fri), gap -0.27%, below 1 bars; 2025-07-24 (Thu), gap -0.03%, below 1 bars; 2025-12-08 (Mon), gap -0.11%, below 1 bars; 2026-03-12 (Thu), gap -0.23%, below 1 bars; 2026-05-04 (Mon), gap -0.31%, below 1 bars; 2026-06-08 (Mon), gap -0.12%, below 1 bars; 2026-07-21 (Tue), gap -0.14%, below 1 bars

## RSP — Invesco S&P 500 Equal Weight ETF

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 28 of 42 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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

### 50-month SMA alerts (de-noised): 0 of 0 raw

None in the window.

### Removed as noise: 14

2022-04-12 (Tue), gap -0.17%, below 1 bars; 2022-07-26 (Tue), gap -0.18%, below 1 bars; 2022-11-03 (Thu), gap -0.19%, below 1 bars; 2023-01-05 (Thu), gap -0.60%, below 1 bars; 2023-04-20 (Thu), gap -0.01%, below 1 bars; 2024-06-04 (Tue), gap -0.14%, below 1 bars; 2024-06-11 (Tue), gap -0.01%, below 1 bars; 2024-06-14 (Fri), gap -0.33%, below 1 bars; 2024-08-12 (Mon), gap -0.21%, below 1 bars; 2025-02-07 (Fri), gap -0.11%, below 1 bars; 2025-02-12 (Wed), gap -0.18%, below 1 bars; 2025-02-27 (Thu), gap -0.52%, below 1 bars; 2025-05-06 (Tue), gap -0.07%, below 1 bars; 2026-04-10 (Fri), gap -0.66%, below 1 bars

## SOXX — iShares Semiconductor ETF

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 32 of 38 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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
Wed | 2026-10-14 | 173.14 | 179.48 | -3.53% | 31 | ref 173.14 OK

### 50-month SMA alerts (de-noised): 0 of 0 raw

None in the window.

### Removed as noise: 6

2022-04-01 (Fri), gap -0.93%, below 1 bars; 2022-07-26 (Tue), gap -0.25%, below 1 bars; 2022-11-09 (Wed), gap -0.75%, below 1 bars; 2023-04-12 (Wed), gap -0.35%, below 1 bars; 2024-10-23 (Wed), gap -0.10%, below 1 bars; 2026-03-03 (Tue), gap -0.73%, below 1 bars

## QQQ — Invesco QQQ Trust

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)
- QQQ 50m SMA at 2025-11 (incl. live month): computed 414.28 vs TradingView 494.54 (deviation 16.229%)
- QQQ 50m SMA at 2025-11 (completed months only): computed 409.06 vs TradingView 494.54 (deviation 17.285%)
- QQQ 50m SMA at 2026-11 (incl. live month): computed 502.05 vs TradingView 494.54 (deviation 1.518%)
- QQQ 50m SMA at 2026-11 (completed months only): computed 494.58 vs TradingView 494.54 (deviation 0.009%) MATCH

### 50-day SMA alerts (de-noised): 27 of 39 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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
Thu | 2026-10-29 | 715.34 | 725.41 | -1.39% | 20 | ref 715.34 OK

### 50-month SMA alerts (de-noised): 1 of 1 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Thu | 2022-12-01 | 266.28 | 271.23 | -1.83% | 1 | ref 266.28 OK

### Removed as noise: 12

2023-01-19 (Thu), gap -0.99%, below 1 bars; 2023-03-10 (Fri), gap -0.35%, below 1 bars; 2023-09-07 (Thu), gap -0.04%, below 1 bars; 2023-10-13 (Fri), gap -0.47%, below 1 bars; 2024-04-04 (Thu), gap -0.10%, below 1 bars; 2025-01-02 (Thu), gap -0.10%, below 1 bars; 2025-01-16 (Thu), gap -0.27%, below 1 bars; 2025-01-27 (Mon), gap -0.55%, below 1 bars; 2025-02-03 (Mon), gap -0.09%, below 1 bars; 2026-07-13 (Mon), gap -0.62%, below 1 bars; 2026-08-06 (Thu), gap -0.01%, below 1 bars; 2026-09-10 (Thu), gap -0.27%, below 1 bars

## ACWI — iShares MSCI ACWI ETF

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 29 of 38 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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
Wed | 2026-10-14 | 158.75 | 160.46 | -1.07% | 31 | ref 158.75 OK

### 50-month SMA alerts (de-noised): 1 of 1 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Thu | 2022-09-01 | 77.83 | 83.54 | -6.84% | 2 | ref 77.83 OK

### Removed as noise: 9

2022-03-23 (Wed), gap -0.24%, below 1 bars; 2022-10-31 (Mon), gap -0.11%, below 1 bars; 2022-11-09 (Wed), gap -0.09%, below 1 bars; 2022-12-22 (Thu), gap -0.16%, below 1 bars; 2023-01-05 (Thu), gap -0.66%, below 1 bars; 2024-11-15 (Fri), gap -0.07%, below 1 bars; 2025-02-27 (Thu), gap -0.61%, below 1 bars; 2026-06-26 (Fri), gap -0.10%, below 1 bars; 2026-10-08 (Thu), gap -0.29%, below 1 bars

## VTI — Vanguard Total Stock Market ETF

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 31 of 41 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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
Fri | 2026-10-30 | 371.57 | 377.44 | -1.55% | 19 | ref 371.57 OK

### 50-month SMA alerts (de-noised): 0 of 1 raw

None in the window.

### Removed as noise: 11

2022-07-26 (Tue), gap -0.06%, below 1 bars; 2023-01-19 (Thu), gap -0.62%, below 1 bars; 2023-04-26 (Wed), gap -0.20%, below 1 bars; 2023-05-04 (Thu), gap -0.05%, below 1 bars; 2023-11-09 (Thu), gap -0.21%, below 1 bars; 2024-07-25 (Thu), gap -0.26%, below 1 bars; 2025-12-17 (Wed), gap -0.41%, below 1 bars; 2026-01-20 (Tue), gap -0.07%, below 1 bars; 2026-02-23 (Mon), gap -0.77%, below 1 bars; 2026-09-10 (Thu), gap -0.29%, below 1 bars; 2022-09-01 (Thu), gap -0.07%, below 1 bars

## XLK — Technology Select Sector SPDR Fund

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 26 of 41 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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
Thu | 2026-10-29 | 188.74 | 189.76 | -0.54% | 20 | ref 188.74 OK

### 50-month SMA alerts (de-noised): 0 of 0 raw

None in the window.

### Removed as noise: 15

2022-03-23 (Wed), gap -0.54%, below 1 bars; 2023-01-19 (Thu), gap -0.94%, below 1 bars; 2023-10-13 (Fri), gap -0.12%, below 1 bars; 2024-04-04 (Thu), gap -0.80%, below 1 bars; 2024-04-10 (Wed), gap -0.62%, below 1 bars; 2024-05-07 (Tue), gap -0.17%, below 1 bars; 2024-07-19 (Fri), gap -0.09%, below 1 bars; 2024-08-22 (Thu), gap -0.68%, below 1 bars; 2024-08-26 (Mon), gap -0.27%, below 1 bars; 2024-09-18 (Wed), gap -0.06%, below 1 bars; 2024-10-31 (Thu), gap -0.40%, below 1 bars; 2026-01-08 (Thu), gap -0.43%, below 1 bars; 2026-01-30 (Fri), gap -0.35%, below 1 bars; 2026-07-07 (Tue), gap -0.21%, below 1 bars; 2026-07-13 (Mon), gap -0.11%, below 1 bars

## SPYM — SPDR Portfolio S&P 500 ETF

- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)

### 50-day SMA alerts (de-noised): 34 of 43 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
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
Fri | 2026-10-30 | 88.95 | 90.31 | -1.51% | 19 | ref 88.95 OK

### 50-month SMA alerts (de-noised): 0 of 0 raw

None in the window.

### Removed as noise: 9

2022-07-26 (Tue), gap -0.07%, below 1 bars; 2023-01-19 (Thu), gap -0.80%, below 1 bars; 2023-02-24 (Fri), gap -0.11%, below 1 bars; 2023-03-07 (Tue), gap -0.01%, below 1 bars; 2024-07-30 (Tue), gap -0.18%, below 1 bars; 2025-02-03 (Mon), gap -0.00%, below 1 bars; 2025-12-17 (Wed), gap -0.54%, below 1 bars; 2026-01-20 (Tue), gap -0.54%, below 1 bars; 2026-09-10 (Thu), gap -0.05%, below 1 bars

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
XLP | 46 | 35 | 1 | 1 | 11
RSP | 42 | 28 | 0 | 0 | 14
SOXX | 38 | 32 | 0 | 0 | 6
QQQ | 39 | 27 | 1 | 1 | 12
ACWI | 38 | 29 | 1 | 1 | 9
VTI | 41 | 31 | 1 | 0 | 11
XLK | 41 | 26 | 0 | 0 | 15
SPYM | 43 | 34 | 0 | 0 | 9
