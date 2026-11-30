# 20-month SMA episode ledger — attached stocks

Window: 2018-01-01 to 2026-11-30. Format identical to the 50-month ETF ledger. Crossing = month-end close falls below its 20-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends, AND calendar span >= 60 days. Current status uses completed months only (verified TradingView convention).
Month-end closes are derived from the Yahoo daily series (validated source); Yahoo monthly bars are used only for pre-daily history and are autopsied against the daily-derived month-ends in the overlap.

## AAPL — Apple Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 34.25 vs daily month-end 28.95 (18.28%); 2017-03-01 yahoo 38.19 vs daily month-end 35.92 (6.33%); 2017-06-01 yahoo 41.00 vs daily month-end 36.01 (13.87%); 2017-09-01 yahoo 42.96 vs daily month-end 38.53 (11.50%); 2017-12-01 yahoo 44.53 vs daily month-end 42.31 (5.25%); 2018-03-01 yahoo 46.72 vs daily month-end 41.94 (11.38%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
2 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
3 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## AMAT — Applied Materials Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 36.22 vs daily month-end 32.27 (12.24%); 2017-03-01 yahoo 45.88 vs daily month-end 38.90 (17.94%); 2017-06-01 yahoo 45.12 vs daily month-end 41.31 (9.22%); 2017-09-01 yahoo 52.77 vs daily month-end 52.09 (1.31%); 2017-12-01 yahoo 57.59 vs daily month-end 51.12 (12.66%); 2018-03-01 yahoo 50.78 vs daily month-end 55.61 (8.69%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-08-31 | 43.02 | 47.21 | -8.87% | 10 | 301 days | Fri 2019-06-28 (recovered +0.32% above SMA) | -30.43% on Wed 2018-10-31 | ref 43.02 OK (sealed)
2 | Fri 2022-04-29 | 110.35 | 120.43 | -8.37% | 11 | 336 days | Fri 2023-03-31 (recovered +4.29% above SMA) | -34.84% on Fri 2022-09-30 | ref 110.35 OK
3 | Fri 2025-02-28 | 158.07 | 178.89 | -11.64% | 4 | 122 days | Mon 2025-06-30 (recovered +0.64% above SMA) | -18.73% on Mon 2025-03-31 | ref 158.07 OK
4 | Thu 2025-07-31 | 180.06 | 183.43 | -1.83% | 2 | 61 days | Tue 2025-09-30 (recovered +10.44% above SMA) | -12.33% on Fri 2025-08-29 | ref 180.06 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## AMD — Advanced Micro Devices Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 14.46 vs daily month-end 11.34 (27.51%); 2017-03-01 yahoo 11.19 vs daily month-end 14.55 (23.09%); 2017-06-01 yahoo 13.00 vs daily month-end 12.48 (4.17%); 2017-09-01 yahoo 10.89 vs daily month-end 12.75 (14.59%); 2017-12-01 yahoo 12.11 vs daily month-end 10.28 (17.80%); 2018-03-01 yahoo 13.73 vs daily month-end 10.05 (36.62%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2018-03-29 | 10.05 | 10.91 | -7.85% | 2 | 63 days | Thu 2018-05-31 (recovered +16.34% above SMA) | -7.85% on Thu 2018-03-29 | ref 10.05 OK (sealed)
2 | Fri 2022-04-29 | 85.52 | 101.03 | -15.36% | 11 | 336 days | Fri 2023-03-31 (recovered +0.84% above SMA) | -39.64% on Mon 2022-10-31 | ref 85.52 OK
3 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 63.36 | 67.79 | -6.53% | 2 | 61 days | Wed 2022-11-30 (recovered +11.82% above SMA) | -12.30% on Mon 2022-10-31 | ref 63.36 OK
2 | Fri 2025-02-28 | 99.86 | 113.38 | -11.92% | 4 | 122 days | Mon 2025-06-30 (recovered +22.51% above SMA) | -14.59% on Wed 2025-04-30 | ref 99.86 OK

## ANET — Arista Networks Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 149 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
2 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2020-09-30 | 12.93 | 13.08 | -1.15% | 2 | 61 days | Mon 2020-11-30 (recovered +25.54% above SMA) | -1.42% on Fri 2020-10-30 | ref 12.93 OK (sealed)

## AVGO — Broadcom Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 207 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 22.35 | 24.09 | -7.22% | 2 | 61 days | Mon 2018-12-31 (recovered +4.44% above SMA) | -7.22% on Wed 2018-10-31 | ref 22.35 OK (sealed)
2 | Fri 2020-02-28 | 27.26 | 27.28 | -0.07% | 3 | 91 days | Fri 2020-05-29 (recovered +4.61% above SMA) | -13.34% on Tue 2020-03-31 | ref 27.26 OK (sealed)
3 | Wed 2022-08-31 | 49.91 | 52.33 | -4.62% | 3 | 91 days | Wed 2022-11-30 (recovered +4.49% above SMA) | -15.10% on Fri 2022-09-30 | ref 49.91 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## CRWD — CrowdStrike Holdings Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 301 extra bar(s) in already-seen months (e.g. 2019-06, 2019-07, 2019-08, 2019-09, 2019-10, 2019-11, 2019-12, 2020-01) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 46/90 bars deviate > 0.5% (e.g. 2019-07-29 yahoo 22.00 vs daily month-end 22.27 (1.19%); 2019-09-30 yahoo 15.96 vs daily month-end 14.58 (9.48%); 2019-10-28 yahoo 12.12 vs daily month-end 12.48 (2.83%); 2019-12-30 yahoo 12.69 vs daily month-end 12.47 (1.76%); 2020-03-30 yahoo 14.45 vs daily month-end 13.92 (3.84%); 2020-04-27 yahoo 17.30 vs daily month-end 16.92 (2.29%))
- drift-guard: 89 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 49.69 | 52.60 | -5.54% | 15 | 458 days | Mon 2023-07-31 (recovered +0.95% above SMA) | -47.39% on Fri 2022-12-30 | ref 49.69 OK
2 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## CSCO — Cisco Systems Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 441 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2019-10-31 | 47.51 | 48.17 | -1.38% | 16 | 484 days | Fri 2021-02-26 (recovered +0.12% above SMA) | -23.27% on Fri 2020-10-30 | ref 47.51 OK (sealed)
2 | Fri 2022-04-29 | 48.98 | 51.01 | -3.98% | 11 | 336 days | Fri 2023-03-31 (recovered +3.14% above SMA) | -22.36% on Fri 2022-09-30 | ref 48.98 OK
3 | Fri 2023-04-28 | 47.25 | 50.10 | -5.69% | 2 | 63 days | Fri 2023-06-30 (recovered +4.21% above SMA) | -5.69% on Fri 2023-04-28 | ref 47.25 OK
4 | Tue 2024-04-30 | 46.98 | 49.52 | -5.13% | 4 | 122 days | Fri 2024-08-30 (recovered +1.01% above SMA) | -6.71% on Fri 2024-05-31 | ref 46.98 OK

### 50-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2020-09-30 | 39.39 | 41.81 | -5.78% | 2 | 61 days | Mon 2020-11-30 (recovered +2.13% above SMA) | -14.31% on Fri 2020-10-30 | ref 39.39 OK (sealed)
2 | Tue 2022-05-31 | 45.05 | 48.61 | -7.32% | 6 | 183 days | Wed 2022-11-30 (recovered +2.32% above SMA) | -17.73% on Fri 2022-09-30 | ref 45.05 OK
3 | Tue 2024-04-30 | 46.98 | 49.08 | -4.27% | 4 | 122 days | Fri 2024-08-30 (recovered +2.28% above SMA) | -5.53% on Fri 2024-05-31 | ref 46.98 OK

## DELL — Dell Technologies Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 123 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2019-11-29 | 24.58 | 26.61 | -7.65% | 7 | 214 days | Tue 2020-06-30 (recovered +5.85% above SMA) | -24.52% on Tue 2020-03-31 | ref 24.58 OK (sealed)
2 | Thu 2022-06-30 | 46.21 | 48.29 | -4.31% | 12 | 365 days | Fri 2023-06-30 (recovered +17.81% above SMA) | -29.85% on Fri 2022-09-30 | ref 46.21 OK
3 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## IBM — International Business Machines Corp.

- audit: month-end series: 220 calendar gaps > 45d (e.g. 1962-01-01 -> 1962-04-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 36/41 bars deviate > 0.5% (e.g. 2017-04-01 yahoo 147.07 vs daily month-end 153.24 (4.03%); 2018-01-01 yahoo 146.68 vs daily month-end 156.50 (6.27%); 2018-04-01 yahoo 133.56 vs daily month-end 138.59 (3.63%); 2018-07-01 yahoo 144.56 vs daily month-end 138.56 (4.33%); 2018-10-01 yahoo 108.67 vs daily month-end 110.35 (1.52%); 2019-01-01 yahoo 134.89 vs daily month-end 128.51 (4.97%))
- drift-guard: 340 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 8 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 148.98 | 150.13 | -0.77% | 17 | 518 days | Wed 2019-07-31 (recovered +5.31% above SMA) | -22.84% on Wed 2018-10-31 | ref 148.98 OK (sealed)
2 | Thu 2019-10-31 | 127.85 | 131.79 | -2.99% | 3 | 92 days | Fri 2020-01-31 (recovered +5.31% above SMA) | -2.99% on Thu 2019-10-31 | ref 127.85 OK (sealed)
3 | Fri 2020-02-28 | 124.43 | 130.02 | -4.30% | 13 | 397 days | Wed 2021-03-31 (recovered +4.95% above SMA) | -17.40% on Tue 2020-03-31 | ref 124.43 OK (sealed)
4 | Fri 2021-10-29 | 119.60 | 122.37 | -2.26% | 2 | 63 days | Fri 2021-12-31 (recovered +8.14% above SMA) | -4.74% on Tue 2021-11-30 | ref 119.60 OK (sealed)
5 | Wed 2022-08-31 | 128.45 | 129.89 | -1.11% | 2 | 61 days | Mon 2022-10-31 (recovered +5.27% above SMA) | -8.71% on Fri 2022-09-30 | ref 128.45 OK
6 | Tue 2023-02-28 | 129.30 | 132.03 | -2.07% | 4 | 122 days | Fri 2023-06-30 (recovered +1.40% above SMA) | -3.84% on Fri 2023-04-28 | ref 129.30 OK
7 | Fri 2026-02-27 | 240.21 | 252.98 | -5.05% | 3 | 91 days | Fri 2026-05-29 (recovered +14.20% above SMA) | -10.10% on Thu 2026-04-30 | ref 240.21 OK
8 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 122 days so far | ONGOING as of Mon 2026-11-30 | -16.45% on Wed 2026-09-30 | ref 223.65 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 148.98 | 151.26 | -1.51% | 38 | 1157 days | Fri 2021-04-30 (recovered +3.13% above SMA) | -30.08% on Mon 2018-12-31 | ref 148.98 OK (sealed)
2 | Fri 2021-10-29 | 119.60 | 129.74 | -7.82% | 2 | 63 days | Fri 2021-12-31 (recovered +3.58% above SMA) | -9.44% on Tue 2021-11-30 | ref 119.60 OK (sealed)

## LRCX — Lam Research Corp.

- audit: month-end series: 131 calendar gaps > 45d (e.g. 1984-05-01 -> 1984-08-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 38/40 bars deviate > 0.5% (e.g. 2017-02-01 yahoo 14.48 vs daily month-end 11.85 (22.20%); 2017-05-01 yahoo 15.95 vs daily month-end 15.52 (2.76%); 2017-08-01 yahoo 20.86 vs daily month-end 16.60 (25.66%); 2018-02-01 yahoo 18.51 vs daily month-end 19.19 (3.54%); 2018-05-01 yahoo 19.06 vs daily month-end 19.82 (3.80%); 2018-08-01 yahoo 14.17 vs daily month-end 17.31 (18.12%))
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-09-28 | 15.17 | 17.21 | -11.85% | 6 | 182 days | Fri 2019-03-29 (recovered +0.75% above SMA) | -21.85% on Mon 2018-12-31 | ref 15.17 OK (sealed)
2 | Thu 2022-03-31 | 53.76 | 54.83 | -1.94% | 12 | 365 days | Fri 2023-03-31 (recovered +2.38% above SMA) | -35.01% on Fri 2022-09-30 | ref 53.76 OK
3 | Thu 2024-10-31 | 74.35 | 76.89 | -3.30% | 3 | 92 days | Fri 2025-01-31 (recovered +1.45% above SMA) | -8.48% on Tue 2024-12-31 | ref 74.35 OK
4 | Fri 2025-02-28 | 76.74 | 80.51 | -4.69% | 4 | 122 days | Mon 2025-06-30 (recovered +16.63% above SMA) | -11.11% on Wed 2025-04-30 | ref 76.74 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## MSFT — Microsoft Corp.

- audit: month-end series: 123 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 40/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 63.98 vs daily month-end 62.14 (2.96%); 2017-03-01 yahoo 69.84 vs daily month-end 65.86 (6.04%); 2017-06-01 yahoo 74.77 vs daily month-end 68.93 (8.47%); 2017-09-01 yahoo 84.17 vs daily month-end 74.49 (13.00%); 2017-12-01 yahoo 93.77 vs daily month-end 85.54 (9.62%); 2018-03-01 yahoo 98.84 vs daily month-end 91.27 (8.29%))
- drift-guard: 243 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
2 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
3 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## MU — Micron Technology Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 23.44 vs daily month-end 21.92 (6.93%); 2017-03-01 yahoo 30.77 vs daily month-end 28.90 (6.47%); 2017-06-01 yahoo 31.97 vs daily month-end 29.86 (7.07%); 2017-09-01 yahoo 42.39 vs daily month-end 39.33 (7.78%); 2017-12-01 yahoo 48.81 vs daily month-end 41.12 (18.70%); 2018-03-01 yahoo 57.59 vs daily month-end 52.14 (10.45%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 37.72 | 41.67 | -9.48% | 9 | 273 days | Wed 2019-07-31 (recovered +2.15% above SMA) | -26.07% on Fri 2019-05-31 | ref 37.72 OK (sealed)
2 | Fri 2022-04-29 | 68.19 | 76.77 | -11.18% | 13 | 397 days | Wed 2023-05-31 (recovered +2.26% above SMA) | -34.00% on Fri 2022-09-30 | ref 68.19 OK
3 | Tue 2024-12-31 | 84.16 | 91.21 | -7.73% | 6 | 181 days | Mon 2025-06-30 (recovered +24.30% above SMA) | -19.01% on Wed 2025-04-30 | ref 84.16 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2022-08-31 | 56.53 | 58.95 | -4.11% | 5 | 153 days | Tue 2023-01-31 (recovered +0.74% above SMA) | -15.89% on Fri 2022-12-30 | ref 56.53 OK

## NVDA — NVIDIA Corp.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-11-30 | 4.09 | 5.15 | -20.65% | 11 | 335 days | Thu 2019-10-31 (recovered +2.31% above SMA) | -35.64% on Mon 2018-12-31 | ref 4.09 OK (sealed)
2 | Fri 2022-04-29 | 18.55 | 19.44 | -4.59% | 10 | 305 days | Tue 2023-02-28 (recovered +12.71% above SMA) | -39.68% on Fri 2022-09-30 | ref 18.55 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## ORCL — Oracle Corp.

- audit: month-end series: 123 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 36/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 42.59 vs daily month-end 38.45 (10.77%); 2017-03-01 yahoo 45.39 vs daily month-end 44.61 (1.75%); 2017-09-01 yahoo 49.06 vs daily month-end 48.35 (1.47%); 2017-12-01 yahoo 50.67 vs daily month-end 47.28 (7.17%); 2018-03-01 yahoo 46.72 vs daily month-end 45.75 (2.12%); 2018-06-01 yahoo 48.58 vs daily month-end 44.06 (10.26%))
- drift-guard: 243 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-02-28 | 49.46 | 51.92 | -4.74% | 2 | 62 days | Thu 2020-04-30 (recovered +1.52% above SMA) | -6.98% on Tue 2020-03-31 | ref 49.46 OK (sealed)
2 | Fri 2022-04-29 | 73.40 | 75.81 | -3.18% | 7 | 215 days | Wed 2022-11-30 (recovered +3.86% above SMA) | -22.33% on Fri 2022-09-30 | ref 73.40 OK
3 | Fri 2026-01-30 | 164.58 | 184.88 | -10.98% | 4 | 119 days | Fri 2026-05-29 (recovered +19.30% above SMA) | -21.44% on Fri 2026-02-27 | ref 164.58 OK
4 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 6 | 153 days so far | ONGOING as of Mon 2026-11-30 | -38.54% on Mon 2026-11-30 | ref 146.55 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2026-09-30 | 137.30 | 143.11 | -4.06% | 3 | 61 days so far | ONGOING as of Mon 2026-11-30 | -23.95% on Mon 2026-11-30 | ref 137.30 OK

## PLTR — Palantir Technologies Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 248 extra bar(s) in already-seen months (e.g. 2020-10, 2020-11, 2020-12, 2021-01, 2021-02, 2021-03, 2021-04, 2021-05) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 41/75 bars deviate > 0.5% (e.g. 2020-09-28 yahoo 9.20 vs daily month-end 9.50 (3.16%); 2020-11-30 yahoo 23.85 vs daily month-end 27.11 (12.03%); 2021-03-29 yahoo 23.07 vs daily month-end 23.29 (0.94%); 2021-05-31 yahoo 24.03 vs daily month-end 22.95 (4.71%); 2021-06-28 yahoo 24.44 vs daily month-end 26.36 (7.28%); 2021-08-30 yahoo 26.64 vs daily month-end 26.34 (1.14%))
- drift-guard: 74 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## SKHY — SKHY (as provided by user)

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 95 extra bar(s) in already-seen months (e.g. 2026-07, 2026-08, 2026-09, 2026-10, 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/5 bars deviate > 0.5%
- drift-guard: 4 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2026-07-10 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 20m SMA on or after 2018-01-01.

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

Insufficient history for the 50m SMA (5 monthly bars; need 51+).

## TSM — Taiwan Semiconductor Manufacturing ADR

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 349 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 38.10 | 39.07 | -2.49% | 5 | 149 days | Fri 2019-03-29 (recovered +2.22% above SMA) | -6.57% on Mon 2018-12-31 | ref 38.10 OK (sealed)
2 | Fri 2019-05-31 | 38.35 | 40.45 | -5.20% | 2 | 61 days | Wed 2019-07-31 (recovered +5.40% above SMA) | -5.20% on Fri 2019-05-31 | ref 38.35 OK (sealed)
3 | Mon 2022-02-28 | 107.01 | 108.86 | -1.70% | 15 | 457 days | Wed 2023-05-31 (recovered +5.43% above SMA) | -40.73% on Mon 2022-10-31 | ref 107.01 OK
4 | Fri 2023-09-29 | 86.90 | 88.85 | -2.19% | 2 | 62 days | Thu 2023-11-30 (recovered +11.26% above SMA) | -2.19% on Fri 2023-09-29 | ref 86.90 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 68.56 | 76.83 | -10.77% | 2 | 61 days | Wed 2022-11-30 (recovered +6.43% above SMA) | -20.26% on Mon 2022-10-31 | ref 68.56 OK
2 | Fri 2023-09-29 | 86.90 | 88.30 | -1.58% | 2 | 62 days | Thu 2023-11-30 (recovered +7.90% above SMA) | -3.21% on Tue 2023-10-31 | ref 86.90 OK

## TXN — Texas Instruments Inc.

- audit: month-end series: 128 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 38/41 bars deviate > 0.5% (e.g. 2016-12-01 yahoo 76.62 vs daily month-end 72.97 (5.00%); 2017-03-01 yahoo 82.49 vs daily month-end 80.56 (2.40%); 2017-06-01 yahoo 82.82 vs daily month-end 76.93 (7.66%); 2017-09-01 yahoo 97.29 vs daily month-end 89.64 (8.53%); 2017-12-01 yahoo 108.35 vs daily month-end 104.44 (3.74%); 2018-03-01 yahoo 111.91 vs daily month-end 103.89 (7.72%))
- drift-guard: 248 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
2 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
3 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
4 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
5 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
6 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2023-09-29 | 159.01 | 160.63 | -1.01% | 3 | 91 days | Fri 2023-12-29 (recovered +4.89% above SMA) | -11.79% on Tue 2023-10-31 | ref 159.01 OK
2 | Fri 2025-10-31 | 161.46 | 179.02 | -9.81% | 3 | 91 days | Fri 2026-01-30 (recovered +20.60% above SMA) | -9.81% on Fri 2025-10-31 | ref 161.46 OK

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Mon 2026-11-30 | 354.00 | 265.48 | 219.42 | 87.28 | above all 3 | +5.10% then +3.49% | PASS
AMAT | Mon 2026-11-30 | 331.63 | 319.75 | 221.83 | 87.29 | above all 3 | +11.56% then -23.72% | FAIL: last 2 monthly bars not both green (+11.56% then -23.72%)
AMD | Mon 2026-11-30 | 427.78 | 289.83 | 188.58 | 69.70 | above all 3 | +29.96% then -17.48% | FAIL: last 2 monthly bars not both green (+29.96% then -17.48%)
ANET | Mon 2026-11-30 | 182.13 | 141.11 | 93.88 | n/a | above 20m and 50m (no 200m yet) | +4.04% then -17.06% | FAIL: last 2 monthly bars not both green (+4.04% then -17.06%)
AVGO | Mon 2026-11-30 | 324.30 | 327.83 | 200.18 | 64.76 | below 20m | -5.17% then -7.15% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.17% then -7.15%)
CRWD | Mon 2026-11-30 | 235.24 | 144.29 | 92.67 | n/a | above 20m and 50m (no 200m yet) | +14.61% then -5.41% | FAIL: last 2 monthly bars not both green (+14.61% then -5.41%)
CSCO | Mon 2026-11-30 | 98.13 | 84.39 | 64.45 | 41.10 | above all 3 | -2.59% then -2.90% | FAIL: last 2 monthly bars not both green (-2.59% then -2.90%)
DELL | Mon 2026-11-30 | 328.40 | 227.31 | 139.59 | n/a | above 20m and 50m (no 200m yet) | +17.97% then -21.13% | FAIL: last 2 monthly bars not both green (+17.97% then -21.13%)
IBM | Mon 2026-11-30 | 245.24 | 263.49 | 206.84 | 143.23 | below 20m | -5.96% then +17.22% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-5.96% then +17.22%)
LRCX | Mon 2026-11-30 | 198.08 | 199.43 | 121.90 | 43.05 | below 20m | +8.96% then -27.21% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+8.96% then -27.21%)
MSFT | Mon 2026-11-30 | 487.20 | 460.55 | 396.36 | 169.98 | above all 3 | +1.11% then +1.76% | PASS
MU | Mon 2026-11-30 | 690.46 | 453.09 | 230.51 | 83.17 | above all 3 | +11.10% then -16.93% | FAIL: last 2 monthly bars not both green (+11.10% then -16.93%)
NVDA | Mon 2026-11-30 | 152.55 | 181.16 | 113.88 | 32.16 | below 20m | +3.44% then -10.39% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+3.44% then -10.39%)
ORCL | Mon 2026-11-30 | 110.44 | 181.15 | 144.24 | 65.08 | below 20m, 50m | -7.93% then -4.83% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.93% then -4.83%)
PLTR | Mon 2026-11-30 | 168.39 | 151.90 | 76.28 | n/a | above 20m and 50m (no 200m yet) | +0.36% then -1.57% | FAIL: last 2 monthly bars not both green (+0.36% then -1.57%)
SKHY | Mon 2026-11-30 | 127.46 | n/a | n/a | n/a | n/a (insufficient history) | +11.89% then -18.97% | FAIL: insufficient history (< 21 monthly bars)
TSM | Mon 2026-11-30 | 365.37 | 320.86 | 202.84 | 80.63 | above all 3 | +9.84% then -10.97% | FAIL: last 2 monthly bars not both green (+9.84% then -10.97%)
TXN | Mon 2026-11-30 | 284.44 | 221.25 | 195.57 | 106.93 | above all 3 | +7.35% then +7.41% | PASS

Passing (included in all consolidated tables): AAPL, MSFT, TXN.

## Consolidated 20-month SMA episode ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
TXN | 2 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 3 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 4 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 5 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
TXN | 6 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
TXN | 7 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
MSFT | 8 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 9 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 10 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 11 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 12 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

Consolidated: 12 verified alerts across 3 of 18 stocks (15 removed — failed the pass rule: price above the 20m > 50m > 200m stack + last 2 monthly bars green).

## Consolidated 20-month SMA episode ledger (2024-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
MSFT | 1 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 2 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 3 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 4 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 5 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2026-11-30 (full window, as required). The joint 50m recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-29. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
TXN | 2 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 3 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 4 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 5 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
TXN | 6 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
TXN | 7 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
MSFT | 8 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 9 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 10 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 11 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 12 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

Full-window consolidated: 12 verified alerts (2018-01-01 → 2026-11-30), of which 2 began after the joint 50m recovery anchor Fri 2025-08-29 (broken out below); 15 tickers removed by the pass rule gate.

### Of which began after the joint 50m recovery anchor (Fri 2025-08-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 2 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

Post-anchor: 2 verified alerts after Fri 2025-08-29.

Anchor derivation (50m episodes per ETF, clean daily-derived series):

- XLP: 50m episodes since 2018-01-01 = 4 (1 verified after de-noise); last verified recovery = Fri 2018-06-29
- RSP: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- SOXX: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- QQQ: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- ACWI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise); last verified recovery = Wed 2022-11-30
- VTI: 50m episodes since 2018-01-01 = 2 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- XLK: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- SPYM: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- XLV: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise); last verified recovery = Fri 2025-08-29
- XLI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise); last verified recovery = Fri 2020-07-31
- joint anchor = Fri 2025-08-29 (latest recovery across all 10 ETFs — all recovered, stocks ledger counted from here)

## All stocks — consolidated 20-month SMA episode ledger (after the 200W recovery of all 10 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2026-11-30 (full window, as required). The joint 200-WEEK recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-22. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
TXN | 2 | Fri 2022-04-29 | 170.25 | 177.38 | -4.02% | 7 | 215 days | Wed 2022-11-30 (recovered +0.86% above SMA) | -14.42% on Thu 2022-06-30 | ref 170.25 OK
MSFT | 3 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
AAPL | 4 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
TXN | 5 | Fri 2022-12-30 | 165.22 | 178.15 | -7.26% | 3 | 91 days | Fri 2023-03-31 (recovered +5.54% above SMA) | -7.26% on Fri 2022-12-30 | ref 165.22 OK
TXN | 6 | Fri 2023-04-28 | 167.20 | 175.06 | -4.49% | 2 | 63 days | Fri 2023-06-30 (recovered +3.60% above SMA) | -4.49% on Fri 2023-04-28 | ref 167.20 OK
TXN | 7 | Thu 2023-08-31 | 168.06 | 172.13 | -2.37% | 4 | 120 days | Fri 2023-12-29 (recovered +1.36% above SMA) | -16.32% on Tue 2023-10-31 | ref 168.06 OK
MSFT | 8 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
TXN | 9 | Mon 2025-03-31 | 179.70 | 181.83 | -1.17% | 2 | 60 days | Fri 2025-05-30 (recovered +0.13% above SMA) | -11.78% on Wed 2025-04-30 | ref 179.70 OK
AAPL | 10 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK
TXN | 11 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 12 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

Full-window consolidated: 12 verified alerts (2018-01-01 → 2026-11-30), of which 2 began after the joint 200W recovery anchor Fri 2025-08-22 (broken out below); 15 tickers removed by the pass rule gate.

### Of which began after the joint 200W recovery anchor (Fri 2025-08-22)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
TXN | 1 | Tue 2025-09-30 | 183.73 | 190.10 | -3.35% | 4 | 122 days | Fri 2026-01-30 (recovered +13.21% above SMA) | -14.93% on Fri 2025-10-31 | ref 183.73 OK
MSFT | 2 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

Post-anchor: 2 verified alerts after Fri 2025-08-22.

Anchor derivation (200w episodes per ETF, daily-derived week-end series):

- XLP: 200w episodes since 2018-01-01 = 5 (1 verified after de-noise); last verified recovery = Fri 2018-07-06
- RSP: 200w episodes since 2018-01-01 = 4 (1 verified after de-noise); last verified recovery = Fri 2020-05-29
- SOXX: 200w episodes since 2018-01-01 = 4 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- QQQ: 200w episodes since 2018-01-01 = 3 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- ACWI: 200w episodes since 2018-01-01 = 8 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- VTI: 200w episodes since 2018-01-01 = 2 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- XLK: 200w episodes since 2018-01-01 = 0 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- SPYM: 200w episodes since 2018-01-01 = 3 (0 verified after de-noise); last verified recovery = never breached (full window from start)
- XLV: 200w episodes since 2018-01-01 = 5 (1 verified after de-noise); last verified recovery = Fri 2025-08-22
- XLI: 200w episodes since 2018-01-01 = 5 (1 verified after de-noise); last verified recovery = Fri 2020-06-05
- joint 200w anchor = Fri 2025-08-22 (latest recovery across all 10 ETFs — all recovered, stocks 20m ledger counted from here)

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

## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No 20-month SMA episode has begun on or after 2026-11-29. This table fills automatically the moment any month-end close crosses below.

## Current 20-month status (completed months, fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA. The 200-month SMA spans more than 16 years, so its pre-daily segment (before 2016-11) comes from the Yahoo monthly series — see each ticker's audit/autopsy lines for that segment's verified gaps.

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Mon 2026-11-30 | 354.00 | 265.48 | +33.34% | 219.42 | yes | yes | yes | 87.28 | yes | yes | yes
AMAT | Mon 2026-11-30 | 331.63 | 319.75 | +3.71% | 221.83 | yes | yes | yes | 87.29 | yes | yes | yes
AMD | Mon 2026-11-30 | 427.78 | 289.83 | +47.60% | 188.58 | yes | yes | yes | 69.70 | yes | yes | yes
ANET | Mon 2026-11-30 | 182.13 | 141.11 | +29.07% | 93.88 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AVGO | Mon 2026-11-30 | 324.30 | 327.83 | -1.08% | 200.18 | NO — BELOW 20m | yes | yes | 64.76 | yes | yes | yes
CRWD | Mon 2026-11-30 | 235.24 | 144.29 | +63.03% | 92.67 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CSCO | Mon 2026-11-30 | 98.13 | 84.39 | +16.27% | 64.45 | yes | yes | yes | 41.10 | yes | yes | yes
DELL | Mon 2026-11-30 | 328.40 | 227.31 | +44.47% | 139.59 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
IBM | Mon 2026-11-30 | 245.24 | 263.49 | -6.93% | 206.84 | NO — BELOW 20m | yes | yes | 143.23 | yes | yes | yes
LRCX | Mon 2026-11-30 | 198.08 | 199.43 | -0.68% | 121.90 | NO — BELOW 20m | yes | yes | 43.05 | yes | yes | yes
MSFT | Mon 2026-11-30 | 487.20 | 460.55 | +5.79% | 396.36 | yes | yes | yes | 169.98 | yes | yes | yes
MU | Mon 2026-11-30 | 690.46 | 453.09 | +52.39% | 230.51 | yes | yes | yes | 83.17 | yes | yes | yes
NVDA | Mon 2026-11-30 | 152.55 | 181.16 | -15.79% | 113.88 | NO — BELOW 20m | yes | yes | 32.16 | yes | yes | yes
ORCL | Mon 2026-11-30 | 110.44 | 181.15 | -39.04% | 144.24 | NO — BELOW 20m | NO — BELOW 50m | yes | 65.08 | yes | yes | yes
PLTR | Mon 2026-11-30 | 168.39 | 151.90 | +10.85% | 76.28 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
SKHY | Mon 2026-11-30 | 127.46 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
TSM | Mon 2026-11-30 | 365.37 | 320.86 | +13.87% | 202.84 | yes | yes | yes | 80.63 | yes | yes | yes
TXN | Mon 2026-11-30 | 284.44 | 221.25 | +28.56% | 195.57 | yes | yes | yes | 106.93 | yes | yes | yes

Rule breaches: 5 — see NO rows above.

