# 200-week SMA episode ledger — passing tickers only (weekly timeframe)

## XLP — Consumer Staples Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 4 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-04-20 | 50.49 | 51.48 | -1.93% | 11 | 77 days | Fri 2018-07-06 (recovered +0.80% above SMA) | -3.95% on Fri 2018-05-18 | ref 50.49 OK (sealed)
2 | Fri 2018-12-21 | 50.18 | 52.58 | -4.57% | 6 | 42 days | Fri 2019-02-01 (recovered +1.05% above SMA) | -4.57% on Fri 2018-12-21 | ref 50.18 OK (sealed)
3 | Fri 2020-03-20 | 50.40 | 55.47 | -9.14% | 3 | 20 days | Thu 2020-04-09 (recovered +4.74% above SMA) | -9.14% on Fri 2020-03-20 | ref 50.40 OK (sealed)
4 | Fri 2023-09-29 | 68.81 | 69.61 | -1.15% | 8 | 56 days | Fri 2023-11-24 (recovered +0.85% above SMA) | -4.46% on Fri 2023-10-27 | ref 68.81 OK

## RSP — Invesco S&P 500 Equal Weight ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 282 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 2 verified alert(s); 2 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-13 | 90.52 | 98.36 | -7.97% | 11 | 77 days | Fri 2020-05-29 (recovered +1.87% above SMA) | -23.70% on Fri 2020-03-20 | ref 90.52 OK (sealed)
2 | Fri 2023-10-27 | 133.66 | 136.56 | -2.12% | 1 | 7 days | Fri 2023-11-03 (recovered +3.59% above SMA) | -2.12% on Fri 2023-10-27 | ref 133.66 OK

## SOXX — iShares Semiconductor ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 303 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 4 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 35.41 | 36.56 | -3.14% | 4 | 28 days | Fri 2022-10-28 (recovered +0.43% above SMA) | -9.65% on Fri 2022-10-14 | ref 35.41 OK
2 | Fri 2022-11-04 | 36.56 | 37.02 | -1.26% | 1 | 7 days | Fri 2022-11-11 (recovered +13.13% above SMA) | -1.26% on Fri 2022-11-04 | ref 36.56 OK
3 | Fri 2025-04-04 | 52.54 | 57.19 | -8.13% | 1 | 7 days | Fri 2025-04-11 (recovered +0.32% above SMA) | -8.13% on Fri 2025-04-04 | ref 52.54 OK
4 | Thu 2025-04-17 | 55.52 | 57.28 | -3.07% | 1 | 8 days | Fri 2025-04-25 (recovered +7.44% above SMA) | -3.07% on Thu 2025-04-17 | ref 55.52 OK

## QQQ — Invesco QQQ Trust

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 331 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 3 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-30 | 267.26 | 272.42 | -1.89% | 3 | 21 days | Fri 2022-10-21 (recovered +0.48% above SMA) | -4.65% on Fri 2022-10-14 | ref 267.26 OK
2 | Fri 2022-11-04 | 264.68 | 275.28 | -3.85% | 1 | 7 days | Fri 2022-11-11 (recovered +4.37% above SMA) | -3.85% on Fri 2022-11-04 | ref 264.68 OK
3 | Fri 2022-12-16 | 274.25 | 278.82 | -1.64% | 4 | 28 days | Fri 2023-01-13 (recovered +0.08% above SMA) | -4.82% on Fri 2022-12-30 | ref 274.25 OK

## ACWI — iShares MSCI ACWI ETF

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/224 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/975 bars deviate > 0.5%
- drift-guard: 223 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 8 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-12-21 | 62.29 | 63.60 | -2.06% | 1 | 7 days | Fri 2018-12-28 (recovered +0.37% above SMA) | -2.06% on Fri 2018-12-21 | ref 62.29 OK (sealed)
2 | Fri 2020-03-13 | 64.02 | 68.79 | -6.94% | 8 | 56 days | Fri 2020-05-08 (recovered +0.22% above SMA) | -19.59% on Fri 2020-03-20 | ref 64.02 OK (sealed)
3 | Fri 2020-05-15 | 67.74 | 69.16 | -2.05% | 1 | 7 days | Fri 2020-05-22 (recovered +0.82% above SMA) | -2.05% on Fri 2020-05-15 | ref 67.74 OK (sealed)
4 | Fri 2022-06-17 | 81.93 | 83.73 | -2.15% | 1 | 7 days | Fri 2022-06-24 (recovered +3.00% above SMA) | -2.15% on Fri 2022-06-17 | ref 81.93 OK
5 | Fri 2022-09-16 | 83.99 | 84.75 | -0.89% | 8 | 56 days | Fri 2022-11-11 (recovered +2.63% above SMA) | -8.68% on Fri 2022-10-14 | ref 83.99 OK
6 | Fri 2022-12-16 | 84.92 | 85.80 | -1.03% | 3 | 21 days | Fri 2023-01-06 (recovered +1.21% above SMA) | -1.23% on Fri 2022-12-30 | ref 84.92 OK
7 | Fri 2023-03-10 | 86.36 | 86.77 | -0.48% | 2 | 14 days | Fri 2023-03-24 (recovered +1.30% above SMA) | -0.48% on Fri 2023-03-10 | ref 86.36 OK
8 | Fri 2023-10-27 | 88.59 | 89.92 | -1.47% | 1 | 7 days | Fri 2023-11-03 (recovered +4.22% above SMA) | -1.47% on Fri 2023-10-27 | ref 88.59 OK

## VTI — Vanguard Total Stock Market ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 304 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 2 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-20 | 115.19 | 135.35 | -14.89% | 3 | 20 days | Thu 2020-04-09 (recovered +2.71% above SMA) | -14.89% on Fri 2020-03-20 | ref 115.19 OK (sealed)
2 | Fri 2022-09-30 | 179.47 | 183.05 | -1.95% | 3 | 21 days | Fri 2022-10-21 (recovered +1.99% above SMA) | -2.23% on Fri 2022-10-14 | ref 179.47 OK

## XLK — Technology Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 0 verified alert(s); 0 noise episode(s) excluded

No week-end close slid below the 200w SMA on or after 2018-01-01.

## SPYM — SPDR Portfolio S&P 500 ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 251 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 1 verified alert(s); 2 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-20 | 27.08 | 30.98 | -12.58% | 3 | 20 days | Thu 2020-04-09 (recovered +5.19% above SMA) | -12.58% on Fri 2020-03-20 | ref 27.08 OK (sealed)

## XLV — Health Care Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 2 verified alert(s); 3 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-20 | 79.09 | 84.25 | -6.12% | 1 | 7 days | Fri 2020-03-27 (recovered +0.80% above SMA) | -6.12% on Fri 2020-03-20 | ref 79.09 OK (sealed)
2 | Fri 2025-05-09 | 132.68 | 136.49 | -2.79% | 15 | 105 days | Fri 2025-08-22 (recovered +1.13% above SMA) | -4.69% on Fri 2025-08-08 | ref 132.68 OK

## XLI — Industrial Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: no sealed baseline for this ticker yet
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 4 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-12-21 | 62.25 | 63.74 | -2.34% | 1 | 7 days | Fri 2018-12-28 (recovered +0.00% above SMA) | -2.34% on Fri 2018-12-21 | no cross-source bar
2 | Fri 2020-03-13 | 62.94 | 71.03 | -11.39% | 12 | 84 days | Fri 2020-06-05 (recovered +4.82% above SMA) | -27.61% on Fri 2020-03-20 | no cross-source bar
3 | Fri 2020-06-12 | 68.82 | 71.41 | -3.62% | 5 | 35 days | Fri 2020-07-17 (recovered +0.45% above SMA) | -7.49% on Fri 2020-06-26 | no cross-source bar
4 | Fri 2022-09-23 | 84.75 | 85.78 | -1.20% | 4 | 28 days | Fri 2022-10-21 (recovered +2.96% above SMA) | -3.49% on Fri 2022-09-30 | ref 84.75 OK

## AAPL — Apple Inc.

- audit: month-end series: 88 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 77/81 bars deviate > 0.5% (e.g. 2007-03-01 yahoo 4.33 vs daily month-end 3.32 (30.44%); 2007-06-01 yahoo 4.95 vs daily month-end 4.36 (13.47%); 2007-09-01 yahoo 6.51 vs daily month-end 5.48 (18.73%); 2007-12-01 yahoo 4.47 vs daily month-end 7.07 (36.88%); 2008-03-01 yahoo 6.74 vs daily month-end 5.12 (31.53%); 2008-06-01 yahoo 6.05 vs daily month-end 5.98 (1.25%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 248 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 0 verified alert(s); 0 noise episode(s) excluded

No week-end close slid below the 200w SMA on or after 2018-01-01.

## AMAT — Applied Materials Inc.

- audit: month-end series: 88 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 80/81 bars deviate > 0.5% (e.g. 2006-12-01 yahoo 18.57 vs daily month-end 18.45 (0.65%); 2007-03-01 yahoo 19.10 vs daily month-end 18.32 (4.26%); 2007-06-01 yahoo 21.36 vs daily month-end 19.87 (7.50%); 2007-09-01 yahoo 18.83 vs daily month-end 20.70 (9.03%); 2007-12-01 yahoo 19.17 vs daily month-end 17.76 (7.94%); 2008-03-01 yahoo 19.81 vs daily month-end 19.51 (1.54%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 248 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 6 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-10-26 | 32.36 | 33.74 | -4.08% | 1 | 7 days | Fri 2018-11-02 (recovered +4.39% above SMA) | -4.08% on Fri 2018-10-26 | ref 32.36 OK (sealed)
2 | Fri 2018-12-07 | 33.64 | 34.07 | -1.26% | 5 | 35 days | Fri 2019-01-11 (recovered +1.47% above SMA) | -11.22% on Fri 2018-12-21 | ref 33.64 OK (sealed)
3 | Fri 2020-03-20 | 37.99 | 43.70 | -13.06% | 1 | 7 days | Fri 2020-03-27 (recovered +2.85% above SMA) | -13.06% on Fri 2020-03-20 | ref 37.99 OK (sealed)
4 | Fri 2020-04-03 | 42.28 | 43.89 | -3.67% | 1 | 6 days | Thu 2020-04-09 (recovered +12.66% above SMA) | -3.67% on Fri 2020-04-03 | ref 42.28 OK (sealed)
5 | Fri 2022-09-23 | 84.29 | 85.39 | -1.28% | 5 | 35 days | Fri 2022-10-28 (recovered +3.59% above SMA) | -13.07% on Fri 2022-10-14 | ref 84.29 OK
6 | Fri 2025-03-28 | 145.06 | 146.65 | -1.08% | 4 | 28 days | Fri 2025-04-25 (recovered +3.28% above SMA) | -13.40% on Fri 2025-04-04 | ref 145.06 OK

## AMD — Advanced Micro Devices Inc.

- audit: month-end series: 88 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 78/81 bars deviate > 0.5% (e.g. 2006-12-01 yahoo 15.07 vs daily month-end 20.35 (25.95%); 2007-03-01 yahoo 14.27 vs daily month-end 13.06 (9.26%); 2007-06-01 yahoo 13.00 vs daily month-end 14.30 (9.09%); 2007-09-01 yahoo 9.76 vs daily month-end 13.20 (26.06%); 2007-12-01 yahoo 7.21 vs daily month-end 7.50 (3.87%); 2008-03-01 yahoo 6.88 vs daily month-end 5.89 (16.81%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 248 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 4 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-23 | 67.96 | 70.86 | -4.09% | 7 | 49 days | Fri 2022-11-11 (recovered +0.02% above SMA) | -21.70% on Fri 2022-10-14 | ref 67.96 OK
2 | Fri 2022-12-09 | 68.59 | 73.36 | -6.51% | 7 | 49 days | Fri 2023-01-27 (recovered +0.68% above SMA) | -13.79% on Fri 2023-01-06 | ref 68.59 OK
3 | Fri 2025-02-07 | 107.56 | 115.42 | -6.81% | 14 | 98 days | Fri 2025-05-16 (recovered +0.40% above SMA) | -26.28% on Fri 2025-04-04 | ref 107.56 OK
4 | Fri 2025-05-23 | 110.31 | 116.79 | -5.55% | 4 | 28 days | Fri 2025-06-20 (recovered +9.62% above SMA) | -5.55% on Fri 2025-05-23 | ref 110.31 OK

## ANET — Arista Networks Inc.

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/149 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/652 bars deviate > 0.5%
- drift-guard: 148 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 3 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-02-28 | 12.07 | 12.28 | -1.74% | 6 | 41 days | Thu 2020-04-09 (recovered +4.93% above SMA) | -17.01% on Fri 2020-03-20 | ref 12.07 OK (sealed)
2 | Fri 2020-09-04 | 13.19 | 13.45 | -1.89% | 5 | 35 days | Fri 2020-10-09 (recovered +4.37% above SMA) | -7.48% on Fri 2020-09-25 | ref 13.19 OK (sealed)
3 | Fri 2020-10-23 | 13.38 | 13.71 | -2.37% | 2 | 14 days | Fri 2020-11-06 (recovered +19.18% above SMA) | -4.99% on Fri 2020-10-30 | ref 13.38 OK (sealed)

## AVGO — Broadcom Inc.

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/207 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/904 bars deviate > 0.5%
- drift-guard: 206 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 1 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-13 | 23.42 | 24.24 | -3.36% | 4 | 27 days | Thu 2020-04-09 (recovered +4.30% above SMA) | -20.77% on Fri 2020-03-20 | ref 23.42 OK (sealed)

## CRWD — CrowdStrike Holdings Inc.

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 300 extra bar(s) in already-seen months (e.g. 2019-06, 2019-07, 2019-08, 2019-09, 2019-10, 2019-11, 2019-12, 2020-01) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 46/90 bars deviate > 0.5% (e.g. 2019-07-29 yahoo 22.00 vs daily month-end 22.27 (1.19%); 2019-09-30 yahoo 15.96 vs daily month-end 14.58 (9.48%); 2019-10-28 yahoo 12.12 vs daily month-end 12.48 (2.83%); 2019-12-30 yahoo 12.69 vs daily month-end 12.47 (1.76%); 2020-03-30 yahoo 14.45 vs daily month-end 13.92 (3.84%); 2020-04-27 yahoo 17.30 vs daily month-end 16.92 (2.29%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/390 bars deviate > 0.5%
- drift-guard: 89 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 2 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2023-06-02 | 37.83 | 38.19 | -0.95% | 2 | 14 days | Fri 2023-06-16 (recovered +1.18% above SMA) | -2.29% on Fri 2023-06-09 | ref 37.83 OK
2 | Fri 2023-06-23 | 35.91 | 38.40 | -6.49% | 10 | 70 days | Fri 2023-09-01 (recovered +2.00% above SMA) | -6.63% on Fri 2023-07-07 | ref 35.91 OK

## CSCO — Cisco Systems Inc.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 440 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 9 verified alert(s); 4 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-02-28 | 39.93 | 40.60 | -1.65% | 6 | 41 days | Thu 2020-04-09 (recovered +0.69% above SMA) | -12.66% on Fri 2020-03-20 | ref 39.93 OK (sealed)
2 | Fri 2020-08-21 | 42.25 | 42.30 | -0.13% | 15 | 105 days | Fri 2020-12-04 (recovered +3.13% above SMA) | -16.04% on Fri 2020-10-30 | ref 42.25 OK (sealed)
3 | Fri 2022-05-20 | 42.94 | 49.14 | -12.62% | 28 | 196 days | Fri 2022-12-02 (recovered +1.47% above SMA) | -18.31% on Fri 2022-09-30 | ref 42.94 OK
4 | Fri 2022-12-09 | 48.46 | 48.99 | -1.07% | 10 | 70 days | Fri 2023-02-17 (recovered +4.15% above SMA) | -4.30% on Fri 2023-01-20 | ref 48.46 OK
5 | Fri 2023-04-21 | 47.03 | 48.51 | -3.06% | 4 | 28 days | Fri 2023-05-19 (recovered +1.66% above SMA) | -4.49% on Fri 2023-05-05 | ref 47.03 OK
6 | Fri 2023-11-17 | 47.76 | 48.94 | -2.42% | 4 | 28 days | Fri 2023-12-15 (recovered +1.84% above SMA) | -2.42% on Fri 2023-11-17 | ref 47.76 OK
7 | Fri 2024-02-16 | 48.44 | 49.43 | -2.01% | 5 | 35 days | Fri 2024-03-22 (recovered +0.40% above SMA) | -2.22% on Fri 2024-03-01 | ref 48.44 OK
8 | Fri 2024-04-05 | 48.55 | 49.60 | -2.11% | 20 | 140 days | Fri 2024-08-23 (recovered +1.40% above SMA) | -8.94% on Fri 2024-08-09 | ref 48.55 OK
9 | Fri 2024-09-06 | 48.50 | 50.17 | -3.33% | 2 | 14 days | Fri 2024-09-20 (recovered +3.39% above SMA) | -3.33% on Fri 2024-09-06 | ref 48.50 OK

## DELL — Dell Technologies Inc.

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/123 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/537 bars deviate > 0.5%
- drift-guard: 122 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 2 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-23 | 35.52 | 37.32 | -4.82% | 5 | 35 days | Fri 2022-10-28 (recovered +4.39% above SMA) | -8.49% on Fri 2022-09-30 | ref 35.52 OK
2 | Fri 2023-03-10 | 36.72 | 38.71 | -5.15% | 3 | 21 days | Fri 2023-03-31 (recovered +3.66% above SMA) | -5.15% on Fri 2023-03-10 | ref 36.72 OK

## IBM — International Business Machines Corp.

- audit: month-end series: 180 calendar gaps > 45d (e.g. 1962-01-01 -> 1962-04-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 75/81 bars deviate > 0.5% (e.g. 2007-01-01 yahoo 90.11 vs daily month-end 94.79 (4.93%); 2007-04-01 yahoo 100.62 vs daily month-end 97.72 (2.97%); 2007-07-01 yahoo 112.62 vs daily month-end 105.78 (6.46%); 2007-10-01 yahoo 103.35 vs daily month-end 111.01 (6.91%); 2008-01-01 yahoo 110.08 vs daily month-end 102.40 (7.50%); 2008-04-01 yahoo 113.32 vs daily month-end 115.39 (1.80%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 340 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 9 verified alert(s); 2 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2018-02-02 | 152.04 | 152.81 | -0.51% | 5 | 35 days | Fri 2018-03-09 (recovered +0.24% above SMA) | -6.33% on Fri 2018-02-09 | ref 152.04 OK (sealed)
2 | Fri 2018-03-23 | 142.34 | 151.64 | -6.13% | 69 | 483 days | Fri 2019-07-19 (recovered +1.30% above SMA) | -26.86% on Fri 2018-12-21 | ref 142.34 OK (sealed)
3 | Fri 2019-08-02 | 140.77 | 141.30 | -0.37% | 27 | 189 days | Fri 2020-02-07 (recovered +3.80% above SMA) | -12.19% on Fri 2019-08-23 | ref 140.77 OK (sealed)
4 | Fri 2020-02-28 | 124.43 | 141.22 | -11.89% | 60 | 420 days | Fri 2021-04-23 (recovered +4.62% above SMA) | -35.18% on Fri 2020-03-20 | ref 124.43 OK (sealed)
5 | Fri 2021-10-22 | 122.26 | 129.27 | -5.43% | 9 | 62 days | Thu 2021-12-23 (recovered +2.12% above SMA) | -9.79% on Fri 2021-11-26 | ref 122.26 OK (sealed)
6 | Fri 2022-02-18 | 124.35 | 127.34 | -2.35% | 4 | 28 days | Fri 2022-03-18 (recovered +1.31% above SMA) | -2.50% on Fri 2022-03-11 | ref 124.35 OK
7 | Fri 2022-09-23 | 122.71 | 127.01 | -3.38% | 4 | 28 days | Fri 2022-10-21 (recovered +2.14% above SMA) | -6.46% on Fri 2022-10-07 | ref 122.71 OK
8 | Fri 2023-03-10 | 125.45 | 128.27 | -2.20% | 3 | 21 days | Fri 2023-03-31 (recovered +2.19% above SMA) | -3.55% on Fri 2023-03-17 | ref 125.45 OK
9 | Fri 2023-04-14 | 128.14 | 128.30 | -0.12% | 6 | 42 days | Fri 2023-05-26 (recovered +0.74% above SMA) | -4.11% on Fri 2023-05-12 | ref 128.14 OK

## LRCX — Lam Research Corp.

- audit: month-end series: 90 calendar gaps > 45d (e.g. 1984-05-01 -> 1984-08-01)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 77/81 bars deviate > 0.5% (e.g. 2006-11-01 yahoo 4.58 vs daily month-end 5.26 (12.91%); 2007-02-01 yahoo 5.38 vs daily month-end 4.47 (20.42%); 2007-05-01 yahoo 5.78 vs daily month-end 5.37 (7.67%); 2007-08-01 yahoo 5.02 vs daily month-end 5.36 (6.40%); 2007-11-01 yahoo 3.84 vs daily month-end 4.59 (16.27%); 2008-02-01 yahoo 4.08 vs daily month-end 4.02 (1.49%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 250 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 3 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-23 | 38.06 | 39.87 | -4.55% | 5 | 35 days | Fri 2022-10-28 (recovered +0.30% above SMA) | -21.62% on Fri 2022-10-14 | ref 38.06 OK
2 | Fri 2025-04-04 | 59.09 | 65.31 | -9.52% | 1 | 7 days | Fri 2025-04-11 (recovered +3.30% above SMA) | -9.52% on Fri 2025-04-04 | ref 59.09 OK
3 | Thu 2025-04-17 | 63.76 | 65.34 | -2.41% | 1 | 8 days | Fri 2025-04-25 (recovered +9.24% above SMA) | -2.41% on Thu 2025-04-17 | ref 63.76 OK

## MSFT — Microsoft Corp.

- audit: month-end series: 83 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 78/81 bars deviate > 0.5% (e.g. 2006-12-01 yahoo 28.17 vs daily month-end 29.86 (5.66%); 2007-03-01 yahoo 30.69 vs daily month-end 27.87 (10.12%); 2007-06-01 yahoo 28.73 vs daily month-end 29.47 (2.51%); 2007-09-01 yahoo 33.60 vs daily month-end 29.46 (14.05%); 2007-12-01 yahoo 27.20 vs daily month-end 35.60 (23.60%); 2008-06-01 yahoo 27.29 vs daily month-end 27.51 (0.80%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 243 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 3 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2026-03-27 | 356.77 | 378.24 | -5.68% | 3 | 21 days | Fri 2026-04-17 (recovered +11.20% above SMA) | -5.68% on Fri 2026-03-27 | ref 356.77 OK
2 | Thu 2026-06-18 | 379.40 | 386.61 | -1.86% | 2 | 14 days | Thu 2026-07-02 (recovered +0.69% above SMA) | -3.66% on Fri 2026-06-26 | ref 379.40 OK
3 | Fri 2026-07-24 | 381.70 | 389.87 | -2.10% | 1 | 7 days | Fri 2026-07-31 (recovered +18.84% above SMA) | -2.10% on Fri 2026-07-24 | ref 381.70 OK

## MU — Micron Technology Inc.

- audit: month-end series: 88 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 78/81 bars deviate > 0.5% (e.g. 2006-12-01 yahoo 11.86 vs daily month-end 13.96 (15.04%); 2007-03-01 yahoo 12.18 vs daily month-end 12.08 (0.83%); 2007-06-01 yahoo 11.45 vs daily month-end 12.53 (8.62%); 2007-09-01 yahoo 8.32 vs daily month-end 11.10 (25.05%); 2007-12-01 yahoo 7.52 vs daily month-end 7.25 (3.72%); 2008-03-01 yahoo 8.07 vs daily month-end 5.97 (35.18%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 248 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 9 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-20 | 36.11 | 37.52 | -3.76% | 1 | 7 days | Fri 2020-03-27 (recovered +15.40% above SMA) | -3.76% on Fri 2020-03-20 | ref 36.11 OK (sealed)
2 | Fri 2022-06-17 | 55.75 | 59.02 | -5.54% | 3 | 21 days | Fri 2022-07-08 (recovered +0.01% above SMA) | -9.17% on Fri 2022-07-01 | ref 55.75 OK
3 | Fri 2022-08-26 | 57.63 | 59.81 | -3.64% | 11 | 77 days | Fri 2022-11-11 (recovered +2.76% above SMA) | -16.74% on Fri 2022-09-30 | ref 57.63 OK
4 | Fri 2022-11-18 | 58.58 | 60.96 | -3.90% | 10 | 70 days | Fri 2023-01-27 (recovered +3.49% above SMA) | -18.52% on Fri 2022-12-30 | ref 58.58 OK
5 | Fri 2023-02-10 | 59.82 | 61.90 | -3.36% | 11 | 77 days | Fri 2023-04-28 (recovered +1.96% above SMA) | -11.70% on Fri 2023-03-10 | ref 59.82 OK
6 | Fri 2023-05-05 | 61.23 | 63.23 | -3.17% | 2 | 14 days | Fri 2023-05-19 (recovered +7.47% above SMA) | -3.78% on Fri 2023-05-12 | ref 61.23 OK
7 | Fri 2023-06-30 | 63.11 | 64.13 | -1.59% | 3 | 21 days | Fri 2023-07-21 (recovered +2.04% above SMA) | -5.51% on Fri 2023-07-07 | ref 63.11 OK
8 | Fri 2023-08-11 | 64.37 | 64.70 | -0.51% | 3 | 21 days | Fri 2023-09-01 (recovered +8.31% above SMA) | -1.87% on Fri 2023-08-18 | ref 64.37 OK
9 | Fri 2025-04-04 | 64.72 | 80.07 | -19.17% | 4 | 28 days | Fri 2025-05-02 (recovered +0.94% above SMA) | -19.17% on Fri 2025-04-04 | ref 64.72 OK

## NVDA — NVIDIA Corp.

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 333 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 1 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-23 | 12.52 | 12.73 | -1.64% | 5 | 35 days | Fri 2022-10-28 (recovered +6.88% above SMA) | -12.60% on Fri 2022-10-14 | ref 12.52 OK

## ORCL — Oracle Corp.

- audit: month-end series: 83 calendar gaps > 45d (e.g. 1986-03-01 -> 1986-06-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 75/81 bars deviate > 0.5% (e.g. 2006-12-01 yahoo 16.43 vs daily month-end 17.14 (4.14%); 2007-03-01 yahoo 19.38 vs daily month-end 18.13 (6.89%); 2007-06-01 yahoo 20.28 vs daily month-end 19.71 (2.89%); 2007-09-01 yahoo 20.18 vs daily month-end 21.65 (6.79%); 2007-12-01 yahoo 18.80 vs daily month-end 22.58 (16.74%); 2008-03-01 yahoo 22.84 vs daily month-end 19.56 (16.77%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 243 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 6 verified alert(s); 0 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-03-06 | 47.37 | 48.04 | -1.40% | 3 | 21 days | Fri 2020-03-27 (recovered +3.46% above SMA) | -5.12% on Fri 2020-03-20 | ref 47.37 OK (sealed)
2 | Fri 2022-09-23 | 64.55 | 65.50 | -1.45% | 4 | 28 days | Fri 2022-10-21 (recovered +10.35% above SMA) | -6.85% on Fri 2022-09-30 | ref 64.55 OK
3 | Fri 2026-04-10 | 138.09 | 139.53 | -1.03% | 1 | 7 days | Fri 2026-04-17 (recovered +24.98% above SMA) | -1.03% on Fri 2026-04-10 | ref 138.09 OK
4 | Thu 2026-07-02 | 140.27 | 146.07 | -3.97% | 6 | 43 days | Fri 2026-08-14 (recovered +1.61% above SMA) | -21.74% on Fri 2026-07-24 | ref 140.27 OK
5 | Fri 2026-08-21 | 146.47 | 148.50 | -1.37% | 1 | 7 days | Fri 2026-08-28 (recovered +1.33% above SMA) | -1.37% on Fri 2026-08-21 | ref 146.47 OK
6 | Fri 2026-09-18 | 147.61 | 149.98 | -1.58% | 11 | 70 days so far | ONGOING as of Fri 2026-11-27 | -33.42% on Fri 2026-11-20 | ref 147.61 OK

## PLTR — Palantir Technologies Inc.

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 247 extra bar(s) in already-seen months (e.g. 2020-10, 2020-11, 2020-12, 2021-01, 2021-02, 2021-03, 2021-04, 2021-05) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 41/75 bars deviate > 0.5% (e.g. 2020-09-28 yahoo 9.20 vs daily month-end 9.50 (3.16%); 2020-11-30 yahoo 23.85 vs daily month-end 27.11 (12.03%); 2021-03-29 yahoo 23.07 vs daily month-end 23.29 (0.94%); 2021-05-31 yahoo 24.03 vs daily month-end 22.95 (4.71%); 2021-06-28 yahoo 24.44 vs daily month-end 26.36 (7.28%); 2021-08-30 yahoo 26.64 vs daily month-end 26.34 (1.14%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/322 bars deviate > 0.5%
- drift-guard: 74 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 0 verified alert(s); 0 noise episode(s) excluded

No week-end close slid below the 200w SMA on or after 2018-01-01.

## SKHY — SKHY (as provided by user)

- audit: daily, week-end and month-end series clean (monotonic, no gaps)
- autopsy: yahoo monthly series has 94 extra bar(s) in already-seen months (e.g. 2026-07, 2026-08, 2026-09, 2026-10, 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/5 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/21 bars deviate > 0.5%
- drift-guard: 4 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2026-07-10 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 0 verified alert(s); 0 noise episode(s) excluded

Insufficient history for the 200w SMA (21 completed weekly bars; need 200+).

## TSM — Taiwan Semiconductor Manufacturing ADR

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2006-10-01 -> 2006-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/241 bars deviate > 0.5%
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 348 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 4 verified alert(s); 1 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-09-16 | 77.89 | 80.03 | -2.67% | 9 | 63 days | Fri 2022-11-18 (recovered +0.95% above SMA) | -23.39% on Fri 2022-10-28 | ref 77.89 OK
2 | Fri 2022-11-25 | 81.40 | 81.71 | -0.38% | 7 | 49 days | Fri 2023-01-13 (recovered +4.42% above SMA) | -9.91% on Fri 2022-12-30 | ref 81.40 OK
3 | Fri 2023-04-21 | 85.37 | 86.58 | -1.39% | 4 | 28 days | Fri 2023-05-19 (recovered +5.83% above SMA) | -4.37% on Fri 2023-05-12 | ref 85.37 OK
4 | Fri 2023-09-08 | 89.64 | 91.68 | -2.22% | 9 | 63 days | Fri 2023-11-10 (recovered +4.56% above SMA) | -7.37% on Fri 2023-10-27 | ref 89.64 OK

## TXN — Texas Instruments Inc.

- audit: month-end series: 88 calendar gaps > 45d (e.g. 1984-12-01 -> 1985-03-01)
- autopsy: yahoo monthly vs daily-derived month-end overlap: 76/81 bars deviate > 0.5% (e.g. 2006-12-01 yahoo 30.96 vs daily month-end 28.80 (7.50%); 2007-03-01 yahoo 35.36 vs daily month-end 30.10 (17.48%); 2007-06-01 yahoo 34.24 vs daily month-end 37.63 (9.01%); 2007-09-01 yahoo 31.57 vs daily month-end 36.59 (13.72%); 2007-12-01 yahoo 29.96 vs daily month-end 33.40 (10.30%); 2008-03-01 yahoo 32.48 vs daily month-end 28.27 (14.89%))
- autopsy: yahoo weekly series has 1 extra bar(s) in already-seen weeks (e.g. 2026-W48) — not one bar per week; excluded in favour of daily-derived week-ends
- autopsy: yahoo weekly vs daily-derived week-end overlap: 0/1044 bars deviate > 0.5%
- drift-guard: 248 sealed baseline bar(s) visible, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27

### 200-week SMA episode ledger 2018-01-01 to 2026-11-27: 8 verified alert(s); 3 noise episode(s) excluded

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2023-09-15 | 162.62 | 163.39 | -0.47% | 13 | 91 days | Fri 2023-12-15 (recovered +2.08% above SMA) | -12.88% on Fri 2023-10-27 | ref 162.62 OK
2 | Fri 2024-01-05 | 165.10 | 165.94 | -0.50% | 2 | 14 days | Fri 2024-01-19 (recovered +4.23% above SMA) | -0.82% on Fri 2024-01-12 | ref 165.10 OK
3 | Fri 2024-01-26 | 164.09 | 166.93 | -1.70% | 5 | 35 days | Fri 2024-03-01 (recovered +1.64% above SMA) | -4.80% on Fri 2024-02-02 | ref 164.09 OK
4 | Fri 2024-04-05 | 167.50 | 169.65 | -1.27% | 3 | 21 days | Fri 2024-04-26 (recovered +4.21% above SMA) | -6.09% on Fri 2024-04-19 | ref 167.50 OK
5 | Fri 2025-03-14 | 176.42 | 178.68 | -1.27% | 1 | 7 days | Fri 2025-03-21 (recovered +0.19% above SMA) | -1.27% on Fri 2025-03-14 | ref 176.42 OK
6 | Fri 2025-03-28 | 176.33 | 178.59 | -1.26% | 7 | 49 days | Fri 2025-05-16 (recovered +6.09% above SMA) | -17.17% on Fri 2025-04-11 | ref 176.33 OK
7 | Fri 2025-10-10 | 171.70 | 177.72 | -3.39% | 8 | 56 days | Fri 2025-12-05 (recovered +3.05% above SMA) | -10.09% on Fri 2025-11-14 | ref 171.70 OK
8 | Fri 2025-12-19 | 176.29 | 177.27 | -0.55% | 2 | 14 days | Fri 2026-01-02 (recovered +0.11% above SMA) | -0.55% on Fri 2025-12-19 | ref 176.29 OK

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

## Consolidated 200-week SMA episode ledger (2018-01-01 → 2026-11-27) — passing tickers only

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

Consolidated: 41 verified alerts across 13 of 28 tickers (15 removed — failed the pass rule: price above the 20m > 50m > 200m monthly stack + last 2 monthly bars green for stocks), 13 noise episode(s) excluded (noise table unfiltered, informational). Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars.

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

## Current 200-week status (completed weeks, fresh data at run time)

Rule check per ticker: the established pass rule gate (price above the 20m/50m/200m monthly SMAs; stocks additionally with the last 2 completed monthly bars green). The 200w column is the weekly-timeframe SMA over the last 200 completed week-end closes.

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

