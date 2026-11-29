# 20-month SMA episode ledger — attached stocks

Window: 2018-01-01 to 2026-11-29. Format identical to the 50-month ETF ledger. Crossing = month-end close falls below its 20-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends. Current status uses completed months only (verified TradingView convention).
Month-end closes are derived from the Yahoo daily series (validated source); Yahoo monthly bars are used only for pre-daily history and are autopsied against the daily-derived month-ends in the overlap.

## AAPL — Apple Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 34.25 vs daily month-end 28.95 (18.28%); 2017-03-01 yahoo 38.19 vs daily month-end 35.92 (6.33%); 2017-06-01 yahoo 41.00 vs daily month-end 36.01 (13.87%); 2017-09-01 yahoo 42.96 vs daily month-end 38.53 (11.50%); 2017-12-01 yahoo 44.53 vs daily month-end 42.31 (5.25%); 2018-03-01 yahoo 46.72 vs daily month-end 41.94 (11.38%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
2 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
3 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
4 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
5 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
6 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No month-end close slid below the 50m SMA on or after 2018-01-01.

## AMAT — Applied Materials Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 36.22 vs daily month-end 32.27 (12.24%); 2017-03-01 yahoo 45.88 vs daily month-end 38.90 (17.94%); 2017-06-01 yahoo 45.12 vs daily month-end 41.31 (9.22%); 2017-09-01 yahoo 52.77 vs daily month-end 52.09 (1.31%); 2017-12-01 yahoo 57.59 vs daily month-end 51.12 (12.66%); 2018-03-01 yahoo 50.78 vs daily month-end 55.61 (8.69%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 7 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-08-31 | 43.02 | 47.21 | -8.87% | 10 | 301 days | Fri 2019-06-28 (recovered +0.32% above SMA) | -30.43% on Wed 2018-10-31 | ref 43.02 OK (sealed)
2 | Fri 2022-04-29 | 110.35 | 120.43 | -8.37% | 11 | 336 days | Fri 2023-03-31 (recovered +4.29% above SMA) | -34.84% on Fri 2022-09-30 | ref 110.35 OK
3 | Fri 2023-04-28 | 113.03 | 116.67 | -3.12% | 1 | 33 days | Wed 2023-05-31 (recovered +14.03% above SMA) | -3.12% on Fri 2023-04-28 | ref 113.03 OK
4 | Tue 2024-12-31 | 162.63 | 175.86 | -7.52% | 1 | 31 days | Fri 2025-01-31 (recovered +1.20% above SMA) | -7.52% on Tue 2024-12-31 | ref 162.63 OK
5 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
6 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK
7 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 2 noise episode(s) excluded

No month-end close slid below the 50m SMA on or after 2018-01-01.

## AMD — Advanced Micro Devices Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 14.46 vs daily month-end 11.34 (27.51%); 2017-03-01 yahoo 11.19 vs daily month-end 14.55 (23.09%); 2017-06-01 yahoo 13.00 vs daily month-end 12.48 (4.17%); 2017-09-01 yahoo 10.89 vs daily month-end 12.75 (14.59%); 2017-12-01 yahoo 12.11 vs daily month-end 10.28 (17.80%); 2018-03-01 yahoo 13.73 vs daily month-end 10.05 (36.62%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2018-03-29 | 10.05 | 11.24 | -10.63% | 2 | 63 days | Thu 2018-05-31 (recovered +15.60% above SMA) | -10.63% on Thu 2018-03-29 | ref 10.05 OK (sealed)
2 | Fri 2022-04-29 | 85.52 | 101.03 | -15.36% | 11 | 336 days | Fri 2023-03-31 (recovered +0.84% above SMA) | -39.64% on Mon 2022-10-31 | ref 85.52 OK
3 | Fri 2023-04-28 | 89.37 | 96.12 | -7.02% | 1 | 33 days | Wed 2023-05-31 (recovered +22.01% above SMA) | -7.02% on Fri 2023-04-28 | ref 89.37 OK
4 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK

### 50-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 63.36 | 67.79 | -6.53% | 2 | 61 days | Wed 2022-11-30 (recovered +11.82% above SMA) | -12.30% on Mon 2022-10-31 | ref 63.36 OK
2 | Fri 2022-12-30 | 64.77 | 70.35 | -7.94% | 1 | 32 days | Tue 2023-01-31 (recovered +5.21% above SMA) | -7.94% on Fri 2022-12-30 | ref 64.77 OK
3 | Fri 2025-02-28 | 99.86 | 113.38 | -11.92% | 4 | 122 days | Mon 2025-06-30 (recovered +22.51% above SMA) | -14.59% on Wed 2025-04-30 | ref 99.86 OK

## ANET — Arista Networks Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 148 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 5 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 13.17 | 14.24 | -7.49% | 2 | 59 days | Thu 2019-02-28 (recovered +19.90% above SMA) | -7.49% on Mon 2018-12-31 | ref 13.17 OK (sealed)
2 | Fri 2019-05-31 | 15.29 | 15.98 | -4.35% | 1 | 28 days | Fri 2019-06-28 (recovered +0.35% above SMA) | -4.35% on Fri 2019-05-31 | ref 15.29 OK (sealed)
3 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
4 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
5 | Thu 2022-06-30 | 23.43 | 24.48 | -4.25% | 1 | 29 days | Fri 2022-07-29 (recovered +16.22% above SMA) | -4.25% on Thu 2022-06-30 | ref 23.43 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2020-09-30 | 12.93 | 13.08 | -1.15% | 2 | 61 days | Mon 2020-11-30 (recovered +25.54% above SMA) | -1.42% on Fri 2020-10-30 | ref 12.93 OK (sealed)

## AVGO — Broadcom Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 206 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2018-07-31 | 22.18 | 23.58 | -5.94% | 2 | 59 days | Fri 2018-09-28 (recovered +2.70% above SMA) | -7.93% on Fri 2018-08-31 | ref 22.18 OK (sealed)
2 | Wed 2018-10-31 | 22.35 | 24.09 | -7.22% | 2 | 61 days | Mon 2018-12-31 (recovered +4.44% above SMA) | -7.22% on Wed 2018-10-31 | ref 22.35 OK (sealed)
3 | Fri 2020-02-28 | 27.26 | 27.28 | -0.07% | 3 | 91 days | Fri 2020-05-29 (recovered +4.61% above SMA) | -13.34% on Tue 2020-03-31 | ref 27.26 OK (sealed)
4 | Thu 2022-06-30 | 48.58 | 51.35 | -5.40% | 1 | 29 days | Fri 2022-07-29 (recovered +2.93% above SMA) | -5.40% on Thu 2022-06-30 | ref 48.58 OK
5 | Wed 2022-08-31 | 49.91 | 52.33 | -4.62% | 3 | 91 days | Wed 2022-11-30 (recovered +4.49% above SMA) | -15.10% on Fri 2022-09-30 | ref 49.91 OK
6 | Fri 2026-10-30 | 326.08 | 327.83 | -0.53% | 2 | 28 days so far | ONGOING as of Fri 2026-11-27 | -6.78% on Fri 2026-11-27 | ref 326.08 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No month-end close slid below the 50m SMA on or after 2018-01-01.

## CRWD — CrowdStrike Holdings Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 301 extra bar(s) in already-seen months (e.g. 2019-06, 2019-07, 2019-08, 2019-09, 2019-10, 2019-11, 2019-12, 2020-01) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 46/90 bars deviate > 0.5% (e.g. 2019-07-29 yahoo 22.00 vs daily month-end 22.27 (1.19%); 2019-09-30 yahoo 15.96 vs daily month-end 14.58 (9.48%); 2019-10-28 yahoo 12.12 vs daily month-end 12.48 (2.83%); 2019-12-30 yahoo 12.69 vs daily month-end 12.47 (1.76%); 2020-03-30 yahoo 14.45 vs daily month-end 13.92 (3.84%); 2020-04-27 yahoo 17.30 vs daily month-end 16.92 (2.29%))
- drift-guard: 89 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2022-01-31 | 45.16 | 49.08 | -7.99% | 2 | 59 days | Thu 2022-03-31 (recovered +9.83% above SMA) | -7.99% on Mon 2022-01-31 | ref 45.16 OK
2 | Fri 2022-04-29 | 49.69 | 52.60 | -5.54% | 15 | 458 days | Mon 2023-07-31 (recovered +0.95% above SMA) | -47.39% on Fri 2022-12-30 | ref 49.69 OK
3 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No month-end close slid below the 50m SMA on or after 2018-01-01.

## CSCO — Cisco Systems Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 440 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2019-08-30 | 46.81 | 47.64 | -1.75% | 1 | 31 days | Mon 2019-09-30 (recovered +2.86% above SMA) | -1.75% on Fri 2019-08-30 | ref 46.81 OK (sealed)
2 | Thu 2019-10-31 | 47.51 | 48.17 | -1.38% | 16 | 484 days | Fri 2021-02-26 (recovered +0.12% above SMA) | -23.27% on Fri 2020-10-30 | ref 47.51 OK (sealed)
3 | Fri 2022-04-29 | 48.98 | 51.01 | -3.98% | 11 | 336 days | Fri 2023-03-31 (recovered +3.14% above SMA) | -22.36% on Fri 2022-09-30 | ref 48.98 OK
4 | Fri 2023-04-28 | 47.25 | 50.10 | -5.69% | 2 | 63 days | Fri 2023-06-30 (recovered +4.21% above SMA) | -5.69% on Fri 2023-04-28 | ref 47.25 OK
5 | Thu 2024-02-29 | 48.37 | 49.18 | -1.65% | 1 | 28 days | Thu 2024-03-28 (recovered +1.01% above SMA) | -1.65% on Thu 2024-02-29 | ref 48.37 OK
6 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK

### 50-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 3 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 39.31 | 39.90 | -1.49% | 1 | 30 days | Thu 2020-04-30 (recovered +5.35% above SMA) | -1.49% on Tue 2020-03-31 | ref 39.31 OK (sealed)
2 | Wed 2020-09-30 | 39.39 | 41.81 | -5.78% | 2 | 61 days | Mon 2020-11-30 (recovered +2.13% above SMA) | -14.31% on Fri 2020-10-30 | ref 39.39 OK (sealed)
3 | Tue 2022-05-31 | 45.05 | 48.61 | -7.32% | 6 | 183 days | Wed 2022-11-30 (recovered +2.32% above SMA) | -17.73% on Fri 2022-09-30 | ref 45.05 OK
4 | Fri 2022-12-30 | 47.64 | 48.63 | -2.04% | 1 | 32 days | Tue 2023-01-31 (recovered +0.05% above SMA) | -2.04% on Fri 2022-12-30 | ref 47.64 OK
5 | Fri 2023-04-28 | 47.25 | 48.76 | -3.09% | 1 | 33 days | Wed 2023-05-31 (recovered +2.05% above SMA) | -3.09% on Fri 2023-04-28 | ref 47.25 OK
6 | Tue 2024-04-30 | 46.98 | 49.08 | -4.27% | 4 | 122 days | Fri 2024-08-30 (recovered +2.28% above SMA) | -5.53% on Fri 2024-05-31 | ref 46.98 OK

## DELL — Dell Technologies Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 122 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2019-11-29 | 24.58 | 26.61 | -7.65% | 7 | 214 days | Tue 2020-06-30 (recovered +5.85% above SMA) | -24.52% on Tue 2020-03-31 | ref 24.58 OK (sealed)
2 | Thu 2022-06-30 | 46.21 | 48.29 | -4.31% | 12 | 365 days | Fri 2023-06-30 (recovered +17.81% above SMA) | -29.85% on Fri 2022-09-30 | ref 46.21 OK
3 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK
4 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 34.17 | 36.35 | -6.01% | 1 | 31 days | Mon 2022-10-31 (recovered +4.97% above SMA) | -6.01% on Fri 2022-09-30 | ref 34.17 OK

## IBM — International Business Machines Corp.

- audit: month-end series: 220 calendar gaps > 45d (e.g. 1962-01-01 -> 1962-04-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 36/41 bars deviate > 0.5% (e.g. 2017-04-01 yahoo 147.07 vs daily month-end 153.24 (4.03%); 2018-01-01 yahoo 146.68 vs daily month-end 156.50 (6.27%); 2018-04-01 yahoo 133.56 vs daily month-end 138.59 (3.63%); 2018-07-01 yahoo 144.56 vs daily month-end 138.56 (4.33%); 2018-10-01 yahoo 108.67 vs daily month-end 110.35 (1.52%); 2019-01-01 yahoo 134.89 vs daily month-end 128.51 (4.97%))
- drift-guard: 340 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 10 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 148.98 | 151.30 | -1.54% | 17 | 518 days | Wed 2019-07-31 (recovered +5.31% above SMA) | -22.84% on Wed 2018-10-31 | ref 148.98 OK (sealed)
2 | Fri 2019-08-30 | 129.57 | 133.72 | -3.11% | 1 | 31 days | Mon 2019-09-30 (recovered +4.65% above SMA) | -3.11% on Fri 2019-08-30 | ref 129.57 OK (sealed)
3 | Thu 2019-10-31 | 127.85 | 131.79 | -2.99% | 3 | 92 days | Fri 2020-01-31 (recovered +5.31% above SMA) | -2.99% on Thu 2019-10-31 | ref 127.85 OK (sealed)
4 | Fri 2020-02-28 | 124.43 | 130.02 | -4.30% | 13 | 397 days | Wed 2021-03-31 (recovered +4.95% above SMA) | -17.40% on Tue 2020-03-31 | ref 124.43 OK (sealed)
5 | Fri 2021-10-29 | 119.60 | 122.37 | -2.26% | 2 | 63 days | Fri 2021-12-31 (recovered +8.14% above SMA) | -4.74% on Tue 2021-11-30 | ref 119.60 OK (sealed)
6 | Mon 2022-02-28 | 122.51 | 124.66 | -1.73% | 1 | 31 days | Thu 2022-03-31 (recovered +3.78% above SMA) | -1.73% on Mon 2022-02-28 | ref 122.51 OK
7 | Wed 2022-08-31 | 128.45 | 129.89 | -1.11% | 2 | 61 days | Mon 2022-10-31 (recovered +5.27% above SMA) | -8.71% on Fri 2022-09-30 | ref 128.45 OK
8 | Tue 2023-02-28 | 129.30 | 132.03 | -2.07% | 4 | 122 days | Fri 2023-06-30 (recovered +1.40% above SMA) | -3.84% on Fri 2023-04-28 | ref 129.30 OK
9 | Fri 2026-02-27 | 240.21 | 252.98 | -5.05% | 3 | 91 days | Fri 2026-05-29 (recovered +14.20% above SMA) | -10.10% on Thu 2026-04-30 | ref 240.21 OK
10 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 119 days so far | ONGOING as of Fri 2026-11-27 | -16.45% on Wed 2026-09-30 | ref 223.65 OK

### 50-month SMA episode ledger 2018-01-01 to date: 5 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 148.98 | 152.09 | -2.05% | 38 | 1157 days | Fri 2021-04-30 (recovered +3.13% above SMA) | -30.21% on Mon 2018-12-31 | ref 148.98 OK (sealed)
2 | Fri 2021-10-29 | 119.60 | 129.74 | -7.82% | 2 | 63 days | Fri 2021-12-31 (recovered +3.58% above SMA) | -9.44% on Tue 2021-11-30 | ref 119.60 OK (sealed)
3 | Mon 2022-02-28 | 122.51 | 128.28 | -4.50% | 1 | 31 days | Thu 2022-03-31 (recovered +1.77% above SMA) | -4.50% on Mon 2022-02-28 | ref 122.51 OK
4 | Fri 2022-09-30 | 118.81 | 126.73 | -6.25% | 1 | 31 days | Mon 2022-10-31 (recovered +9.15% above SMA) | -6.25% on Fri 2022-09-30 | ref 118.81 OK
5 | Fri 2023-04-28 | 126.41 | 128.06 | -1.29% | 1 | 33 days | Wed 2023-05-31 (recovered +0.51% above SMA) | -1.29% on Fri 2023-04-28 | ref 126.41 OK

## LRCX — Lam Research Corp.

- audit: month-end series: 130 calendar gaps > 45d (e.g. 1984-05-01 -> 1984-08-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/41 bars deviate > 0.5% (e.g. 2016-11-01 yahoo 11.49 vs daily month-end 10.60 (8.34%); 2017-02-01 yahoo 14.48 vs daily month-end 11.85 (22.20%); 2017-05-01 yahoo 15.95 vs daily month-end 15.52 (2.76%); 2017-08-01 yahoo 20.86 vs daily month-end 16.60 (25.66%); 2018-02-01 yahoo 18.51 vs daily month-end 19.19 (3.54%); 2018-05-01 yahoo 19.06 vs daily month-end 19.82 (3.80%))
- drift-guard: 250 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-09-28 | 15.17 | 17.21 | -11.85% | 6 | 182 days | Fri 2019-03-29 (recovered +0.75% above SMA) | -21.85% on Mon 2018-12-31 | ref 15.17 OK (sealed)
2 | Fri 2019-05-31 | 17.46 | 17.92 | -2.58% | 1 | 28 days | Fri 2019-06-28 (recovered +5.41% above SMA) | -2.58% on Fri 2019-05-31 | ref 17.46 OK (sealed)
3 | Thu 2022-03-31 | 53.76 | 54.83 | -1.94% | 12 | 365 days | Fri 2023-03-31 (recovered +2.38% above SMA) | -35.01% on Fri 2022-09-30 | ref 53.76 OK
4 | Thu 2024-10-31 | 74.35 | 76.89 | -3.30% | 3 | 92 days | Fri 2025-01-31 (recovered +1.45% above SMA) | -8.48% on Tue 2024-12-31 | ref 74.35 OK
5 | Fri 2025-02-28 | 76.74 | 80.51 | -4.69% | 4 | 122 days | Mon 2025-06-30 (recovered +16.63% above SMA) | -11.11% on Wed 2025-04-30 | ref 76.74 OK
6 | Fri 2026-11-27 | 192.69 | 205.43 | -6.20% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -6.20% on Fri 2026-11-27 | ref 192.69 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 36.60 | 38.16 | -4.08% | 1 | 31 days | Mon 2022-10-31 (recovered +4.81% above SMA) | -4.08% on Fri 2022-09-30 | ref 36.60 OK

## MSFT — Microsoft Corp.

- audit: month-end series: 123 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 63.98 vs daily month-end 62.14 (2.96%); 2017-03-01 yahoo 69.84 vs daily month-end 65.86 (6.04%); 2017-06-01 yahoo 74.77 vs daily month-end 68.93 (8.47%); 2017-09-01 yahoo 84.17 vs daily month-end 74.49 (13.00%); 2017-12-01 yahoo 93.77 vs daily month-end 85.54 (9.62%); 2018-03-01 yahoo 98.84 vs daily month-end 91.27 (8.29%))
- drift-guard: 243 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 5 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
2 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
3 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
4 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
5 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2026-06-30 | 373.02 | 377.64 | -1.22% | 1 | 31 days | Fri 2026-07-31 (recovered +21.82% above SMA) | -1.22% on Tue 2026-06-30 | ref 373.02 OK

## MU — Micron Technology Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 23.44 vs daily month-end 21.92 (6.93%); 2017-03-01 yahoo 30.77 vs daily month-end 28.90 (6.47%); 2017-06-01 yahoo 31.97 vs daily month-end 29.86 (7.07%); 2017-09-01 yahoo 42.39 vs daily month-end 39.33 (7.78%); 2017-12-01 yahoo 48.81 vs daily month-end 41.12 (18.70%); 2018-03-01 yahoo 57.59 vs daily month-end 52.14 (10.45%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 37.72 | 41.67 | -9.48% | 9 | 273 days | Wed 2019-07-31 (recovered +2.15% above SMA) | -26.07% on Fri 2019-05-31 | ref 37.72 OK (sealed)
2 | Mon 2019-09-30 | 42.85 | 44.11 | -2.86% | 1 | 31 days | Thu 2019-10-31 (recovered +7.95% above SMA) | -2.86% on Mon 2019-09-30 | ref 42.85 OK (sealed)
3 | Tue 2020-03-31 | 42.06 | 43.45 | -3.20% | 1 | 30 days | Thu 2020-04-30 (recovered +10.81% above SMA) | -3.20% on Tue 2020-03-31 | ref 42.06 OK (sealed)
4 | Fri 2022-04-29 | 68.19 | 76.77 | -11.18% | 13 | 397 days | Wed 2023-05-31 (recovered +2.26% above SMA) | -34.00% on Fri 2022-09-30 | ref 68.19 OK
5 | Fri 2023-06-30 | 63.11 | 66.39 | -4.94% | 1 | 31 days | Mon 2023-07-31 (recovered +8.56% above SMA) | -4.94% on Fri 2023-06-30 | ref 63.11 OK
6 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK

### 50-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2022-06-30 | 55.28 | 58.79 | -5.96% | 1 | 29 days | Fri 2022-07-29 (recovered +5.08% above SMA) | -5.96% on Thu 2022-06-30 | ref 55.28 OK
2 | Wed 2022-08-31 | 56.53 | 58.95 | -4.11% | 5 | 153 days | Tue 2023-01-31 (recovered +0.74% above SMA) | -15.89% on Fri 2022-12-30 | ref 56.53 OK
3 | Tue 2023-02-28 | 57.82 | 60.38 | -4.24% | 2 | 59 days | Fri 2023-04-28 (recovered +5.00% above SMA) | -4.24% on Tue 2023-02-28 | ref 57.82 OK
4 | Wed 2025-04-30 | 76.95 | 80.09 | -3.91% | 1 | 30 days | Fri 2025-05-30 (recovered +17.77% above SMA) | -3.91% on Wed 2025-04-30 | ref 76.95 OK

## NVDA — NVIDIA Corp.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 333 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-11-30 | 4.09 | 5.15 | -20.65% | 11 | 335 days | Thu 2019-10-31 (recovered +2.31% above SMA) | -35.64% on Mon 2018-12-31 | ref 4.09 OK (sealed)
2 | Fri 2022-04-29 | 18.55 | 19.44 | -4.59% | 10 | 305 days | Tue 2023-02-28 (recovered +12.71% above SMA) | -39.68% on Fri 2022-09-30 | ref 18.55 OK
3 | Fri 2026-11-27 | 150.49 | 183.26 | -17.88% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -17.88% on Fri 2026-11-27 | ref 150.49 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 12.14 | 12.33 | -1.58% | 1 | 31 days | Mon 2022-10-31 (recovered +8.29% above SMA) | -1.58% on Fri 2022-09-30 | ref 12.14 OK

## ORCL — Oracle Corp.

- audit: month-end series: 123 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 36/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 42.59 vs daily month-end 38.45 (10.77%); 2017-03-01 yahoo 45.39 vs daily month-end 44.61 (1.75%); 2017-09-01 yahoo 49.06 vs daily month-end 48.35 (1.47%); 2017-12-01 yahoo 50.67 vs daily month-end 47.28 (7.17%); 2018-03-01 yahoo 46.72 vs daily month-end 45.75 (2.12%); 2018-06-01 yahoo 48.58 vs daily month-end 44.06 (10.26%))
- drift-guard: 243 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-06-29 | 44.06 | 46.34 | -4.92% | 1 | 32 days | Tue 2018-07-31 (recovered +2.07% above SMA) | -4.92% on Fri 2018-06-29 | ref 44.06 OK (sealed)
2 | Mon 2018-12-31 | 45.15 | 48.32 | -6.56% | 1 | 31 days | Thu 2019-01-31 (recovered +3.43% above SMA) | -6.56% on Mon 2018-12-31 | ref 45.15 OK (sealed)
3 | Fri 2020-02-28 | 49.46 | 51.92 | -4.74% | 2 | 62 days | Thu 2020-04-30 (recovered +1.52% above SMA) | -6.98% on Tue 2020-03-31 | ref 49.46 OK (sealed)
4 | Fri 2022-04-29 | 73.40 | 75.81 | -3.18% | 7 | 215 days | Wed 2022-11-30 (recovered +3.86% above SMA) | -22.33% on Fri 2022-09-30 | ref 73.40 OK
5 | Fri 2026-01-30 | 164.58 | 184.88 | -10.98% | 4 | 119 days | Fri 2026-05-29 (recovered +19.30% above SMA) | -21.44% on Fri 2026-02-27 | ref 164.58 OK
6 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 6 | 150 days so far | ONGOING as of Fri 2026-11-27 | -40.32% on Fri 2026-11-27 | ref 146.55 OK

### 50-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 61.07 | 63.70 | -4.13% | 1 | 31 days | Mon 2022-10-31 (recovered +21.44% above SMA) | -4.13% on Fri 2022-09-30 | ref 61.07 OK
2 | Fri 2026-07-31 | 129.87 | 140.33 | -7.45% | 1 | 31 days | Mon 2026-08-31 (recovered +5.08% above SMA) | -7.45% on Fri 2026-07-31 | ref 129.87 OK
3 | Wed 2026-09-30 | 137.30 | 143.11 | -4.06% | 3 | 58 days so far | ONGOING as of Fri 2026-11-27 | -26.20% on Fri 2026-11-27 | ref 137.30 OK

## PLTR — Palantir Technologies Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 248 extra bar(s) in already-seen months (e.g. 2020-10, 2020-11, 2020-12, 2021-01, 2021-02, 2021-03, 2021-04, 2021-05) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 41/75 bars deviate > 0.5% (e.g. 2020-09-28 yahoo 9.20 vs daily month-end 9.50 (3.16%); 2020-11-30 yahoo 23.85 vs daily month-end 27.11 (12.03%); 2021-03-29 yahoo 23.07 vs daily month-end 23.29 (0.94%); 2021-05-31 yahoo 24.03 vs daily month-end 22.95 (4.71%); 2021-06-28 yahoo 24.44 vs daily month-end 26.36 (7.28%); 2021-08-30 yahoo 26.64 vs daily month-end 26.34 (1.14%))
- drift-guard: 74 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No month-end close slid below the 50m SMA on or after 2018-01-01.

## SKHY — SKHY (as provided by user)

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 94 extra bar(s) in already-seen months (e.g. 2026-07, 2026-08, 2026-09, 2026-10, 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/5 bars deviate > 0.5%
- drift-guard: 4 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2026-07-10 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

No month-end close slid below the 20m SMA on or after 2018-01-01.

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s); 0 noise episode(s) excluded

Insufficient history for the 50m SMA (5 monthly bars; need 51+).

## TSM — Taiwan Semiconductor Manufacturing ADR

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 348 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 38.10 | 39.07 | -2.49% | 5 | 149 days | Fri 2019-03-29 (recovered +2.22% above SMA) | -6.57% on Mon 2018-12-31 | ref 38.10 OK (sealed)
2 | Fri 2019-05-31 | 38.35 | 40.45 | -5.20% | 2 | 61 days | Wed 2019-07-31 (recovered +5.40% above SMA) | -5.20% on Fri 2019-05-31 | ref 38.35 OK (sealed)
3 | Mon 2022-02-28 | 107.01 | 108.86 | -1.70% | 15 | 457 days | Wed 2023-05-31 (recovered +5.43% above SMA) | -40.73% on Mon 2022-10-31 | ref 107.01 OK
4 | Fri 2023-09-29 | 86.90 | 88.85 | -2.19% | 2 | 62 days | Thu 2023-11-30 (recovered +11.26% above SMA) | -2.19% on Fri 2023-09-29 | ref 86.90 OK

### 50-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 68.56 | 76.83 | -10.77% | 2 | 61 days | Wed 2022-11-30 (recovered +6.43% above SMA) | -20.26% on Mon 2022-10-31 | ref 68.56 OK
2 | Fri 2022-12-30 | 74.49 | 78.69 | -5.34% | 1 | 32 days | Tue 2023-01-31 (recovered +16.21% above SMA) | -5.34% on Fri 2022-12-30 | ref 74.49 OK
3 | Fri 2023-09-29 | 86.90 | 88.30 | -1.58% | 2 | 62 days | Thu 2023-11-30 (recovered +7.90% above SMA) | -3.21% on Tue 2023-10-31 | ref 86.90 OK

## TXN — Texas Instruments Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 38/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 76.62 vs daily month-end 72.97 (5.00%); 2017-03-01 yahoo 82.49 vs daily month-end 80.56 (2.40%); 2017-06-01 yahoo 82.82 vs daily month-end 76.93 (7.66%); 2017-09-01 yahoo 97.29 vs daily month-end 89.64 (8.53%); 2017-12-01 yahoo 108.35 vs daily month-end 104.44 (3.74%); 2018-03-01 yahoo 111.91 vs daily month-end 103.89 (7.72%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 20-month SMA episode ledger 2018-01-01 to date: 12 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
2 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
3 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
4 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
5 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
6 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
7 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
8 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
9 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
10 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
11 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
12 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK

### 50-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
2 | Wed 2024-01-31 | 160.12 | 163.32 | -1.96% | 1 | 29 days | Thu 2024-02-29 (recovered +1.97% above SMA) | -1.96% on Wed 2024-01-31 | ref 160.12 OK
3 | Wed 2025-04-30 | 160.05 | 179.30 | -10.74% | 1 | 30 days | Fri 2025-05-30 (recovered +2.05% above SMA) | -10.74% on Wed 2025-04-30 | ref 160.05 OK
4 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK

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

## Consolidated 20-month SMA episode ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AMD | 1 | Thu 2018-03-29 | 10.05 | 11.24 | -10.63% | 2 | 63 days | Thu 2018-05-31 (recovered +15.60% above SMA) | -10.63% on Thu 2018-03-29 | ref 10.05 OK (sealed)
AMAT | 2 | Fri 2018-08-31 | 43.02 | 47.21 | -8.87% | 10 | 301 days | Fri 2019-06-28 (recovered +0.32% above SMA) | -30.43% on Wed 2018-10-31 | ref 43.02 OK (sealed)
MU | 3 | Wed 2018-10-31 | 37.72 | 41.67 | -9.48% | 9 | 273 days | Wed 2019-07-31 (recovered +2.15% above SMA) | -26.07% on Fri 2019-05-31 | ref 37.72 OK (sealed)
TSM | 4 | Wed 2018-10-31 | 38.10 | 39.07 | -2.49% | 5 | 149 days | Fri 2019-03-29 (recovered +2.22% above SMA) | -6.57% on Mon 2018-12-31 | ref 38.10 OK (sealed)
TXN | 5 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
AAPL | 6 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
ANET | 7 | Mon 2018-12-31 | 13.17 | 14.24 | -7.49% | 2 | 59 days | Thu 2019-02-28 (recovered +19.90% above SMA) | -7.49% on Mon 2018-12-31 | ref 13.17 OK (sealed)
TXN | 8 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
AAPL | 9 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
ANET | 10 | Fri 2019-05-31 | 15.29 | 15.98 | -4.35% | 1 | 28 days | Fri 2019-06-28 (recovered +0.35% above SMA) | -4.35% on Fri 2019-05-31 | ref 15.29 OK (sealed)
TSM | 11 | Fri 2019-05-31 | 38.35 | 40.45 | -5.20% | 2 | 61 days | Wed 2019-07-31 (recovered +5.40% above SMA) | -5.20% on Fri 2019-05-31 | ref 38.35 OK (sealed)
ANET | 12 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
CSCO | 13 | Fri 2019-08-30 | 46.81 | 47.64 | -1.75% | 1 | 31 days | Mon 2019-09-30 (recovered +2.86% above SMA) | -1.75% on Fri 2019-08-30 | ref 46.81 OK (sealed)
MU | 14 | Mon 2019-09-30 | 42.85 | 44.11 | -2.86% | 1 | 31 days | Thu 2019-10-31 (recovered +7.95% above SMA) | -2.86% on Mon 2019-09-30 | ref 42.85 OK (sealed)
CSCO | 15 | Thu 2019-10-31 | 47.51 | 48.17 | -1.38% | 16 | 484 days | Fri 2021-02-26 (recovered +0.12% above SMA) | -23.27% on Fri 2020-10-30 | ref 47.51 OK (sealed)
DELL | 16 | Fri 2019-11-29 | 24.58 | 26.61 | -7.65% | 7 | 214 days | Tue 2020-06-30 (recovered +5.85% above SMA) | -24.52% on Tue 2020-03-31 | ref 24.58 OK (sealed)
MU | 17 | Tue 2020-03-31 | 42.06 | 43.45 | -3.20% | 1 | 30 days | Thu 2020-04-30 (recovered +10.81% above SMA) | -3.20% on Tue 2020-03-31 | ref 42.06 OK (sealed)
TXN | 18 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
ANET | 19 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
CRWD | 20 | Mon 2022-01-31 | 45.16 | 49.08 | -7.99% | 2 | 59 days | Thu 2022-03-31 (recovered +9.83% above SMA) | -7.99% on Mon 2022-01-31 | ref 45.16 OK
TSM | 21 | Mon 2022-02-28 | 107.01 | 108.86 | -1.70% | 15 | 457 days | Wed 2023-05-31 (recovered +5.43% above SMA) | -40.73% on Mon 2022-10-31 | ref 107.01 OK
TXN | 22 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
AMAT | 23 | Fri 2022-04-29 | 110.35 | 120.43 | -8.37% | 11 | 336 days | Fri 2023-03-31 (recovered +4.29% above SMA) | -34.84% on Fri 2022-09-30 | ref 110.35 OK
AMD | 24 | Fri 2022-04-29 | 85.52 | 101.03 | -15.36% | 11 | 336 days | Fri 2023-03-31 (recovered +0.84% above SMA) | -39.64% on Mon 2022-10-31 | ref 85.52 OK
CRWD | 25 | Fri 2022-04-29 | 49.69 | 52.60 | -5.54% | 15 | 458 days | Mon 2023-07-31 (recovered +0.95% above SMA) | -47.39% on Fri 2022-12-30 | ref 49.69 OK
CSCO | 26 | Fri 2022-04-29 | 48.98 | 51.01 | -3.98% | 11 | 336 days | Fri 2023-03-31 (recovered +3.14% above SMA) | -22.36% on Fri 2022-09-30 | ref 48.98 OK
MU | 27 | Fri 2022-04-29 | 68.19 | 76.77 | -11.18% | 13 | 397 days | Wed 2023-05-31 (recovered +2.26% above SMA) | -34.00% on Fri 2022-09-30 | ref 68.19 OK
TXN | 28 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 29 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
AAPL | 30 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
ANET | 31 | Thu 2022-06-30 | 23.43 | 24.48 | -4.25% | 1 | 29 days | Fri 2022-07-29 (recovered +16.22% above SMA) | -4.25% on Thu 2022-06-30 | ref 23.43 OK
DELL | 32 | Thu 2022-06-30 | 46.21 | 48.29 | -4.31% | 12 | 365 days | Fri 2023-06-30 (recovered +17.81% above SMA) | -29.85% on Fri 2022-09-30 | ref 46.21 OK
MSFT | 33 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 34 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
AAPL | 35 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 36 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
AMAT | 37 | Fri 2023-04-28 | 113.03 | 116.67 | -3.12% | 1 | 33 days | Wed 2023-05-31 (recovered +14.03% above SMA) | -3.12% on Fri 2023-04-28 | ref 113.03 OK
AMD | 38 | Fri 2023-04-28 | 89.37 | 96.12 | -7.02% | 1 | 33 days | Wed 2023-05-31 (recovered +22.01% above SMA) | -7.02% on Fri 2023-04-28 | ref 89.37 OK
CSCO | 39 | Fri 2023-04-28 | 47.25 | 50.10 | -5.69% | 2 | 63 days | Fri 2023-06-30 (recovered +4.21% above SMA) | -5.69% on Fri 2023-04-28 | ref 47.25 OK
TXN | 40 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
MU | 41 | Fri 2023-06-30 | 63.11 | 66.39 | -4.94% | 1 | 31 days | Mon 2023-07-31 (recovered +8.56% above SMA) | -4.94% on Fri 2023-06-30 | ref 63.11 OK
TXN | 42 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
TSM | 43 | Fri 2023-09-29 | 86.90 | 88.85 | -2.19% | 2 | 62 days | Thu 2023-11-30 (recovered +11.26% above SMA) | -2.19% on Fri 2023-09-29 | ref 86.90 OK
TXN | 44 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 45 | Thu 2024-02-29 | 48.37 | 49.18 | -1.65% | 1 | 28 days | Thu 2024-03-28 (recovered +1.01% above SMA) | -1.65% on Thu 2024-02-29 | ref 48.37 OK
CSCO | 46 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK
AMD | 47 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK
AMAT | 48 | Tue 2024-12-31 | 162.63 | 175.86 | -7.52% | 1 | 31 days | Fri 2025-01-31 (recovered +1.20% above SMA) | -7.52% on Tue 2024-12-31 | ref 162.63 OK
MU | 49 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK
AMAT | 50 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
DELL | 51 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK
MSFT | 52 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 53 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 54 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
AMAT | 55 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK
TXN | 56 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 57 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 58 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 59 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
CRWD | 60 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
MSFT | 61 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
PLTR | 62 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
AMAT | 63 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK

Consolidated: 63 verified alerts across 12 of 18 stocks (6 removed — failed the 20m > 50m > 200m rule, see removal section), 6 noise episode(s) excluded (noise table unfiltered, informational).

## Consolidated 20-month SMA episode ledger (2024-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 2 | Thu 2024-02-29 | 48.37 | 49.18 | -1.65% | 1 | 28 days | Thu 2024-03-28 (recovered +1.01% above SMA) | -1.65% on Thu 2024-02-29 | ref 48.37 OK
CSCO | 3 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK
AMD | 4 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK
AMAT | 5 | Tue 2024-12-31 | 162.63 | 175.86 | -7.52% | 1 | 31 days | Fri 2025-01-31 (recovered +1.20% above SMA) | -7.52% on Tue 2024-12-31 | ref 162.63 OK
MU | 6 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK
AMAT | 7 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
DELL | 8 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK
MSFT | 9 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 10 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 11 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
AMAT | 12 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK
TXN | 13 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 14 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 15 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 16 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
CRWD | 17 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
MSFT | 18 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
PLTR | 19 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
AMAT | 20 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK

## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery of all 9 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2026-11-29 (full window, as required). The joint 50m recovery of all 9 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-29. Tickers whose PRICE is below the 20m/50m/200m stack are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AMD | 1 | Thu 2018-03-29 | 10.05 | 11.24 | -10.63% | 2 | 63 days | Thu 2018-05-31 (recovered +15.60% above SMA) | -10.63% on Thu 2018-03-29 | ref 10.05 OK (sealed)
AMAT | 2 | Fri 2018-08-31 | 43.02 | 47.21 | -8.87% | 10 | 301 days | Fri 2019-06-28 (recovered +0.32% above SMA) | -30.43% on Wed 2018-10-31 | ref 43.02 OK (sealed)
MU | 3 | Wed 2018-10-31 | 37.72 | 41.67 | -9.48% | 9 | 273 days | Wed 2019-07-31 (recovered +2.15% above SMA) | -26.07% on Fri 2019-05-31 | ref 37.72 OK (sealed)
TSM | 4 | Wed 2018-10-31 | 38.10 | 39.07 | -2.49% | 5 | 149 days | Fri 2019-03-29 (recovered +2.22% above SMA) | -6.57% on Mon 2018-12-31 | ref 38.10 OK (sealed)
TXN | 5 | Wed 2018-10-31 | 92.83 | 97.04 | -4.34% | 1 | 30 days | Fri 2018-11-30 (recovered +1.89% above SMA) | -4.34% on Wed 2018-10-31 | ref 92.83 OK (sealed)
AAPL | 6 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
ANET | 7 | Mon 2018-12-31 | 13.17 | 14.24 | -7.49% | 2 | 59 days | Thu 2019-02-28 (recovered +19.90% above SMA) | -7.49% on Mon 2018-12-31 | ref 13.17 OK (sealed)
TXN | 8 | Mon 2018-12-31 | 94.50 | 98.77 | -4.32% | 1 | 31 days | Thu 2019-01-31 (recovered +1.01% above SMA) | -4.32% on Mon 2018-12-31 | ref 94.50 OK (sealed)
AAPL | 9 | Fri 2019-05-31 | 43.77 | 45.81 | -4.46% | 1 | 28 days | Fri 2019-06-28 (recovered +7.17% above SMA) | -4.46% on Fri 2019-05-31 | ref 43.77 OK (sealed)
ANET | 10 | Fri 2019-05-31 | 15.29 | 15.98 | -4.35% | 1 | 28 days | Fri 2019-06-28 (recovered +0.35% above SMA) | -4.35% on Fri 2019-05-31 | ref 15.29 OK (sealed)
TSM | 11 | Fri 2019-05-31 | 38.35 | 40.45 | -5.20% | 2 | 61 days | Wed 2019-07-31 (recovered +5.40% above SMA) | -5.20% on Fri 2019-05-31 | ref 38.35 OK (sealed)
ANET | 12 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
CSCO | 13 | Fri 2019-08-30 | 46.81 | 47.64 | -1.75% | 1 | 31 days | Mon 2019-09-30 (recovered +2.86% above SMA) | -1.75% on Fri 2019-08-30 | ref 46.81 OK (sealed)
MU | 14 | Mon 2019-09-30 | 42.85 | 44.11 | -2.86% | 1 | 31 days | Thu 2019-10-31 (recovered +7.95% above SMA) | -2.86% on Mon 2019-09-30 | ref 42.85 OK (sealed)
CSCO | 15 | Thu 2019-10-31 | 47.51 | 48.17 | -1.38% | 16 | 484 days | Fri 2021-02-26 (recovered +0.12% above SMA) | -23.27% on Fri 2020-10-30 | ref 47.51 OK (sealed)
DELL | 16 | Fri 2019-11-29 | 24.58 | 26.61 | -7.65% | 7 | 214 days | Tue 2020-06-30 (recovered +5.85% above SMA) | -24.52% on Tue 2020-03-31 | ref 24.58 OK (sealed)
MU | 17 | Tue 2020-03-31 | 42.06 | 43.45 | -3.20% | 1 | 30 days | Thu 2020-04-30 (recovered +10.81% above SMA) | -3.20% on Tue 2020-03-31 | ref 42.06 OK (sealed)
TXN | 18 | Tue 2020-03-31 | 99.93 | 111.78 | -10.60% | 1 | 30 days | Thu 2020-04-30 (recovered +3.67% above SMA) | -10.60% on Tue 2020-03-31 | ref 99.93 OK (sealed)
ANET | 19 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
CRWD | 20 | Mon 2022-01-31 | 45.16 | 49.08 | -7.99% | 2 | 59 days | Thu 2022-03-31 (recovered +9.83% above SMA) | -7.99% on Mon 2022-01-31 | ref 45.16 OK
TSM | 21 | Mon 2022-02-28 | 107.01 | 108.86 | -1.70% | 15 | 457 days | Wed 2023-05-31 (recovered +5.43% above SMA) | -40.73% on Mon 2022-10-31 | ref 107.01 OK
TXN | 22 | Mon 2022-02-28 | 169.99 | 173.18 | -1.84% | 1 | 31 days | Thu 2022-03-31 (recovered +4.26% above SMA) | -1.84% on Mon 2022-02-28 | ref 169.99 OK
AMAT | 23 | Fri 2022-04-29 | 110.35 | 120.43 | -8.37% | 11 | 336 days | Fri 2023-03-31 (recovered +4.29% above SMA) | -34.84% on Fri 2022-09-30 | ref 110.35 OK
AMD | 24 | Fri 2022-04-29 | 85.52 | 101.03 | -15.36% | 11 | 336 days | Fri 2023-03-31 (recovered +0.84% above SMA) | -39.64% on Mon 2022-10-31 | ref 85.52 OK
CRWD | 25 | Fri 2022-04-29 | 49.69 | 52.60 | -5.54% | 15 | 458 days | Mon 2023-07-31 (recovered +0.95% above SMA) | -47.39% on Fri 2022-12-30 | ref 49.69 OK
CSCO | 26 | Fri 2022-04-29 | 48.98 | 51.01 | -3.98% | 11 | 336 days | Fri 2023-03-31 (recovered +3.14% above SMA) | -22.36% on Fri 2022-09-30 | ref 48.98 OK
MU | 27 | Fri 2022-04-29 | 68.19 | 76.77 | -11.18% | 13 | 397 days | Wed 2023-05-31 (recovered +2.26% above SMA) | -34.00% on Fri 2022-09-30 | ref 68.19 OK
TXN | 28 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 29 | Tue 2022-05-31 | 271.87 | 272.33 | -0.17% | 2 | 59 days | Fri 2022-07-29 (recovered +0.85% above SMA) | -6.62% on Thu 2022-06-30 | ref 271.87 OK
AAPL | 30 | Thu 2022-06-30 | 136.72 | 145.49 | -6.03% | 1 | 29 days | Fri 2022-07-29 (recovered +10.06% above SMA) | -6.03% on Thu 2022-06-30 | ref 136.72 OK
ANET | 31 | Thu 2022-06-30 | 23.43 | 24.48 | -4.25% | 1 | 29 days | Fri 2022-07-29 (recovered +16.22% above SMA) | -4.25% on Thu 2022-06-30 | ref 23.43 OK
DELL | 32 | Thu 2022-06-30 | 46.21 | 48.29 | -4.31% | 12 | 365 days | Fri 2023-06-30 (recovered +17.81% above SMA) | -29.85% on Fri 2022-09-30 | ref 46.21 OK
MSFT | 33 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 34 | Fri 2022-09-30 | 138.20 | 149.20 | -7.37% | 1 | 31 days | Mon 2022-10-31 (recovered +1.68% above SMA) | -7.37% on Fri 2022-09-30 | ref 138.20 OK
AAPL | 35 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 36 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
AMAT | 37 | Fri 2023-04-28 | 113.03 | 116.67 | -3.12% | 1 | 33 days | Wed 2023-05-31 (recovered +14.03% above SMA) | -3.12% on Fri 2023-04-28 | ref 113.03 OK
AMD | 38 | Fri 2023-04-28 | 89.37 | 96.12 | -7.02% | 1 | 33 days | Wed 2023-05-31 (recovered +22.01% above SMA) | -7.02% on Fri 2023-04-28 | ref 89.37 OK
CSCO | 39 | Fri 2023-04-28 | 47.25 | 50.10 | -5.69% | 2 | 63 days | Fri 2023-06-30 (recovered +4.21% above SMA) | -5.69% on Fri 2023-04-28 | ref 47.25 OK
TXN | 40 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
MU | 41 | Fri 2023-06-30 | 63.11 | 66.39 | -4.94% | 1 | 31 days | Mon 2023-07-31 (recovered +8.56% above SMA) | -4.94% on Fri 2023-06-30 | ref 63.11 OK
TXN | 42 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
TSM | 43 | Fri 2023-09-29 | 86.90 | 88.85 | -2.19% | 2 | 62 days | Thu 2023-11-30 (recovered +11.26% above SMA) | -2.19% on Fri 2023-09-29 | ref 86.90 OK
TXN | 44 | Wed 2024-01-31 | 160.12 | 167.35 | -4.32% | 2 | 57 days | Thu 2024-03-28 (recovered +3.82% above SMA) | -4.32% on Wed 2024-01-31 | ref 160.12 OK
CSCO | 45 | Thu 2024-02-29 | 48.37 | 49.18 | -1.65% | 1 | 28 days | Thu 2024-03-28 (recovered +1.01% above SMA) | -1.65% on Thu 2024-02-29 | ref 48.37 OK
CSCO | 46 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK
AMD | 47 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK
AMAT | 48 | Tue 2024-12-31 | 162.63 | 175.86 | -7.52% | 1 | 31 days | Fri 2025-01-31 (recovered +1.20% above SMA) | -7.52% on Tue 2024-12-31 | ref 162.63 OK
MU | 49 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK
AMAT | 50 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
DELL | 51 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK
MSFT | 52 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 53 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 54 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
AMAT | 55 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK
TXN | 56 | Thu 2025-07-31 | 181.06 | 187.32 | -3.34% | 1 | 29 days | Fri 2025-08-29 (recovered +7.18% above SMA) | -3.34% on Thu 2025-07-31 | ref 181.06 OK
TXN | 57 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 58 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 59 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
CRWD | 60 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
MSFT | 61 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
PLTR | 62 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
AMAT | 63 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK

Full-window consolidated: 63 verified alerts (2018-01-01 → 2026-11-29), of which 7 began after the joint 50m recovery anchor Fri 2025-08-29 (broken out below); 6 tickers removed by the 20m > 50m > 200m rule gate.

### Of which began after the joint 50m recovery anchor (Fri 2025-08-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
DELL | 2 | Fri 2026-01-30 | 114.44 | 120.38 | -4.93% | 1 | 28 days | Fri 2026-02-27 (recovered +22.50% above SMA) | -4.93% on Fri 2026-01-30 | ref 114.44 OK
MSFT | 3 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK
CRWD | 4 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK
MSFT | 5 | Tue 2026-06-30 | 373.02 | 443.06 | -15.81% | 1 | 31 days | Fri 2026-07-31 (recovered +4.40% above SMA) | -15.81% on Tue 2026-06-30 | ref 373.02 OK
PLTR | 6 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK
AMAT | 7 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK

Post-anchor: 7 verified alerts, 0 noise episode(s) excluded after Fri 2025-08-29.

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

## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AMAT | 1 | Fri 2026-11-27 | 322.04 | 328.60 | -2.00% | 1 | 0 days so far | ONGOING as of Fri 2026-11-27 | -2.00% on Fri 2026-11-27 | ref 322.04 OK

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

