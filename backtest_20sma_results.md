# 20-month SMA episode ledger — attached stocks

Window: 2018-01-01 to 2027-01-01. Format identical to the 50-month ETF ledger. Crossing = month-end close falls below its 20-month SMA after being at or above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+ month-ends, AND calendar span >= 60 days. Current status uses completed months only (verified TradingView convention).
Month-end closes are derived from the Yahoo daily series (validated source); Yahoo monthly bars are used only for pre-daily history and are autopsied against the daily-derived month-ends in the overlap.

## AAPL — Apple Inc.

- audit: month-end series: 129 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 38.19 vs daily month-end 35.92 (6.33%); 2017-06-01 yahoo 41.00 vs daily month-end 36.01 (13.87%); 2017-09-01 yahoo 42.96 vs daily month-end 38.53 (11.50%); 2017-12-01 yahoo 44.53 vs daily month-end 42.31 (5.25%); 2018-03-01 yahoo 46.72 vs daily month-end 41.94 (11.38%); 2018-06-01 yahoo 56.91 vs daily month-end 46.28 (22.97%))
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
2 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
3 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## ALAB — Astera Labs Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 113 extra bar(s) in already-seen months (e.g. 2024-03, 2024-04, 2024-05, 2024-06, 2024-07, 2024-08, 2024-09, 2024-10) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 15/34 bars deviate > 0.5% (e.g. 2024-04-29 yahoo 76.96 vs daily month-end 84.76 (9.20%); 2024-07-29 yahoo 42.38 vs daily month-end 43.84 (3.33%); 2024-10-28 yahoo 72.65 vs daily month-end 70.16 (3.55%); 2024-12-30 yahoo 140.93 vs daily month-end 132.45 (6.40%); 2025-03-31 yahoo 52.94 vs daily month-end 59.67 (11.28%); 2025-04-28 yahoo 71.27 vs daily month-end 65.31 (9.13%))
- drift-guard: 34 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2024-03-20 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 20m SMA on or after 2018-01-01.

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

Insufficient history for the 50m SMA (34 monthly bars; need 51+).

## AMAT — Applied Materials Inc.

- audit: month-end series: 129 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 45.88 vs daily month-end 38.90 (17.94%); 2017-06-01 yahoo 45.12 vs daily month-end 41.31 (9.22%); 2017-09-01 yahoo 52.77 vs daily month-end 52.09 (1.31%); 2017-12-01 yahoo 57.59 vs daily month-end 51.12 (12.66%); 2018-03-01 yahoo 50.78 vs daily month-end 55.61 (8.69%); 2018-06-01 yahoo 43.02 vs daily month-end 46.19 (6.86%))
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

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

- audit: month-end series: 129 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 11.19 vs daily month-end 14.55 (23.09%); 2017-06-01 yahoo 13.00 vs daily month-end 12.48 (4.17%); 2017-09-01 yahoo 10.89 vs daily month-end 12.75 (14.59%); 2017-12-01 yahoo 12.11 vs daily month-end 10.28 (17.80%); 2018-03-01 yahoo 13.73 vs daily month-end 10.05 (36.62%); 2018-06-01 yahoo 25.17 vs daily month-end 14.99 (67.91%))
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2018-03-29 | 10.05 | 11.25 | -10.63% | 2 | 63 days | Thu 2018-05-31 (recovered +15.60% above SMA) | -10.63% on Thu 2018-03-29 | ref 10.05 OK (sealed)
2 | Fri 2022-04-29 | 85.52 | 101.03 | -15.36% | 11 | 336 days | Fri 2023-03-31 (recovered +0.84% above SMA) | -39.64% on Mon 2022-10-31 | ref 85.52 OK
3 | Fri 2024-11-29 | 137.18 | 138.90 | -1.24% | 7 | 213 days | Mon 2025-06-30 (recovered +0.48% above SMA) | -29.79% on Wed 2025-04-30 | ref 137.18 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 63.36 | 67.79 | -6.53% | 2 | 61 days | Wed 2022-11-30 (recovered +11.82% above SMA) | -12.30% on Mon 2022-10-31 | ref 63.36 OK
2 | Fri 2025-02-28 | 99.86 | 113.38 | -11.92% | 4 | 122 days | Mon 2025-06-30 (recovered +22.51% above SMA) | -14.59% on Wed 2025-04-30 | ref 99.86 OK

## ANET — Arista Networks Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 152 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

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

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 210 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 22.35 | 24.09 | -7.22% | 2 | 61 days | Mon 2018-12-31 (recovered +4.44% above SMA) | -7.22% on Wed 2018-10-31 | ref 22.35 OK (sealed)
2 | Fri 2020-02-28 | 27.26 | 27.28 | -0.07% | 3 | 91 days | Fri 2020-05-29 (recovered +4.60% above SMA) | -13.34% on Tue 2020-03-31 | ref 27.26 OK (sealed)
3 | Wed 2022-08-31 | 49.91 | 52.33 | -4.62% | 3 | 91 days | Wed 2022-11-30 (recovered +4.49% above SMA) | -15.10% on Fri 2022-09-30 | ref 49.91 OK
4 | Fri 2026-10-30 | 326.08 | 327.83 | -0.53% | 2 | 62 days | Thu 2026-12-31 (recovered +12.00% above SMA) | -3.39% on Mon 2026-11-30 | ref 326.08 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## BSY — Bentley Systems Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 253 extra bar(s) in already-seen months (e.g. 2020-09, 2020-10, 2020-11, 2020-12, 2021-01, 2021-02, 2021-03, 2021-04) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 37/76 bars deviate > 0.5% (e.g. 2020-09-28 yahoo 30.17 vs daily month-end 31.40 (3.92%); 2020-11-30 yahoo 34.16 vs daily month-end 35.27 (3.15%); 2021-03-29 yahoo 47.94 vs daily month-end 46.93 (2.15%); 2021-05-31 yahoo 61.70 vs daily month-end 57.36 (7.57%); 2021-08-30 yahoo 67.18 vs daily month-end 64.49 (4.17%); 2021-09-27 yahoo 61.40 vs daily month-end 60.64 (1.25%))
- drift-guard: 76 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2024-10-31 | 48.26 | 50.04 | -3.56% | 8 | 242 days | Mon 2025-06-30 (recovered +10.11% above SMA) | -20.07% on Mon 2025-03-31 | ref 48.26 OK
2 | Fri 2025-11-28 | 41.96 | 49.00 | -14.37% | 12 | 367 days | Mon 2026-11-30 (recovered +0.94% above SMA) | -31.18% on Tue 2026-06-30 | ref 41.96 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2024-12-31 | 46.70 | 46.98 | -0.61% | 5 | 150 days | Fri 2025-05-30 (recovered +0.98% above SMA) | -16.79% on Mon 2025-03-31 | ref 46.70 OK
2 | Fri 2025-11-28 | 41.96 | 46.32 | -9.41% | 14 | 398 days so far | ONGOING as of Thu 2026-12-31 | -33.15% on Tue 2026-06-30 | ref 41.96 OK

## CDNS — Cadence Design Systems Inc.

- audit: month-end series: 119 calendar gaps > 45d (e.g. 1987-06-01 -> 1987-09-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 38/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 35.14 vs daily month-end 31.40 (11.91%); 2017-06-01 yahoo 39.29 vs daily month-end 33.49 (17.32%); 2017-09-01 yahoo 43.91 vs daily month-end 39.47 (11.25%); 2017-12-01 yahoo 38.77 vs daily month-end 41.82 (7.29%); 2018-03-01 yahoo 42.45 vs daily month-end 36.77 (15.45%); 2018-06-01 yahoo 47.04 vs daily month-end 43.31 (8.61%))
- drift-guard: 240 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2025-02-28 | 250.50 | 275.36 | -9.03% | 2 | 61 days | Wed 2025-04-30 (recovered +6.63% above SMA) | -9.03% on Fri 2025-02-28 | ref 250.50 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## CHYM — Chime Financial Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 372 extra bar(s) in already-seen months (e.g. 2025-06, 2025-07, 2025-08, 2025-09, 2025-10, 2025-11, 2025-12, 2026-01) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/19 bars deviate > 0.5%
- drift-guard: 19 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2025-06-12 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 20m SMA on or after 2018-01-01.

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

Insufficient history for the 50m SMA (19 monthly bars; need 51+).

## CRWD — CrowdStrike Holdings Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 305 extra bar(s) in already-seen months (e.g. 2019-06, 2019-07, 2019-08, 2019-09, 2019-10, 2019-11, 2019-12, 2020-01) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 47/91 bars deviate > 0.5% (e.g. 2019-07-29 yahoo 22.00 vs daily month-end 22.27 (1.19%); 2019-09-30 yahoo 15.96 vs daily month-end 14.58 (9.48%); 2019-10-28 yahoo 12.12 vs daily month-end 12.48 (2.83%); 2019-12-30 yahoo 12.69 vs daily month-end 12.47 (1.76%); 2020-03-30 yahoo 14.45 vs daily month-end 13.92 (3.84%); 2020-04-27 yahoo 17.30 vs daily month-end 16.92 (2.29%))
- drift-guard: 91 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 49.69 | 52.60 | -5.54% | 15 | 458 days | Mon 2023-07-31 (recovered +0.95% above SMA) | -47.39% on Fri 2022-12-30 | ref 49.69 OK
2 | Fri 2026-02-27 | 93.00 | 100.34 | -7.32% | 2 | 62 days | Thu 2026-04-30 (recovered +6.71% above SMA) | -7.32% on Fri 2026-02-27 | ref 93.00 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## CSCO — Cisco Systems Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 444 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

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

## DDOG — Datadog Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 294 extra bar(s) in already-seen months (e.g. 2019-09, 2019-10, 2019-11, 2019-12, 2020-01, 2020-02, 2020-03, 2020-04) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 46/88 bars deviate > 0.5% (e.g. 2019-09-30 yahoo 34.72 vs daily month-end 33.91 (2.39%); 2019-10-28 yahoo 34.02 vs daily month-end 33.59 (1.28%); 2019-12-30 yahoo 37.42 vs daily month-end 37.78 (0.95%); 2020-03-30 yahoo 34.69 vs daily month-end 35.98 (3.59%); 2020-06-29 yahoo 89.59 vs daily month-end 86.95 (3.04%); 2020-08-31 yahoo 79.57 vs daily month-end 83.55 (4.76%))
- drift-guard: 88 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 120.78 | 122.27 | -1.22% | 15 | 458 days | Mon 2023-07-31 (recovered +12.49% above SMA) | -40.15% on Fri 2023-04-28 | ref 120.78 OK
2 | Thu 2023-08-31 | 96.48 | 99.67 | -3.20% | 3 | 91 days | Thu 2023-11-30 (recovered +27.82% above SMA) | -12.34% on Tue 2023-10-31 | ref 96.48 OK
3 | Fri 2025-02-28 | 116.55 | 119.83 | -2.74% | 4 | 122 days | Mon 2025-06-30 (recovered +9.01% above SMA) | -16.60% on Mon 2025-03-31 | ref 116.55 OK
4 | Fri 2026-01-30 | 129.32 | 130.93 | -1.23% | 3 | 90 days | Thu 2026-04-30 (recovered +0.97% above SMA) | -13.90% on Fri 2026-02-27 | ref 129.32 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2025-03-31 | 99.21 | 112.98 | -12.19% | 2 | 60 days | Fri 2025-05-30 (recovered +3.58% above SMA) | -12.19% on Mon 2025-03-31 | ref 99.21 OK

## DELL — Dell Technologies Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 126 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2019-11-29 | 24.58 | 26.61 | -7.65% | 7 | 214 days | Tue 2020-06-30 (recovered +5.85% above SMA) | -24.52% on Tue 2020-03-31 | ref 24.58 OK (sealed)
2 | Thu 2022-06-30 | 46.21 | 48.29 | -4.31% | 12 | 365 days | Fri 2023-06-30 (recovered +17.81% above SMA) | -29.85% on Fri 2022-09-30 | ref 46.21 OK
3 | Mon 2025-03-31 | 91.15 | 102.50 | -11.07% | 2 | 60 days | Fri 2025-05-30 (recovered +4.59% above SMA) | -12.00% on Wed 2025-04-30 | ref 91.15 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## ENTG — Entegris Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 318 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-09-28 | 28.95 | 29.49 | -1.81% | 4 | 125 days | Thu 2019-01-31 (recovered +7.92% above SMA) | -10.80% on Wed 2018-10-31 | ref 28.95 OK (sealed)
2 | Fri 2022-04-29 | 111.39 | 114.42 | -2.64% | 13 | 397 days | Wed 2023-05-31 (recovered +2.20% above SMA) | -41.32% on Fri 2022-12-30 | ref 111.39 OK
3 | Fri 2023-09-29 | 93.91 | 96.50 | -2.69% | 2 | 62 days | Thu 2023-11-30 (recovered +12.21% above SMA) | -6.72% on Tue 2023-10-31 | ref 93.91 OK
4 | Thu 2024-10-31 | 104.71 | 111.44 | -6.04% | 15 | 456 days | Fri 2026-01-30 (recovered +21.98% above SMA) | -37.33% on Fri 2025-05-30 | ref 104.71 OK

### 50-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2022-11-30 | 77.29 | 79.54 | -2.83% | 3 | 90 days | Tue 2023-02-28 (recovered +3.32% above SMA) | -18.34% on Fri 2022-12-30 | ref 77.29 OK
2 | Fri 2023-03-31 | 82.01 | 83.47 | -1.75% | 2 | 61 days | Wed 2023-05-31 (recovered +22.88% above SMA) | -11.09% on Fri 2023-04-28 | ref 82.01 OK
3 | Thu 2024-10-31 | 104.71 | 107.92 | -2.98% | 15 | 456 days | Fri 2026-01-30 (recovered +16.02% above SMA) | -36.18% on Fri 2025-05-30 | ref 104.71 OK

## FTNT — Fortinet Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 206 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 5 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2022-08-31 | 48.69 | 54.58 | -10.78% | 2 | 61 days | Mon 2022-10-31 (recovered +0.72% above SMA) | -11.61% on Fri 2022-09-30 | ref 48.69 OK
2 | Wed 2022-11-30 | 53.16 | 57.57 | -7.66% | 3 | 90 days | Tue 2023-02-28 (recovered +0.76% above SMA) | -15.66% on Fri 2022-12-30 | ref 53.16 OK
3 | Thu 2023-08-31 | 60.21 | 60.49 | -0.46% | 5 | 153 days | Wed 2024-01-31 (recovered +8.58% above SMA) | -11.02% on Thu 2023-11-30 | ref 60.21 OK
4 | Fri 2024-05-31 | 59.32 | 61.68 | -3.83% | 3 | 91 days | Fri 2024-08-30 (recovered +20.85% above SMA) | -6.51% on Wed 2024-07-31 | ref 59.32 OK
5 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## GLW — Corning Inc.

- audit: month-end series: 129 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 38/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 29.10 vs daily month-end 27.00 (7.78%); 2017-06-01 yahoo 28.76 vs daily month-end 30.05 (4.29%); 2017-09-01 yahoo 32.39 vs daily month-end 29.92 (8.26%); 2017-12-01 yahoo 29.08 vs daily month-end 31.99 (9.10%); 2018-03-01 yahoo 27.17 vs daily month-end 27.88 (2.55%); 2018-06-01 yahoo 33.51 vs daily month-end 27.51 (21.81%))
- drift-guard: 250 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-04-30 | 27.02 | 27.98 | -3.45% | 3 | 92 days | Tue 2018-07-31 (recovered +14.43% above SMA) | -3.99% on Thu 2018-05-31 | ref 27.02 OK (sealed)
2 | Wed 2019-07-31 | 30.75 | 31.20 | -1.45% | 12 | 366 days | Fri 2020-07-31 (recovered +8.20% above SMA) | -32.02% on Tue 2020-03-31 | ref 30.75 OK (sealed)
3 | Thu 2022-03-31 | 36.91 | 38.21 | -3.40% | 15 | 456 days | Fri 2023-06-30 (recovered +0.48% above SMA) | -23.70% on Fri 2022-09-30 | ref 36.91 OK
4 | Mon 2023-07-31 | 33.94 | 34.71 | -2.23% | 6 | 184 days | Wed 2024-01-31 (recovered +0.25% above SMA) | -19.48% on Tue 2023-10-31 | ref 33.94 OK

### 50-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-01-31 | 26.69 | 27.79 | -3.95% | 6 | 182 days | Fri 2020-07-31 (recovered +10.10% above SMA) | -26.29% on Tue 2020-03-31 | ref 26.69 OK (sealed)
2 | Fri 2022-09-30 | 29.02 | 33.46 | -13.26% | 2 | 61 days | Wed 2022-11-30 (recovered +2.17% above SMA) | -13.26% on Fri 2022-09-30 | ref 29.02 OK
3 | Fri 2023-04-28 | 33.22 | 33.54 | -0.94% | 2 | 63 days | Fri 2023-06-30 (recovered +4.43% above SMA) | -8.00% on Wed 2023-05-31 | ref 33.22 OK
4 | Thu 2023-08-31 | 32.82 | 33.65 | -2.46% | 9 | 274 days | Fri 2024-05-31 (recovered +8.26% above SMA) | -20.41% on Tue 2023-10-31 | ref 32.82 OK

## IBM — International Business Machines Corp.

- audit: month-end series: 220 calendar gaps > 45d (e.g. 1962-01-01 -> 1962-04-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 36/40 bars deviate > 0.5% (e.g. 2017-04-01 yahoo 147.07 vs daily month-end 153.24 (4.03%); 2018-01-01 yahoo 146.68 vs daily month-end 156.50 (6.27%); 2018-04-01 yahoo 133.56 vs daily month-end 138.59 (3.63%); 2018-07-01 yahoo 144.56 vs daily month-end 138.56 (4.33%); 2018-10-01 yahoo 108.67 vs daily month-end 110.35 (1.52%); 2019-01-01 yahoo 134.89 vs daily month-end 128.51 (4.97%))
- drift-guard: 342 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 8 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 148.98 | 151.30 | -1.54% | 17 | 518 days | Wed 2019-07-31 (recovered +5.31% above SMA) | -22.84% on Wed 2018-10-31 | ref 148.98 OK (sealed)
2 | Thu 2019-10-31 | 127.85 | 131.79 | -2.99% | 3 | 92 days | Fri 2020-01-31 (recovered +5.31% above SMA) | -2.99% on Thu 2019-10-31 | ref 127.85 OK (sealed)
3 | Fri 2020-02-28 | 124.43 | 130.02 | -4.30% | 13 | 397 days | Wed 2021-03-31 (recovered +4.95% above SMA) | -17.40% on Tue 2020-03-31 | ref 124.43 OK (sealed)
4 | Fri 2021-10-29 | 119.60 | 122.37 | -2.26% | 2 | 63 days | Fri 2021-12-31 (recovered +8.14% above SMA) | -4.74% on Tue 2021-11-30 | ref 119.60 OK (sealed)
5 | Wed 2022-08-31 | 128.45 | 129.89 | -1.11% | 2 | 61 days | Mon 2022-10-31 (recovered +5.27% above SMA) | -8.71% on Fri 2022-09-30 | ref 128.45 OK
6 | Tue 2023-02-28 | 129.30 | 132.03 | -2.07% | 4 | 122 days | Fri 2023-06-30 (recovered +1.40% above SMA) | -3.84% on Fri 2023-04-28 | ref 129.30 OK
7 | Fri 2026-02-27 | 240.21 | 252.98 | -5.05% | 3 | 91 days | Fri 2026-05-29 (recovered +14.20% above SMA) | -10.10% on Thu 2026-04-30 | ref 240.21 OK
8 | Fri 2026-07-31 | 223.65 | 264.31 | -15.38% | 5 | 153 days | Thu 2026-12-31 (recovered +5.29% above SMA) | -16.45% on Wed 2026-09-30 | ref 223.65 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 148.98 | 152.09 | -2.05% | 38 | 1157 days | Fri 2021-04-30 (recovered +3.13% above SMA) | -30.21% on Mon 2018-12-31 | ref 148.98 OK (sealed)
2 | Fri 2021-10-29 | 119.60 | 129.74 | -7.82% | 2 | 63 days | Fri 2021-12-31 (recovered +3.58% above SMA) | -9.44% on Tue 2021-11-30 | ref 119.60 OK (sealed)

## IOT — Samsara Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 204 extra bar(s) in already-seen months (e.g. 2021-12, 2022-01, 2022-02, 2022-03, 2022-04, 2022-05, 2022-06, 2022-07) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 34/61 bars deviate > 0.5% (e.g. 2022-01-31 yahoo 20.56 vs daily month-end 18.10 (13.59%); 2022-02-28 yahoo 15.52 vs daily month-end 17.48 (11.21%); 2022-03-28 yahoo 16.30 vs daily month-end 16.02 (1.75%); 2022-05-30 yahoo 11.55 vs daily month-end 11.25 (2.67%); 2022-06-27 yahoo 12.39 vs daily month-end 11.17 (10.92%); 2022-08-29 yahoo 12.79 vs daily month-end 14.87 (13.99%))
- drift-guard: 61 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2025-06-30 | 39.78 | 40.16 | -0.94% | 14 | 427 days | Mon 2026-08-31 (recovered +8.72% above SMA) | -31.81% on Fri 2026-01-30 | ref 39.78 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## LRCX — Lam Research Corp.

- audit: month-end series: 131 calendar gaps > 45d (e.g. 1984-05-01 -> 1984-08-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/41 bars deviate > 0.5% (e.g. 2017-02-01 yahoo 14.48 vs daily month-end 11.85 (22.20%); 2017-05-01 yahoo 15.95 vs daily month-end 15.52 (2.76%); 2017-08-01 yahoo 20.86 vs daily month-end 16.60 (25.66%); 2018-02-01 yahoo 18.51 vs daily month-end 19.19 (3.54%); 2018-05-01 yahoo 19.06 vs daily month-end 19.82 (3.80%); 2018-08-01 yahoo 14.17 vs daily month-end 17.31 (18.12%))
- drift-guard: 253 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-09-28 | 15.17 | 17.21 | -11.85% | 6 | 182 days | Fri 2019-03-29 (recovered +0.75% above SMA) | -21.85% on Mon 2018-12-31 | ref 15.17 OK (sealed)
2 | Thu 2022-03-31 | 53.76 | 54.83 | -1.94% | 12 | 365 days | Fri 2023-03-31 (recovered +2.38% above SMA) | -35.01% on Fri 2022-09-30 | ref 53.76 OK
3 | Thu 2024-10-31 | 74.35 | 76.89 | -3.30% | 3 | 92 days | Fri 2025-01-31 (recovered +1.45% above SMA) | -8.48% on Tue 2024-12-31 | ref 74.35 OK
4 | Fri 2025-02-28 | 76.74 | 80.51 | -4.69% | 4 | 122 days | Mon 2025-06-30 (recovered +16.63% above SMA) | -11.11% on Wed 2025-04-30 | ref 76.74 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## LSCC — Lattice Semiconductor Corp.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 446 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 6.01 | 6.43 | -6.52% | 4 | 121 days | Fri 2018-06-29 (recovered +3.18% above SMA) | -14.92% on Mon 2018-04-30 | ref 6.01 OK (sealed)
2 | Wed 2018-10-31 | 6.01 | 6.42 | -6.40% | 2 | 61 days | Mon 2018-12-31 (recovered +8.62% above SMA) | -7.98% on Fri 2018-11-30 | ref 6.01 OK (sealed)
3 | Fri 2022-04-29 | 48.04 | 53.86 | -10.80% | 3 | 91 days | Fri 2022-07-29 (recovered +8.52% above SMA) | -12.91% on Thu 2022-06-30 | ref 48.04 OK
4 | Wed 2022-08-31 | 53.90 | 57.08 | -5.56% | 3 | 91 days | Wed 2022-11-30 (recovered +23.57% above SMA) | -15.71% on Mon 2022-10-31 | ref 53.90 OK
5 | Tue 2023-10-31 | 55.61 | 70.17 | -20.75% | 4 | 121 days | Thu 2024-02-29 (recovered +5.02% above SMA) | -20.75% on Tue 2023-10-31 | ref 55.61 OK
6 | Tue 2024-04-30 | 68.60 | 74.52 | -7.94% | 16 | 486 days | Fri 2025-08-29 (recovered +13.97% above SMA) | -36.32% on Fri 2024-08-30 | ref 68.60 OK

### 50-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 6.01 | 6.37 | -5.66% | 4 | 121 days | Fri 2018-06-29 (recovered +5.06% above SMA) | -14.28% on Mon 2018-04-30 | ref 6.01 OK (sealed)
2 | Wed 2018-10-31 | 6.01 | 6.23 | -3.56% | 2 | 61 days | Mon 2018-12-31 (recovered +11.56% above SMA) | -5.47% on Fri 2018-11-30 | ref 6.01 OK (sealed)
3 | Fri 2024-06-28 | 57.99 | 60.57 | -4.26% | 14 | 427 days | Fri 2025-08-29 (recovered +3.09% above SMA) | -30.09% on Fri 2025-05-30 | ref 57.99 OK

## MDB — MongoDB Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 371 extra bar(s) in already-seen months (e.g. 2017-10, 2017-11, 2017-12, 2018-01, 2018-02, 2018-03, 2018-04, 2018-05) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 56/111 bars deviate > 0.5% (e.g. 2017-10-30 yahoo 29.63 vs daily month-end 30.48 (2.79%); 2017-11-27 yahoo 27.80 vs daily month-end 28.53 (2.56%); 2018-01-29 yahoo 26.52 vs daily month-end 27.11 (2.18%); 2018-02-26 yahoo 35.25 vs daily month-end 32.21 (9.44%); 2018-04-30 yahoo 36.97 vs daily month-end 35.99 (2.72%); 2018-05-28 yahoo 46.52 vs daily month-end 47.13 (1.29%))
- drift-guard: 111 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 354.93 | 371.84 | -4.55% | 14 | 427 days | Fri 2023-06-30 (recovered +35.24% above SMA) | -56.21% on Wed 2022-11-30 | ref 354.93 OK
2 | Fri 2024-05-31 | 236.06 | 313.09 | -24.60% | 15 | 455 days | Fri 2025-08-29 (recovered +13.98% above SMA) | -44.40% on Mon 2025-03-31 | ref 236.06 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 198.56 | 246.08 | -19.31% | 8 | 243 days | Wed 2023-05-31 (recovered +10.58% above SMA) | -38.86% on Wed 2022-11-30 | ref 198.56 OK
2 | Fri 2024-05-31 | 236.06 | 322.25 | -26.75% | 15 | 455 days | Fri 2025-08-29 (recovered +0.65% above SMA) | -46.01% on Wed 2025-04-30 | ref 236.06 OK

## MSFT — Microsoft Corp.

- audit: month-end series: 124 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 39/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 69.84 vs daily month-end 65.86 (6.04%); 2017-06-01 yahoo 74.77 vs daily month-end 68.93 (8.47%); 2017-09-01 yahoo 84.17 vs daily month-end 74.49 (13.00%); 2017-12-01 yahoo 93.77 vs daily month-end 85.54 (9.62%); 2018-03-01 yahoo 98.84 vs daily month-end 91.27 (8.29%); 2018-06-01 yahoo 112.33 vs daily month-end 98.61 (13.91%))
- drift-guard: 246 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2022-08-31 | 261.47 | 280.33 | -6.73% | 7 | 212 days | Fri 2023-03-31 (recovered +3.07% above SMA) | -17.20% on Mon 2022-10-31 | ref 261.47 OK
2 | Mon 2025-03-31 | 375.39 | 396.22 | -5.26% | 2 | 60 days | Fri 2025-05-30 (recovered +13.16% above SMA) | -5.26% on Mon 2025-03-31 | ref 375.39 OK
3 | Fri 2026-01-30 | 430.29 | 449.32 | -4.24% | 4 | 119 days | Fri 2026-05-29 (recovered +1.24% above SMA) | -16.67% on Tue 2026-03-31 | ref 430.29 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## MU — Micron Technology Inc.

- audit: month-end series: 129 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 38/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 30.77 vs daily month-end 28.90 (6.47%); 2017-06-01 yahoo 31.97 vs daily month-end 29.86 (7.07%); 2017-09-01 yahoo 42.39 vs daily month-end 39.33 (7.78%); 2017-12-01 yahoo 48.81 vs daily month-end 41.12 (18.70%); 2018-03-01 yahoo 57.59 vs daily month-end 52.14 (10.45%); 2018-09-01 yahoo 38.56 vs daily month-end 45.23 (14.75%))
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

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

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 337 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-11-30 | 4.09 | 5.15 | -20.65% | 11 | 335 days | Thu 2019-10-31 (recovered +2.31% above SMA) | -35.64% on Mon 2018-12-31 | ref 4.09 OK (sealed)
2 | Fri 2022-04-29 | 18.55 | 19.44 | -4.59% | 10 | 305 days | Tue 2023-02-28 (recovered +12.71% above SMA) | -39.68% on Fri 2022-09-30 | ref 18.55 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## OKTA — Okta Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/116 bars deviate > 0.5%
- drift-guard: 117 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2021-11-30 | 215.23 | 229.76 | -6.33% | 25 | 759 days | Fri 2023-12-29 (recovered +18.75% above SMA) | -69.47% on Fri 2022-09-30 | ref 215.23 OK (sealed)
2 | Fri 2024-08-30 | 78.73 | 83.46 | -5.67% | 5 | 154 days | Fri 2025-01-31 (recovered +12.47% above SMA) | -13.94% on Thu 2024-10-31 | ref 78.73 OK
3 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Thu 2022-03-31 | 150.96 | 152.52 | -1.02% | 50 | 1520 days | Fri 2026-05-29 (recovered +44.43% above SMA) | -66.10% on Wed 2022-11-30 | ref 150.96 OK

## ORCL — Oracle Corp.

- audit: month-end series: 124 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 35/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 45.39 vs daily month-end 44.61 (1.75%); 2017-09-01 yahoo 49.06 vs daily month-end 48.35 (1.47%); 2017-12-01 yahoo 50.67 vs daily month-end 47.28 (7.17%); 2018-03-01 yahoo 46.72 vs daily month-end 45.75 (2.12%); 2018-06-01 yahoo 48.58 vs daily month-end 44.06 (10.26%); 2018-09-01 yahoo 48.76 vs daily month-end 51.56 (5.43%))
- drift-guard: 246 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-02-28 | 49.46 | 51.92 | -4.74% | 2 | 62 days | Thu 2020-04-30 (recovered +1.52% above SMA) | -6.98% on Tue 2020-03-31 | ref 49.46 OK (sealed)
2 | Fri 2022-04-29 | 73.40 | 75.81 | -3.18% | 7 | 215 days | Wed 2022-11-30 (recovered +3.86% above SMA) | -22.33% on Fri 2022-09-30 | ref 73.40 OK
3 | Fri 2026-01-30 | 164.58 | 184.88 | -10.98% | 4 | 119 days | Fri 2026-05-29 (recovered +19.30% above SMA) | -21.44% on Fri 2026-02-27 | ref 164.58 OK
4 | Tue 2026-06-30 | 146.55 | 188.19 | -22.12% | 7 | 184 days so far | ONGOING as of Thu 2026-12-31 | -38.54% on Mon 2026-11-30 | ref 146.55 OK

### 50-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2026-09-30 | 137.30 | 143.11 | -4.06% | 4 | 92 days so far | ONGOING as of Thu 2026-12-31 | -23.95% on Mon 2026-11-30 | ref 137.30 OK

## PANW — Palo Alto Networks Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 174 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2019-08-30 | 33.94 | 34.21 | -0.79% | 2 | 62 days | Thu 2019-10-31 (recovered +8.16% above SMA) | -1.78% on Mon 2019-09-30 | ref 33.94 OK (sealed)
2 | Fri 2020-02-28 | 30.77 | 35.79 | -14.03% | 3 | 91 days | Fri 2020-05-29 (recovered +11.08% above SMA) | -23.04% on Tue 2020-03-31 | ref 30.77 OK (sealed)
3 | Fri 2022-12-30 | 69.77 | 83.07 | -16.01% | 2 | 60 days | Tue 2023-02-28 (recovered +9.99% above SMA) | -16.01% on Fri 2022-12-30 | ref 69.77 OK
4 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## PLTR — Palantir Technologies Inc.

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 252 extra bar(s) in already-seen months (e.g. 2020-10, 2020-11, 2020-12, 2021-01, 2021-02, 2021-03, 2021-04, 2021-05) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 42/76 bars deviate > 0.5% (e.g. 2020-09-28 yahoo 9.20 vs daily month-end 9.50 (3.16%); 2020-11-30 yahoo 23.85 vs daily month-end 27.11 (12.03%); 2021-03-29 yahoo 23.07 vs daily month-end 23.29 (0.94%); 2021-05-31 yahoo 24.03 vs daily month-end 22.95 (4.71%); 2021-06-28 yahoo 24.44 vs daily month-end 26.36 (7.28%); 2021-08-30 yahoo 26.64 vs daily month-end 26.34 (1.14%))
- drift-guard: 76 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2026-06-30 | 116.67 | 133.38 | -12.53% | 2 | 62 days | Mon 2026-08-31 (recovered +31.52% above SMA) | -12.53% on Tue 2026-06-30 | ref 116.67 OK

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 50m SMA on or after 2018-01-01.

## SKHY — SKHY (as provided by user)

- audit: daily and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 116 extra bar(s) in already-seen months (e.g. 2026-07, 2026-08, 2026-09, 2026-10, 2026-11, 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/6 bars deviate > 0.5%
- drift-guard: 6 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2026-07-10 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

No month-end close slid below the 20m SMA on or after 2018-01-01.

### 50-month SMA episode ledger 2018-01-01 to date: 0 verified alert(s)

Insufficient history for the 50m SMA (6 monthly bars; need 51+).

## TSM — Taiwan Semiconductor Manufacturing ADR

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 352 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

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

## TWLO — Twilio Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-12-01 -> 2017-01-31)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 127 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2021-10-29 | 291.36 | 294.13 | -0.94% | 26 | 791 days | Fri 2023-12-29 (recovered +12.86% above SMA) | -76.56% on Wed 2022-11-30 | ref 291.36 OK (sealed)
2 | Thu 2024-02-29 | 59.59 | 64.27 | -7.28% | 6 | 183 days | Fri 2024-08-30 (recovered +0.69% above SMA) | -7.44% on Fri 2024-05-31 | ref 59.59 OK

### 50-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2022-02-28 | 174.80 | 184.60 | -5.31% | 40 | 1218 days | Mon 2025-06-30 (recovered +0.76% above SMA) | -74.38% on Wed 2022-11-30 | ref 174.80 OK
2 | Fri 2025-08-29 | 105.61 | 113.52 | -6.96% | 2 | 63 days | Fri 2025-10-31 (recovered +30.19% above SMA) | -7.36% on Tue 2025-09-30 | ref 105.61 OK

## TXN — Texas Instruments Inc.

- audit: month-end series: 129 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-12) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 37/40 bars deviate > 0.5% (e.g. 2017-03-01 yahoo 82.49 vs daily month-end 80.56 (2.40%); 2017-06-01 yahoo 82.82 vs daily month-end 76.93 (7.66%); 2017-09-01 yahoo 97.29 vs daily month-end 89.64 (8.53%); 2017-12-01 yahoo 108.35 vs daily month-end 104.44 (3.74%); 2018-03-01 yahoo 111.91 vs daily month-end 103.89 (7.72%); 2018-06-01 yahoo 112.40 vs daily month-end 110.25 (1.95%))
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-12-31 to 2026-12-31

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

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Thu 2026-12-31 | 337.33 | 272.08 | 223.73 | 89.19 | above all 3 | +2.72% then -4.71% | FAIL: last 2 monthly bars not both green (+2.72% then -4.71%)
ALAB | Thu 2026-12-31 | 193.04 | 205.68 | n/a | n/a | below 20m | -15.25% then -11.95% | FAIL: price below 20m SMA; insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-15.25% then -11.95%)
AMAT | Thu 2026-12-31 | 286.24 | 329.08 | 226.82 | 89.05 | below 20m | -14.99% then -13.69% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-14.99% then -13.69%)
AMD | Thu 2026-12-31 | 466.37 | 306.08 | 195.86 | 71.73 | above all 3 | -15.26% then +9.02% | FAIL: last 2 monthly bars not both green (-15.26% then +9.02%)
ANET | Thu 2026-12-31 | 228.02 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | +7.86% then +25.20% | PASS
AVGO | Thu 2026-12-31 | 386.85 | 335.67 | 205.78 | 66.37 | above all 3 | -0.55% then +19.29% | FAIL: last 2 monthly bars not both green (-0.55% then +19.29%)
BSY | Thu 2026-12-31 | 35.93 | 41.48 | 44.95 | n/a | below 20m, 50m | +2.37% then -14.19% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+2.37% then -14.19%)
CDNS | Thu 2026-12-31 | 268.19 | 326.08 | 280.56 | 107.56 | below 20m, 50m | -6.40% then -12.62% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-6.40% then -12.62%)
CHYM | Thu 2026-12-31 | 32.75 | n/a | n/a | n/a | n/a (insufficient history) | +20.43% then -2.70% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Thu 2026-12-31 | 269.57 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -6.07% then +14.59% | FAIL: last 2 monthly bars not both green (-6.07% then +14.59%)
CSCO | Thu 2026-12-31 | 134.31 | 86.22 | 65.61 | 41.46 | above all 3 | -6.10% then +36.87% | FAIL: last 2 monthly bars not both green (-6.10% then +36.87%)
DDOG | Thu 2026-12-31 | 200.73 | 170.82 | 132.54 | n/a | above 20m and 50m (no 200m yet) | -27.38% then +17.48% | FAIL: last 2 monthly bars not both green (-27.38% then +17.48%)
DELL | Thu 2026-12-31 | 357.60 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -22.60% then +8.89% | FAIL: last 2 monthly bars not both green (-22.60% then +8.89%)
ENTG | Thu 2026-12-31 | 139.45 | 113.65 | 107.70 | 53.41 | above all 3 | -5.22% then -4.70% | FAIL: last 2 monthly bars not both green (-5.22% then -4.70%)
FTNT | Thu 2026-12-31 | 213.67 | 111.55 | 86.21 | 33.03 | above all 3 | +6.13% then +47.95% | PASS
GLW | Thu 2026-12-31 | 102.44 | 114.14 | 67.86 | 35.97 | below 20m | -11.93% then -5.67% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-11.93% then -5.67%)
IBM | Thu 2026-12-31 | 279.22 | 263.32 | 209.37 | 144.89 | above all 3 | -4.88% then +13.86% | FAIL: last 2 monthly bars not both green (-4.88% then +13.86%)
IOT | Thu 2026-12-31 | 44.67 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | -3.78% then +10.35% | FAIL: last 2 monthly bars not both green (-3.78% then +10.35%)
LRCX | Thu 2026-12-31 | 172.29 | 205.70 | 125.13 | 44.03 | below 20m | -17.16% then -13.02% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-17.16% then -13.02%)
LSCC | Thu 2026-12-31 | 175.84 | 90.65 | 77.51 | 31.08 | above all 3 | +23.06% then +53.69% | PASS
MDB | Thu 2026-12-31 | 281.72 | 311.70 | 302.02 | n/a | below 20m, 50m | -7.10% then -14.08% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-7.10% then -14.08%)
MSFT | Thu 2026-12-31 | 457.31 | 466.14 | 401.44 | 172.61 | below 20m | -6.65% then -6.14% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-6.65% then -6.14%)
MU | Thu 2026-12-31 | 680.03 | 483.27 | 243.32 | 86.54 | above all 3 | -21.96% then -1.51% | FAIL: last 2 monthly bars not both green (-21.96% then -1.51%)
NVDA | Thu 2026-12-31 | 134.85 | 183.36 | 116.69 | 32.92 | below 20m | -25.45% then -11.60% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-25.45% then -11.60%)
OKTA | Thu 2026-12-31 | 248.97 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | +3.82% then +15.16% | PASS
ORCL | Thu 2026-12-31 | 111.04 | 179.69 | 145.22 | 65.78 | below 20m, 50m | -15.48% then +0.54% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-15.48% then +0.54%)
PANW | Thu 2026-12-31 | 514.17 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | +10.41% then +27.28% | PASS
PLTR | Thu 2026-12-31 | 210.54 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -8.54% then +25.03% | FAIL: last 2 monthly bars not both green (-8.54% then +25.03%)
SKHY | Thu 2026-12-31 | 115.24 | n/a | n/a | n/a | n/a (insufficient history) | -14.58% then -9.59% | FAIL: insufficient history (< 21 monthly bars)
TSM | Thu 2026-12-31 | 339.09 | 330.83 | 208.78 | 82.41 | above all 3 | -10.04% then -7.19% | FAIL: last 2 monthly bars not both green (-10.04% then -7.19%)
TWLO | Thu 2026-12-31 | 174.38 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -8.56% then -6.99% | FAIL: last 2 monthly bars not both green (-8.56% then -6.99%)
TXN | Thu 2026-12-31 | 283.62 | 226.48 | 198.17 | 108.64 | above all 3 | -5.45% then -0.29% | FAIL: last 2 monthly bars not both green (-5.45% then -0.29%)

Passing with caveat (200m SMA not yet defined — young listing, included on price > 20m > 50m): ANET, OKTA, PANW.

## Consolidated 20-month SMA episode ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
LSCC | 1 | Wed 2018-02-28 | 6.01 | 6.43 | -6.52% | 4 | 121 days | Fri 2018-06-29 (recovered +3.18% above SMA) | -14.92% on Mon 2018-04-30 | ref 6.01 OK (sealed)
LSCC | 2 | Wed 2018-10-31 | 6.01 | 6.42 | -6.40% | 2 | 61 days | Mon 2018-12-31 (recovered +8.62% above SMA) | -7.98% on Fri 2018-11-30 | ref 6.01 OK (sealed)
ANET | 3 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
PANW | 4 | Fri 2019-08-30 | 33.94 | 34.21 | -0.79% | 2 | 62 days | Thu 2019-10-31 (recovered +8.16% above SMA) | -1.78% on Mon 2019-09-30 | ref 33.94 OK (sealed)
PANW | 5 | Fri 2020-02-28 | 30.77 | 35.79 | -14.03% | 3 | 91 days | Fri 2020-05-29 (recovered +11.08% above SMA) | -23.04% on Tue 2020-03-31 | ref 30.77 OK (sealed)
ANET | 6 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
OKTA | 7 | Tue 2021-11-30 | 215.23 | 229.76 | -6.33% | 25 | 759 days | Fri 2023-12-29 (recovered +18.75% above SMA) | -69.47% on Fri 2022-09-30 | ref 215.23 OK (sealed)
LSCC | 8 | Fri 2022-04-29 | 48.04 | 53.86 | -10.80% | 3 | 91 days | Fri 2022-07-29 (recovered +8.52% above SMA) | -12.91% on Thu 2022-06-30 | ref 48.04 OK
FTNT | 9 | Wed 2022-08-31 | 48.69 | 54.58 | -10.78% | 2 | 61 days | Mon 2022-10-31 (recovered +0.72% above SMA) | -11.61% on Fri 2022-09-30 | ref 48.69 OK
LSCC | 10 | Wed 2022-08-31 | 53.90 | 57.08 | -5.56% | 3 | 91 days | Wed 2022-11-30 (recovered +23.57% above SMA) | -15.71% on Mon 2022-10-31 | ref 53.90 OK
FTNT | 11 | Wed 2022-11-30 | 53.16 | 57.57 | -7.66% | 3 | 90 days | Tue 2023-02-28 (recovered +0.76% above SMA) | -15.66% on Fri 2022-12-30 | ref 53.16 OK
PANW | 12 | Fri 2022-12-30 | 69.77 | 83.07 | -16.01% | 2 | 60 days | Tue 2023-02-28 (recovered +9.99% above SMA) | -16.01% on Fri 2022-12-30 | ref 69.77 OK
FTNT | 13 | Thu 2023-08-31 | 60.21 | 60.49 | -0.46% | 5 | 153 days | Wed 2024-01-31 (recovered +8.58% above SMA) | -11.02% on Thu 2023-11-30 | ref 60.21 OK
LSCC | 14 | Tue 2023-10-31 | 55.61 | 70.17 | -20.75% | 4 | 121 days | Thu 2024-02-29 (recovered +5.02% above SMA) | -20.75% on Tue 2023-10-31 | ref 55.61 OK
LSCC | 15 | Tue 2024-04-30 | 68.60 | 74.52 | -7.94% | 16 | 486 days | Fri 2025-08-29 (recovered +13.97% above SMA) | -36.32% on Fri 2024-08-30 | ref 68.60 OK
FTNT | 16 | Fri 2024-05-31 | 59.32 | 61.68 | -3.83% | 3 | 91 days | Fri 2024-08-30 (recovered +20.85% above SMA) | -6.51% on Wed 2024-07-31 | ref 59.32 OK
OKTA | 17 | Fri 2024-08-30 | 78.73 | 83.46 | -5.67% | 5 | 154 days | Fri 2025-01-31 (recovered +12.47% above SMA) | -13.94% on Thu 2024-10-31 | ref 78.73 OK
OKTA | 18 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK
FTNT | 19 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK
PANW | 20 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

Consolidated: 20 verified alerts across 5 of 32 stocks (27 removed — failed the pass rule: price above the 20m > 50m > 200m stack + last 2 monthly bars green).

## Consolidated 20-month SMA episode ledger (2024-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
LSCC | 1 | Tue 2024-04-30 | 68.60 | 74.52 | -7.94% | 16 | 486 days | Fri 2025-08-29 (recovered +13.97% above SMA) | -36.32% on Fri 2024-08-30 | ref 68.60 OK
FTNT | 2 | Fri 2024-05-31 | 59.32 | 61.68 | -3.83% | 3 | 91 days | Fri 2024-08-30 (recovered +20.85% above SMA) | -6.51% on Wed 2024-07-31 | ref 59.32 OK
OKTA | 3 | Fri 2024-08-30 | 78.73 | 83.46 | -5.67% | 5 | 154 days | Fri 2025-01-31 (recovered +12.47% above SMA) | -13.94% on Thu 2024-10-31 | ref 78.73 OK
OKTA | 4 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK
FTNT | 5 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK
PANW | 6 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2027-01-01 (full window, as required). The joint 50m recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-29. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
LSCC | 1 | Wed 2018-02-28 | 6.01 | 6.43 | -6.52% | 4 | 121 days | Fri 2018-06-29 (recovered +3.18% above SMA) | -14.92% on Mon 2018-04-30 | ref 6.01 OK (sealed)
LSCC | 2 | Wed 2018-10-31 | 6.01 | 6.42 | -6.40% | 2 | 61 days | Mon 2018-12-31 (recovered +8.62% above SMA) | -7.98% on Fri 2018-11-30 | ref 6.01 OK (sealed)
ANET | 3 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
PANW | 4 | Fri 2019-08-30 | 33.94 | 34.21 | -0.79% | 2 | 62 days | Thu 2019-10-31 (recovered +8.16% above SMA) | -1.78% on Mon 2019-09-30 | ref 33.94 OK (sealed)
PANW | 5 | Fri 2020-02-28 | 30.77 | 35.79 | -14.03% | 3 | 91 days | Fri 2020-05-29 (recovered +11.08% above SMA) | -23.04% on Tue 2020-03-31 | ref 30.77 OK (sealed)
ANET | 6 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
OKTA | 7 | Tue 2021-11-30 | 215.23 | 229.76 | -6.33% | 25 | 759 days | Fri 2023-12-29 (recovered +18.75% above SMA) | -69.47% on Fri 2022-09-30 | ref 215.23 OK (sealed)
LSCC | 8 | Fri 2022-04-29 | 48.04 | 53.86 | -10.80% | 3 | 91 days | Fri 2022-07-29 (recovered +8.52% above SMA) | -12.91% on Thu 2022-06-30 | ref 48.04 OK
FTNT | 9 | Wed 2022-08-31 | 48.69 | 54.58 | -10.78% | 2 | 61 days | Mon 2022-10-31 (recovered +0.72% above SMA) | -11.61% on Fri 2022-09-30 | ref 48.69 OK
LSCC | 10 | Wed 2022-08-31 | 53.90 | 57.08 | -5.56% | 3 | 91 days | Wed 2022-11-30 (recovered +23.57% above SMA) | -15.71% on Mon 2022-10-31 | ref 53.90 OK
FTNT | 11 | Wed 2022-11-30 | 53.16 | 57.57 | -7.66% | 3 | 90 days | Tue 2023-02-28 (recovered +0.76% above SMA) | -15.66% on Fri 2022-12-30 | ref 53.16 OK
PANW | 12 | Fri 2022-12-30 | 69.77 | 83.07 | -16.01% | 2 | 60 days | Tue 2023-02-28 (recovered +9.99% above SMA) | -16.01% on Fri 2022-12-30 | ref 69.77 OK
FTNT | 13 | Thu 2023-08-31 | 60.21 | 60.49 | -0.46% | 5 | 153 days | Wed 2024-01-31 (recovered +8.58% above SMA) | -11.02% on Thu 2023-11-30 | ref 60.21 OK
LSCC | 14 | Tue 2023-10-31 | 55.61 | 70.17 | -20.75% | 4 | 121 days | Thu 2024-02-29 (recovered +5.02% above SMA) | -20.75% on Tue 2023-10-31 | ref 55.61 OK
LSCC | 15 | Tue 2024-04-30 | 68.60 | 74.52 | -7.94% | 16 | 486 days | Fri 2025-08-29 (recovered +13.97% above SMA) | -36.32% on Fri 2024-08-30 | ref 68.60 OK
FTNT | 16 | Fri 2024-05-31 | 59.32 | 61.68 | -3.83% | 3 | 91 days | Fri 2024-08-30 (recovered +20.85% above SMA) | -6.51% on Wed 2024-07-31 | ref 59.32 OK
OKTA | 17 | Fri 2024-08-30 | 78.73 | 83.46 | -5.67% | 5 | 154 days | Fri 2025-01-31 (recovered +12.47% above SMA) | -13.94% on Thu 2024-10-31 | ref 78.73 OK
OKTA | 18 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK
FTNT | 19 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK
PANW | 20 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

Full-window consolidated: 20 verified alerts (2018-01-01 → 2027-01-01), of which 3 began after the joint 50m recovery anchor Fri 2025-08-29 (broken out below); 27 tickers removed by the pass rule gate.

### Of which began after the joint 50m recovery anchor (Fri 2025-08-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
OKTA | 1 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK
FTNT | 2 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK
PANW | 3 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

Post-anchor: 3 verified alerts after Fri 2025-08-29.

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

Ledger window: 2018-01-01 → 2027-01-01 (full window, as required). The joint 200-WEEK recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-22. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
LSCC | 1 | Wed 2018-02-28 | 6.01 | 6.43 | -6.52% | 4 | 121 days | Fri 2018-06-29 (recovered +3.18% above SMA) | -14.92% on Mon 2018-04-30 | ref 6.01 OK (sealed)
LSCC | 2 | Wed 2018-10-31 | 6.01 | 6.42 | -6.40% | 2 | 61 days | Mon 2018-12-31 (recovered +8.62% above SMA) | -7.98% on Fri 2018-11-30 | ref 6.01 OK (sealed)
ANET | 3 | Fri 2019-08-30 | 14.16 | 16.27 | -12.93% | 11 | 336 days | Fri 2020-07-31 (recovered +9.02% above SMA) | -23.23% on Fri 2019-11-29 | ref 14.16 OK (sealed)
PANW | 4 | Fri 2019-08-30 | 33.94 | 34.21 | -0.79% | 2 | 62 days | Thu 2019-10-31 (recovered +8.16% above SMA) | -1.78% on Mon 2019-09-30 | ref 33.94 OK (sealed)
PANW | 5 | Fri 2020-02-28 | 30.77 | 35.79 | -14.03% | 3 | 91 days | Fri 2020-05-29 (recovered +11.08% above SMA) | -23.04% on Tue 2020-03-31 | ref 30.77 OK (sealed)
ANET | 6 | Mon 2020-08-31 | 13.97 | 14.93 | -6.47% | 3 | 91 days | Mon 2020-11-30 (recovered +16.43% above SMA) | -13.24% on Wed 2020-09-30 | ref 13.97 OK (sealed)
OKTA | 7 | Tue 2021-11-30 | 215.23 | 229.76 | -6.33% | 25 | 759 days | Fri 2023-12-29 (recovered +18.75% above SMA) | -69.47% on Fri 2022-09-30 | ref 215.23 OK (sealed)
LSCC | 8 | Fri 2022-04-29 | 48.04 | 53.86 | -10.80% | 3 | 91 days | Fri 2022-07-29 (recovered +8.52% above SMA) | -12.91% on Thu 2022-06-30 | ref 48.04 OK
FTNT | 9 | Wed 2022-08-31 | 48.69 | 54.58 | -10.78% | 2 | 61 days | Mon 2022-10-31 (recovered +0.72% above SMA) | -11.61% on Fri 2022-09-30 | ref 48.69 OK
LSCC | 10 | Wed 2022-08-31 | 53.90 | 57.08 | -5.56% | 3 | 91 days | Wed 2022-11-30 (recovered +23.57% above SMA) | -15.71% on Mon 2022-10-31 | ref 53.90 OK
FTNT | 11 | Wed 2022-11-30 | 53.16 | 57.57 | -7.66% | 3 | 90 days | Tue 2023-02-28 (recovered +0.76% above SMA) | -15.66% on Fri 2022-12-30 | ref 53.16 OK
PANW | 12 | Fri 2022-12-30 | 69.77 | 83.07 | -16.01% | 2 | 60 days | Tue 2023-02-28 (recovered +9.99% above SMA) | -16.01% on Fri 2022-12-30 | ref 69.77 OK
FTNT | 13 | Thu 2023-08-31 | 60.21 | 60.49 | -0.46% | 5 | 153 days | Wed 2024-01-31 (recovered +8.58% above SMA) | -11.02% on Thu 2023-11-30 | ref 60.21 OK
LSCC | 14 | Tue 2023-10-31 | 55.61 | 70.17 | -20.75% | 4 | 121 days | Thu 2024-02-29 (recovered +5.02% above SMA) | -20.75% on Tue 2023-10-31 | ref 55.61 OK
LSCC | 15 | Tue 2024-04-30 | 68.60 | 74.52 | -7.94% | 16 | 486 days | Fri 2025-08-29 (recovered +13.97% above SMA) | -36.32% on Fri 2024-08-30 | ref 68.60 OK
FTNT | 16 | Fri 2024-05-31 | 59.32 | 61.68 | -3.83% | 3 | 91 days | Fri 2024-08-30 (recovered +20.85% above SMA) | -6.51% on Wed 2024-07-31 | ref 59.32 OK
OKTA | 17 | Fri 2024-08-30 | 78.73 | 83.46 | -5.67% | 5 | 154 days | Fri 2025-01-31 (recovered +12.47% above SMA) | -13.94% on Thu 2024-10-31 | ref 78.73 OK
OKTA | 18 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK
FTNT | 19 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK
PANW | 20 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

Full-window consolidated: 20 verified alerts (2018-01-01 → 2027-01-01), of which 3 began after the joint 200W recovery anchor Fri 2025-08-22 (broken out below); 27 tickers removed by the pass rule gate.

### Of which began after the joint 200W recovery anchor (Fri 2025-08-22)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
OKTA | 1 | Tue 2025-09-30 | 91.70 | 92.50 | -0.86% | 8 | 241 days | Fri 2026-05-29 (recovered +36.46% above SMA) | -18.45% on Fri 2026-02-27 | ref 91.70 OK
FTNT | 2 | Fri 2025-11-28 | 81.13 | 85.50 | -5.11% | 6 | 182 days | Fri 2026-05-29 (recovered +48.47% above SMA) | -10.54% on Fri 2026-02-27 | ref 81.13 OK
PANW | 3 | Fri 2026-01-30 | 176.97 | 185.45 | -4.57% | 4 | 119 days | Fri 2026-05-29 (recovered +48.45% above SMA) | -19.25% on Fri 2026-02-27 | ref 176.97 OK

Post-anchor: 3 verified alerts after Fri 2025-08-22.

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
LSCC | 1 | Wed 2018-02-28 | 6.01 | 6.37 | -5.66% | 4 | 121 days | Fri 2018-06-29 (recovered +5.06% above SMA) | -14.28% on Mon 2018-04-30 | ref 6.01 OK (sealed)
LSCC | 2 | Wed 2018-10-31 | 6.01 | 6.23 | -3.56% | 2 | 61 days | Mon 2018-12-31 (recovered +11.56% above SMA) | -5.47% on Fri 2018-11-30 | ref 6.01 OK (sealed)
ANET | 3 | Wed 2020-09-30 | 12.93 | 13.08 | -1.15% | 2 | 61 days | Mon 2020-11-30 (recovered +25.54% above SMA) | -1.42% on Fri 2020-10-30 | ref 12.93 OK (sealed)
OKTA | 4 | Thu 2022-03-31 | 150.96 | 152.52 | -1.02% | 50 | 1520 days | Fri 2026-05-29 (recovered +44.43% above SMA) | -66.10% on Wed 2022-11-30 | ref 150.96 OK
LSCC | 5 | Fri 2024-06-28 | 57.99 | 60.57 | -4.26% | 14 | 427 days | Fri 2025-08-29 (recovered +3.09% above SMA) | -30.09% on Fri 2025-05-30 | ref 57.99 OK

Consolidated 50m: 5 verified alerts across 5 of 32 stocks (27 removed — failed the pass rule).

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA after Fri 2025-08-29.

Post-recovery 50m consolidated: 0 verified alerts after Fri 2025-08-29; 27 tickers removed by the pass rule gate.

## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No 20-month SMA episode has begun on or after 2026-11-29. This table fills automatically the moment any month-end close crosses below.

## Current 20-month status (completed months, fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA. The 200-month SMA spans more than 16 years, so its pre-daily segment (before 2016-11) comes from the Yahoo monthly series — see each ticker's audit/autopsy lines for that segment's verified gaps.

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Thu 2026-12-31 | 337.33 | 272.08 | +23.98% | 223.73 | yes | yes | yes | 89.19 | yes | yes | yes
ALAB | Thu 2026-12-31 | 193.04 | 205.68 | -6.15% | insufficient history (< 51 monthly bars) | NO — BELOW 20m | n/a | n/a | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AMAT | Thu 2026-12-31 | 286.24 | 329.08 | -13.02% | 226.82 | NO — BELOW 20m | yes | yes | 89.05 | yes | yes | yes
AMD | Thu 2026-12-31 | 466.37 | 306.08 | +52.37% | 195.86 | yes | yes | yes | 71.73 | yes | yes | yes
ANET | Thu 2026-12-31 | 228.02 | 146.34 | +55.82% | 96.96 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AVGO | Thu 2026-12-31 | 386.85 | 335.67 | +15.25% | 205.78 | yes | yes | yes | 66.37 | yes | yes | yes
BSY | Thu 2026-12-31 | 35.93 | 41.48 | -13.38% | 44.95 | NO — BELOW 20m | NO — BELOW 50m | NO — 20m BELOW 50m | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CDNS | Thu 2026-12-31 | 268.19 | 326.08 | -17.75% | 280.56 | NO — BELOW 20m | NO — BELOW 50m | yes | 107.56 | yes | yes | yes
CHYM | Thu 2026-12-31 | 32.75 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
CRWD | Thu 2026-12-31 | 269.57 | 151.65 | +77.76% | 96.55 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CSCO | Thu 2026-12-31 | 134.31 | 86.22 | +55.78% | 65.61 | yes | yes | yes | 41.46 | yes | yes | yes
DDOG | Thu 2026-12-31 | 200.73 | 170.82 | +17.51% | 132.54 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
DELL | Thu 2026-12-31 | 357.60 | 239.17 | +49.51% | 145.47 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
ENTG | Thu 2026-12-31 | 139.45 | 113.65 | +22.70% | 107.70 | yes | yes | yes | 53.41 | yes | yes | yes
FTNT | Thu 2026-12-31 | 213.67 | 111.55 | +91.54% | 86.21 | yes | yes | yes | 33.03 | yes | yes | yes
GLW | Thu 2026-12-31 | 102.44 | 114.14 | -10.25% | 67.86 | NO — BELOW 20m | yes | yes | 35.97 | yes | yes | yes
IBM | Thu 2026-12-31 | 279.22 | 263.32 | +6.04% | 209.37 | yes | yes | yes | 144.89 | yes | yes | yes
IOT | Thu 2026-12-31 | 44.67 | 36.73 | +21.61% | 33.29 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
LRCX | Thu 2026-12-31 | 172.29 | 205.70 | -16.24% | 125.13 | NO — BELOW 20m | yes | yes | 44.03 | yes | yes | yes
LSCC | Thu 2026-12-31 | 175.84 | 90.65 | +93.98% | 77.51 | yes | yes | yes | 31.08 | yes | yes | yes
MDB | Thu 2026-12-31 | 281.72 | 311.70 | -9.62% | 302.02 | NO — BELOW 20m | NO — BELOW 50m | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
MSFT | Thu 2026-12-31 | 457.31 | 466.14 | -1.90% | 401.44 | NO — BELOW 20m | yes | yes | 172.61 | yes | yes | yes
MU | Thu 2026-12-31 | 680.03 | 483.27 | +40.71% | 243.32 | yes | yes | yes | 86.54 | yes | yes | yes
NVDA | Thu 2026-12-31 | 134.85 | 183.36 | -26.46% | 116.69 | NO — BELOW 20m | yes | yes | 32.92 | yes | yes | yes
OKTA | Thu 2026-12-31 | 248.97 | 118.67 | +109.79% | 96.26 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
ORCL | Thu 2026-12-31 | 111.04 | 179.69 | -38.20% | 145.22 | NO — BELOW 20m | NO — BELOW 50m | yes | 65.78 | yes | yes | yes
PANW | Thu 2026-12-31 | 514.17 | 245.78 | +109.20% | 181.61 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
PLTR | Thu 2026-12-31 | 210.54 | 156.10 | +34.87% | 79.49 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
SKHY | Thu 2026-12-31 | 115.24 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
TSM | Thu 2026-12-31 | 339.09 | 330.83 | +2.50% | 208.78 | yes | yes | yes | 82.41 | yes | yes | yes
TWLO | Thu 2026-12-31 | 174.38 | 155.53 | +12.12% | 105.05 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
TXN | Thu 2026-12-31 | 283.62 | 226.48 | +25.23% | 198.17 | yes | yes | yes | 108.64 | yes | yes | yes

Rule breaches: 10 — see NO rows above.

