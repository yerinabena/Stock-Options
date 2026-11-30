# 20-month SMA episode ledger — 10 ETFs (post-50m-recovery, rolling)

Window: 2018-01-01 to 2026-11-30. Same episode format and
de-noise rule as the 50-month ETF ledger and the 20-month stock ledger.
Crossing = month-end close falls below its 20-month SMA after being at or
above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below
for 2+ month-ends. Month-end closes derived from the validated Yahoo daily
series; Yahoo monthly bars only for pre-daily history, autopsied in overlap.
Post-recovery anchor per ETF = latest recovery among its VERIFIED 50m
episodes only (de-noise rule: depth <= -1% OR 2+ months below; noise
episodes are excluded) in the consolidated 50-month SMA episode ledger
(2018-01-01 -> 2026-11-29); an ongoing 50m episode still blocks the
anchor; ETFs never breached their 50m SMA keep the full window from
2018-01-01.

## XLP — Consumer Staples Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: XLP: 50m episodes since 2018-01-01 = 4 (4 verified after de-noise, 0 ongoing); last verified 50m recovery = Thu 2023-11-30; 20m ledger counted from Thu 2023-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 9 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 53.41 | 54.38 | -1.79% | 8 | 245 days | Wed 2018-10-31 (recovered +1.57% above SMA) | -7.88% on Thu 2018-05-31 | ref 53.41 OK (sealed)
2 | Mon 2018-12-31 | 50.78 | 54.02 | -6.00% | 2 | 59 days | Thu 2019-02-28 (recovered +0.95% above SMA) | -6.00% on Mon 2018-12-31 | ref 50.78 OK (sealed)
3 | Tue 2020-03-31 | 54.47 | 57.42 | -5.13% | 1 | 30 days | Thu 2020-04-30 (recovered +1.07% above SMA) | -5.13% on Tue 2020-03-31 | ref 54.47 OK (sealed)
4 | Fri 2022-09-30 | 66.73 | 71.93 | -7.23% | 1 | 31 days | Mon 2022-10-31 (recovered +0.47% above SMA) | -7.23% on Fri 2022-09-30 | ref 66.73 OK
5 | Tue 2023-02-28 | 72.03 | 73.34 | -1.79% | 1 | 31 days | Fri 2023-03-31 (recovered +1.64% above SMA) | -1.79% on Tue 2023-02-28 | ref 72.03 OK
6 | Wed 2023-05-31 | 72.67 | 73.96 | -1.74% | 1 | 30 days | Fri 2023-06-30 (recovered +0.09% above SMA) | -1.74% on Wed 2023-05-31 | ref 72.67 OK
7 | Thu 2023-08-31 | 72.76 | 74.16 | -1.88% | 5 | 153 days | Wed 2024-01-31 (recovered +0.13% above SMA) | -7.61% on Tue 2023-10-31 | ref 72.76 OK
8 | Tue 2025-09-30 | 78.37 | 79.69 | -1.66% | 4 | 122 days | Fri 2026-01-30 (recovered +3.93% above SMA) | -4.39% on Fri 2025-10-31 | ref 78.37 OK
9 | Wed 2026-09-30 | 80.60 | 81.95 | -1.65% | 1 | 30 days | Fri 2026-10-30 (recovered +8.69% above SMA) | -1.65% on Wed 2026-09-30 | ref 80.60 OK

## RSP — Invesco S&P 500 Equal Weight ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 282 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: RSP: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2020-05-29; 20m ledger counted from Fri 2020-05-29

### 20-month SMA episode ledger 2018-01-01 to date: 6 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 91.40 | 99.27 | -7.92% | 1 | 31 days | Thu 2019-01-31 (recovered +0.69% above SMA) | -7.92% on Mon 2018-12-31 | ref 91.40 OK (sealed)
2 | Fri 2019-05-31 | 100.69 | 101.78 | -1.07% | 1 | 28 days | Fri 2019-06-28 (recovered +5.34% above SMA) | -1.07% on Fri 2019-05-31 | ref 100.69 OK (sealed)
3 | Fri 2020-02-28 | 103.47 | 105.69 | -2.10% | 5 | 154 days | Fri 2020-07-31 (recovered +2.55% above SMA) | -19.71% on Tue 2020-03-31 | ref 103.47 OK (sealed)
4 | Thu 2022-06-30 | 134.23 | 146.70 | -8.50% | 7 | 215 days | Tue 2023-01-31 (recovered +1.93% above SMA) | -14.32% on Fri 2022-09-30 | ref 134.23 OK
5 | Tue 2023-02-28 | 146.60 | 148.65 | -1.38% | 4 | 122 days | Fri 2023-06-30 (recovered +1.96% above SMA) | -5.14% on Wed 2023-05-31 | ref 146.60 OK
6 | Fri 2023-09-29 | 141.69 | 145.50 | -2.62% | 2 | 62 days | Thu 2023-11-30 (recovered +2.91% above SMA) | -6.05% on Tue 2023-10-31 | ref 141.69 OK

## SOXX — iShares Semiconductor ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 303 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: SOXX: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 5 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 18.11 | 18.56 | -2.44% | 3 | 92 days | Thu 2019-01-31 (recovered +1.06% above SMA) | -7.51% on Mon 2018-12-31 | ref 18.11 OK (sealed)
2 | Fri 2019-05-31 | 19.61 | 19.90 | -1.44% | 1 | 28 days | Fri 2019-06-28 (recovered +10.00% above SMA) | -1.44% on Fri 2019-05-31 | ref 19.61 OK (sealed)
3 | Fri 2022-04-29 | 44.53 | 47.98 | -7.20% | 11 | 336 days | Fri 2023-03-31 (recovered +4.87% above SMA) | -27.28% on Fri 2022-09-30 | ref 44.53 OK
4 | Fri 2023-04-28 | 45.79 | 46.80 | -2.15% | 1 | 33 days | Wed 2023-05-31 (recovered +12.76% above SMA) | -2.15% on Fri 2023-04-28 | ref 45.79 OK
5 | Mon 2025-03-31 | 62.72 | 68.89 | -8.95% | 3 | 91 days | Mon 2025-06-30 (recovered +11.41% above SMA) | -11.33% on Wed 2025-04-30 | ref 62.72 OK

## QQQ — Invesco QQQ Trust

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 331 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: QQQ: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Tue 2023-01-31; 20m ledger counted from Tue 2023-01-31

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 154.26 | 160.93 | -4.14% | 1 | 31 days | Thu 2019-01-31 (recovered +3.63% above SMA) | -4.14% on Mon 2018-12-31 | ref 154.26 OK (sealed)
2 | Fri 2022-04-29 | 313.25 | 340.03 | -7.88% | 13 | 397 days | Wed 2023-05-31 (recovered +7.88% above SMA) | -21.35% on Fri 2022-09-30 | ref 313.25 OK

## ACWI — iShares MSCI ACWI ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 223 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: ACWI: 50m episodes since 2018-01-01 = 2 (2 verified after de-noise, 0 ongoing); last verified 50m recovery = Wed 2022-11-30; 20m ledger counted from Wed 2022-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 68.74 | 70.14 | -1.99% | 4 | 120 days | Thu 2019-02-28 (recovered +0.16% above SMA) | -8.94% on Mon 2018-12-31 | ref 68.74 OK (sealed)
2 | Fri 2019-05-31 | 70.09 | 71.58 | -2.08% | 1 | 28 days | Fri 2019-06-28 (recovered +2.73% above SMA) | -2.08% on Fri 2019-05-31 | ref 70.09 OK (sealed)
3 | Fri 2020-02-28 | 72.26 | 72.88 | -0.85% | 3 | 91 days | Fri 2020-05-29 (recovered +0.32% above SMA) | -13.51% on Tue 2020-03-31 | ref 72.26 OK (sealed)
4 | Fri 2022-04-29 | 91.73 | 96.30 | -4.74% | 14 | 427 days | Fri 2023-06-30 (recovered +4.47% above SMA) | -19.30% on Fri 2022-09-30 | ref 91.73 OK

## VTI — Vanguard Total Stock Market ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 304 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: VTI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Thu 2020-04-30; 20m ledger counted from Thu 2020-04-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 127.63 | 136.29 | -6.35% | 1 | 31 days | Thu 2019-01-31 (recovered +1.10% above SMA) | -6.35% on Mon 2018-12-31 | ref 127.63 OK (sealed)
2 | Tue 2020-03-31 | 128.91 | 147.40 | -12.55% | 2 | 59 days | Fri 2020-05-29 (recovered +4.28% above SMA) | -12.55% on Tue 2020-03-31 | ref 128.91 OK (sealed)
3 | Fri 2022-04-29 | 206.88 | 212.68 | -2.73% | 14 | 427 days | Fri 2023-06-30 (recovered +5.71% above SMA) | -16.92% on Fri 2022-09-30 | ref 206.88 OK

## XLK — Technology Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: XLK: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 2 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 30.99 | 32.63 | -5.01% | 1 | 31 days | Thu 2019-01-31 (recovered +0.82% above SMA) | -5.01% on Mon 2018-12-31 | ref 30.99 OK (sealed)
2 | Fri 2022-04-29 | 70.71 | 72.03 | -1.84% | 11 | 336 days | Fri 2023-03-31 (recovered +3.92% above SMA) | -19.12% on Fri 2022-09-30 | ref 70.71 OK

## SPYM — SPDR Portfolio S&P 500 ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 251 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: SPYM: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s); 0 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Mon 2018-12-31 | 29.21 | 31.08 | -6.03% | 1 | 31 days | Thu 2019-01-31 (recovered +1.40% above SMA) | -6.03% on Mon 2018-12-31 | ref 29.21 OK (sealed)
2 | Tue 2020-03-31 | 30.25 | 33.91 | -10.80% | 1 | 30 days | Thu 2020-04-30 (recovered +0.59% above SMA) | -10.80% on Tue 2020-03-31 | ref 30.25 OK (sealed)
3 | Fri 2022-04-29 | 48.45 | 48.61 | -0.33% | 13 | 397 days | Wed 2023-05-31 (recovered +0.49% above SMA) | -15.54% on Fri 2022-09-30 | ref 48.45 OK

## XLV — Health Care Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: 334 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: XLV: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2025-08-29; 20m ledger counted from Fri 2025-08-29

### 20-month SMA episode ledger 2018-01-01 to date: 7 verified alert(s); 1 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Tue 2020-03-31 | 88.58 | 92.53 | -4.27% | 1 | 30 days | Thu 2020-04-30 (recovered +7.38% above SMA) | -4.27% on Tue 2020-03-31 | ref 88.58 OK (sealed)
2 | Wed 2022-08-31 | 124.76 | 128.02 | -2.55% | 2 | 61 days | Mon 2022-10-31 (recovered +2.64% above SMA) | -5.62% on Fri 2022-09-30 | ref 124.76 OK
3 | Tue 2023-02-28 | 127.17 | 131.72 | -3.46% | 2 | 59 days | Fri 2023-04-28 (recovered +1.54% above SMA) | -3.46% on Tue 2023-02-28 | ref 127.17 OK
4 | Wed 2023-05-31 | 127.83 | 131.53 | -2.81% | 1 | 30 days | Fri 2023-06-30 (recovered +0.95% above SMA) | -2.81% on Wed 2023-05-31 | ref 127.83 OK
5 | Fri 2023-09-29 | 128.74 | 131.19 | -1.87% | 2 | 62 days | Thu 2023-11-30 (recovered +0.52% above SMA) | -4.87% on Tue 2023-10-31 | ref 128.74 OK
6 | Tue 2024-12-31 | 137.57 | 140.22 | -1.89% | 1 | 31 days | Fri 2025-01-31 (recovered +4.04% above SMA) | -1.89% on Tue 2024-12-31 | ref 137.57 OK
7 | Wed 2025-04-30 | 140.47 | 142.93 | -1.72% | 6 | 184 days | Fri 2025-10-31 (recovered +0.48% above SMA) | -9.17% on Thu 2025-07-31 | ref 140.47 OK

## XLI — Industrial Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/121 bars deviate > 0.5%
- drift-guard: no sealed baseline for this ticker yet
- cross-source coverage: 2021-11-29 to 2026-11-27
- 50m recovery anchor: XLI: 50m episodes since 2018-01-01 = 2 (2 verified after de-noise, 0 ongoing); last verified 50m recovery = Mon 2022-10-31; 20m ledger counted from Mon 2022-10-31

### 20-month SMA episode ledger 2018-01-01 to date: 5 verified alert(s); 2 noise episode(s) excluded

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 69.88 | 72.39 | -3.47% | 4 | 120 days | Thu 2019-02-28 (recovered +4.16% above SMA) | -11.36% on Mon 2018-12-31 | no cross-source bar
2 | Fri 2019-05-31 | 72.05 | 74.16 | -2.84% | 1 | 28 days | Fri 2019-06-28 (recovered +3.99% above SMA) | -2.84% on Fri 2019-05-31 | no cross-source bar
3 | Fri 2020-02-28 | 73.08 | 75.86 | -3.67% | 6 | 185 days | Mon 2020-08-31 (recovered +4.64% above SMA) | -21.29% on Tue 2020-03-31 | no cross-source bar
4 | Fri 2022-04-29 | 95.14 | 96.41 | -1.32% | 7 | 215 days | Wed 2022-11-30 (recovered +3.03% above SMA) | -15.79% on Fri 2022-09-30 | ref 95.14 OK
5 | Wed 2023-05-31 | 96.85 | 97.92 | -1.09% | 1 | 30 days | Fri 2023-06-30 (recovered +9.44% above SMA) | -1.09% on Wed 2023-05-31 | ref 96.85 OK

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

Passing (included in all consolidated tables): XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI.

## All 10 ETFs — consolidated 20-month SMA episode ledger (2018-01-01 → 2026-11-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | 1 | Wed 2018-02-28 | 53.41 | 54.38 | -1.79% | 8 | 245 days | Wed 2018-10-31 (recovered +1.57% above SMA) | -7.88% on Thu 2018-05-31 | ref 53.41 OK (sealed)
ACWI | 2 | Wed 2018-10-31 | 68.74 | 70.14 | -1.99% | 4 | 120 days | Thu 2019-02-28 (recovered +0.16% above SMA) | -8.94% on Mon 2018-12-31 | ref 68.74 OK (sealed)
SOXX | 3 | Wed 2018-10-31 | 18.11 | 18.56 | -2.44% | 3 | 92 days | Thu 2019-01-31 (recovered +1.06% above SMA) | -7.51% on Mon 2018-12-31 | ref 18.11 OK (sealed)
XLI | 4 | Wed 2018-10-31 | 69.88 | 72.39 | -3.47% | 4 | 120 days | Thu 2019-02-28 (recovered +4.16% above SMA) | -11.36% on Mon 2018-12-31 | no cross-source bar
QQQ | 5 | Mon 2018-12-31 | 154.26 | 160.93 | -4.14% | 1 | 31 days | Thu 2019-01-31 (recovered +3.63% above SMA) | -4.14% on Mon 2018-12-31 | ref 154.26 OK (sealed)
RSP | 6 | Mon 2018-12-31 | 91.40 | 99.27 | -7.92% | 1 | 31 days | Thu 2019-01-31 (recovered +0.69% above SMA) | -7.92% on Mon 2018-12-31 | ref 91.40 OK (sealed)
SPYM | 7 | Mon 2018-12-31 | 29.21 | 31.08 | -6.03% | 1 | 31 days | Thu 2019-01-31 (recovered +1.40% above SMA) | -6.03% on Mon 2018-12-31 | ref 29.21 OK (sealed)
VTI | 8 | Mon 2018-12-31 | 127.63 | 136.29 | -6.35% | 1 | 31 days | Thu 2019-01-31 (recovered +1.10% above SMA) | -6.35% on Mon 2018-12-31 | ref 127.63 OK (sealed)
XLK | 9 | Mon 2018-12-31 | 30.99 | 32.63 | -5.01% | 1 | 31 days | Thu 2019-01-31 (recovered +0.82% above SMA) | -5.01% on Mon 2018-12-31 | ref 30.99 OK (sealed)
XLP | 10 | Mon 2018-12-31 | 50.78 | 54.02 | -6.00% | 2 | 59 days | Thu 2019-02-28 (recovered +0.95% above SMA) | -6.00% on Mon 2018-12-31 | ref 50.78 OK (sealed)
ACWI | 11 | Fri 2019-05-31 | 70.09 | 71.58 | -2.08% | 1 | 28 days | Fri 2019-06-28 (recovered +2.73% above SMA) | -2.08% on Fri 2019-05-31 | ref 70.09 OK (sealed)
RSP | 12 | Fri 2019-05-31 | 100.69 | 101.78 | -1.07% | 1 | 28 days | Fri 2019-06-28 (recovered +5.34% above SMA) | -1.07% on Fri 2019-05-31 | ref 100.69 OK (sealed)
SOXX | 13 | Fri 2019-05-31 | 19.61 | 19.90 | -1.44% | 1 | 28 days | Fri 2019-06-28 (recovered +10.00% above SMA) | -1.44% on Fri 2019-05-31 | ref 19.61 OK (sealed)
XLI | 14 | Fri 2019-05-31 | 72.05 | 74.16 | -2.84% | 1 | 28 days | Fri 2019-06-28 (recovered +3.99% above SMA) | -2.84% on Fri 2019-05-31 | no cross-source bar
ACWI | 15 | Fri 2020-02-28 | 72.26 | 72.88 | -0.85% | 3 | 91 days | Fri 2020-05-29 (recovered +0.32% above SMA) | -13.51% on Tue 2020-03-31 | ref 72.26 OK (sealed)
RSP | 16 | Fri 2020-02-28 | 103.47 | 105.69 | -2.10% | 5 | 154 days | Fri 2020-07-31 (recovered +2.55% above SMA) | -19.71% on Tue 2020-03-31 | ref 103.47 OK (sealed)
XLI | 17 | Fri 2020-02-28 | 73.08 | 75.86 | -3.67% | 6 | 185 days | Mon 2020-08-31 (recovered +4.64% above SMA) | -21.29% on Tue 2020-03-31 | no cross-source bar
SPYM | 18 | Tue 2020-03-31 | 30.25 | 33.91 | -10.80% | 1 | 30 days | Thu 2020-04-30 (recovered +0.59% above SMA) | -10.80% on Tue 2020-03-31 | ref 30.25 OK (sealed)
VTI | 19 | Tue 2020-03-31 | 128.91 | 147.40 | -12.55% | 2 | 59 days | Fri 2020-05-29 (recovered +4.28% above SMA) | -12.55% on Tue 2020-03-31 | ref 128.91 OK (sealed)
XLP | 20 | Tue 2020-03-31 | 54.47 | 57.42 | -5.13% | 1 | 30 days | Thu 2020-04-30 (recovered +1.07% above SMA) | -5.13% on Tue 2020-03-31 | ref 54.47 OK (sealed)
XLV | 21 | Tue 2020-03-31 | 88.58 | 92.53 | -4.27% | 1 | 30 days | Thu 2020-04-30 (recovered +7.38% above SMA) | -4.27% on Tue 2020-03-31 | ref 88.58 OK (sealed)
ACWI | 22 | Fri 2022-04-29 | 91.73 | 96.30 | -4.74% | 14 | 427 days | Fri 2023-06-30 (recovered +4.47% above SMA) | -19.30% on Fri 2022-09-30 | ref 91.73 OK
QQQ | 23 | Fri 2022-04-29 | 313.25 | 340.03 | -7.88% | 13 | 397 days | Wed 2023-05-31 (recovered +7.88% above SMA) | -21.35% on Fri 2022-09-30 | ref 313.25 OK
SOXX | 24 | Fri 2022-04-29 | 44.53 | 47.98 | -7.20% | 11 | 336 days | Fri 2023-03-31 (recovered +4.87% above SMA) | -27.28% on Fri 2022-09-30 | ref 44.53 OK
SPYM | 25 | Fri 2022-04-29 | 48.45 | 48.61 | -0.33% | 13 | 397 days | Wed 2023-05-31 (recovered +0.49% above SMA) | -15.54% on Fri 2022-09-30 | ref 48.45 OK
VTI | 26 | Fri 2022-04-29 | 206.88 | 212.68 | -2.73% | 14 | 427 days | Fri 2023-06-30 (recovered +5.71% above SMA) | -16.92% on Fri 2022-09-30 | ref 206.88 OK
XLI | 27 | Fri 2022-04-29 | 95.14 | 96.41 | -1.32% | 7 | 215 days | Wed 2022-11-30 (recovered +3.03% above SMA) | -15.79% on Fri 2022-09-30 | ref 95.14 OK
XLK | 28 | Fri 2022-04-29 | 70.71 | 72.03 | -1.84% | 11 | 336 days | Fri 2023-03-31 (recovered +3.92% above SMA) | -19.12% on Fri 2022-09-30 | ref 70.71 OK
RSP | 29 | Thu 2022-06-30 | 134.23 | 146.70 | -8.50% | 7 | 215 days | Tue 2023-01-31 (recovered +1.93% above SMA) | -14.32% on Fri 2022-09-30 | ref 134.23 OK
XLV | 30 | Wed 2022-08-31 | 124.76 | 128.02 | -2.55% | 2 | 61 days | Mon 2022-10-31 (recovered +2.64% above SMA) | -5.62% on Fri 2022-09-30 | ref 124.76 OK
XLP | 31 | Fri 2022-09-30 | 66.73 | 71.93 | -7.23% | 1 | 31 days | Mon 2022-10-31 (recovered +0.47% above SMA) | -7.23% on Fri 2022-09-30 | ref 66.73 OK
RSP | 32 | Tue 2023-02-28 | 146.60 | 148.65 | -1.38% | 4 | 122 days | Fri 2023-06-30 (recovered +1.96% above SMA) | -5.14% on Wed 2023-05-31 | ref 146.60 OK
XLP | 33 | Tue 2023-02-28 | 72.03 | 73.34 | -1.79% | 1 | 31 days | Fri 2023-03-31 (recovered +1.64% above SMA) | -1.79% on Tue 2023-02-28 | ref 72.03 OK
XLV | 34 | Tue 2023-02-28 | 127.17 | 131.72 | -3.46% | 2 | 59 days | Fri 2023-04-28 (recovered +1.54% above SMA) | -3.46% on Tue 2023-02-28 | ref 127.17 OK
SOXX | 35 | Fri 2023-04-28 | 45.79 | 46.80 | -2.15% | 1 | 33 days | Wed 2023-05-31 (recovered +12.76% above SMA) | -2.15% on Fri 2023-04-28 | ref 45.79 OK
XLI | 36 | Wed 2023-05-31 | 96.85 | 97.92 | -1.09% | 1 | 30 days | Fri 2023-06-30 (recovered +9.44% above SMA) | -1.09% on Wed 2023-05-31 | ref 96.85 OK
XLP | 37 | Wed 2023-05-31 | 72.67 | 73.96 | -1.74% | 1 | 30 days | Fri 2023-06-30 (recovered +0.09% above SMA) | -1.74% on Wed 2023-05-31 | ref 72.67 OK
XLV | 38 | Wed 2023-05-31 | 127.83 | 131.53 | -2.81% | 1 | 30 days | Fri 2023-06-30 (recovered +0.95% above SMA) | -2.81% on Wed 2023-05-31 | ref 127.83 OK
XLP | 39 | Thu 2023-08-31 | 72.76 | 74.16 | -1.88% | 5 | 153 days | Wed 2024-01-31 (recovered +0.13% above SMA) | -7.61% on Tue 2023-10-31 | ref 72.76 OK
RSP | 40 | Fri 2023-09-29 | 141.69 | 145.50 | -2.62% | 2 | 62 days | Thu 2023-11-30 (recovered +2.91% above SMA) | -6.05% on Tue 2023-10-31 | ref 141.69 OK
XLV | 41 | Fri 2023-09-29 | 128.74 | 131.19 | -1.87% | 2 | 62 days | Thu 2023-11-30 (recovered +0.52% above SMA) | -4.87% on Tue 2023-10-31 | ref 128.74 OK
XLV | 42 | Tue 2024-12-31 | 137.57 | 140.22 | -1.89% | 1 | 31 days | Fri 2025-01-31 (recovered +4.04% above SMA) | -1.89% on Tue 2024-12-31 | ref 137.57 OK
SOXX | 43 | Mon 2025-03-31 | 62.72 | 68.89 | -8.95% | 3 | 91 days | Mon 2025-06-30 (recovered +11.41% above SMA) | -11.33% on Wed 2025-04-30 | ref 62.72 OK
XLV | 44 | Wed 2025-04-30 | 140.47 | 142.93 | -1.72% | 6 | 184 days | Fri 2025-10-31 (recovered +0.48% above SMA) | -9.17% on Thu 2025-07-31 | ref 140.47 OK
XLP | 45 | Tue 2025-09-30 | 78.37 | 79.69 | -1.66% | 4 | 122 days | Fri 2026-01-30 (recovered +3.93% above SMA) | -4.39% on Fri 2025-10-31 | ref 78.37 OK
XLP | 46 | Wed 2026-09-30 | 80.60 | 81.95 | -1.65% | 1 | 30 days | Fri 2026-10-30 (recovered +8.69% above SMA) | -1.65% on Wed 2026-09-30 | ref 80.60 OK

Consolidated: 46 verified alerts across 10 of 10 ETFs (0 removed — failed the 20m > 50m > 200m rule, see removal section), 5 noise episode(s) excluded (monthly de-noise: depth <= -1% OR below for 2+ month-ends).

Post-50m-recovery anchors (from the consolidated 50m ledger):

- XLP: 50m episodes since 2018-01-01 = 4 (4 verified after de-noise, 0 ongoing); last verified 50m recovery = Thu 2023-11-30; 20m ledger counted from Thu 2023-11-30
- RSP: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2020-05-29; 20m ledger counted from Fri 2020-05-29
- SOXX: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- QQQ: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Tue 2023-01-31; 20m ledger counted from Tue 2023-01-31
- ACWI: 50m episodes since 2018-01-01 = 2 (2 verified after de-noise, 0 ongoing); last verified 50m recovery = Wed 2022-11-30; 20m ledger counted from Wed 2022-11-30
- VTI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Thu 2020-04-30; 20m ledger counted from Thu 2020-04-30
- XLK: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- SPYM: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- XLV: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2025-08-29; 20m ledger counted from Fri 2025-08-29
- XLI: 50m episodes since 2018-01-01 = 2 (2 verified after de-noise, 0 ongoing); last verified 50m recovery = Mon 2022-10-31; 20m ledger counted from Mon 2022-10-31

## All 10 ETFs — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2026-11-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
SOXX | 1 | Wed 2018-10-31 | 18.11 | 18.56 | -2.44% | 3 | 92 days | Thu 2019-01-31 (recovered +1.06% above SMA) | -7.51% on Mon 2018-12-31 | ref 18.11 OK (sealed)
SPYM | 2 | Mon 2018-12-31 | 29.21 | 31.08 | -6.03% | 1 | 31 days | Thu 2019-01-31 (recovered +1.40% above SMA) | -6.03% on Mon 2018-12-31 | ref 29.21 OK (sealed)
XLK | 3 | Mon 2018-12-31 | 30.99 | 32.63 | -5.01% | 1 | 31 days | Thu 2019-01-31 (recovered +0.82% above SMA) | -5.01% on Mon 2018-12-31 | ref 30.99 OK (sealed)
SOXX | 4 | Fri 2019-05-31 | 19.61 | 19.90 | -1.44% | 1 | 28 days | Fri 2019-06-28 (recovered +10.00% above SMA) | -1.44% on Fri 2019-05-31 | ref 19.61 OK (sealed)
SPYM | 5 | Tue 2020-03-31 | 30.25 | 33.91 | -10.80% | 1 | 30 days | Thu 2020-04-30 (recovered +0.59% above SMA) | -10.80% on Tue 2020-03-31 | ref 30.25 OK (sealed)
SOXX | 6 | Fri 2022-04-29 | 44.53 | 47.98 | -7.20% | 11 | 336 days | Fri 2023-03-31 (recovered +4.87% above SMA) | -27.28% on Fri 2022-09-30 | ref 44.53 OK
SPYM | 7 | Fri 2022-04-29 | 48.45 | 48.61 | -0.33% | 13 | 397 days | Wed 2023-05-31 (recovered +0.49% above SMA) | -15.54% on Fri 2022-09-30 | ref 48.45 OK
VTI | 8 | Fri 2022-04-29 | 206.88 | 212.68 | -2.73% | 14 | 427 days | Fri 2023-06-30 (recovered +5.71% above SMA) | -16.92% on Fri 2022-09-30 | ref 206.88 OK
XLK | 9 | Fri 2022-04-29 | 70.71 | 72.03 | -1.84% | 11 | 336 days | Fri 2023-03-31 (recovered +3.92% above SMA) | -19.12% on Fri 2022-09-30 | ref 70.71 OK
RSP | 10 | Thu 2022-06-30 | 134.23 | 146.70 | -8.50% | 7 | 215 days | Tue 2023-01-31 (recovered +1.93% above SMA) | -14.32% on Fri 2022-09-30 | ref 134.23 OK
RSP | 11 | Tue 2023-02-28 | 146.60 | 148.65 | -1.38% | 4 | 122 days | Fri 2023-06-30 (recovered +1.96% above SMA) | -5.14% on Wed 2023-05-31 | ref 146.60 OK
SOXX | 12 | Fri 2023-04-28 | 45.79 | 46.80 | -2.15% | 1 | 33 days | Wed 2023-05-31 (recovered +12.76% above SMA) | -2.15% on Fri 2023-04-28 | ref 45.79 OK
XLI | 13 | Wed 2023-05-31 | 96.85 | 97.92 | -1.09% | 1 | 30 days | Fri 2023-06-30 (recovered +9.44% above SMA) | -1.09% on Wed 2023-05-31 | ref 96.85 OK
RSP | 14 | Fri 2023-09-29 | 141.69 | 145.50 | -2.62% | 2 | 62 days | Thu 2023-11-30 (recovered +2.91% above SMA) | -6.05% on Tue 2023-10-31 | ref 141.69 OK
SOXX | 15 | Mon 2025-03-31 | 62.72 | 68.89 | -8.95% | 3 | 91 days | Mon 2025-06-30 (recovered +11.41% above SMA) | -11.33% on Wed 2025-04-30 | ref 62.72 OK
XLP | 16 | Tue 2025-09-30 | 78.37 | 79.69 | -1.66% | 4 | 122 days | Fri 2026-01-30 (recovered +3.93% above SMA) | -4.39% on Fri 2025-10-31 | ref 78.37 OK
XLP | 17 | Wed 2026-09-30 | 80.60 | 81.95 | -1.65% | 1 | 30 days | Fri 2026-10-30 (recovered +8.69% above SMA) | -1.65% on Wed 2026-09-30 | ref 80.60 OK

Post-recovery consolidated: 17 verified alerts, 4 noise episode(s) excluded after the anchors above; 0 ETFs removed by the 20m > 50m > 200m rule gate.

## All 10 ETFs — consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No verified alert in this window. This table fills automatically the moment any month-end close crosses below its 20m SMA.

## Current 20-month status (completed months, fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA.

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2026-11-27 | 92.68 | 82.27 | +12.65% | 78.20 | yes | yes | yes | 56.94 | yes | yes | yes
RSP | Fri 2026-11-27 | 218.38 | 195.71 | +11.58% | 172.88 | yes | yes | yes | 108.63 | yes | yes | yes
SOXX | Fri 2026-11-27 | 134.07 | 120.52 | +11.24% | 84.67 | yes | yes | yes | 34.76 | yes | yes | yes
QQQ | Fri 2026-11-27 | 650.99 | 619.87 | +5.02% | 486.91 | yes | yes | yes | 234.27 | yes | yes | yes
ACWI | Fri 2026-11-27 | 150.58 | 142.09 | +5.97% | 118.07 | yes | yes | yes | 77.81 | yes | yes | yes
VTI | Fri 2026-11-27 | 359.40 | 334.74 | +7.37% | 277.31 | yes | yes | yes | 160.99 | yes | yes | yes
XLK | Fri 2026-11-27 | 160.15 | 149.25 | +7.31% | 115.04 | yes | yes | yes | 52.40 | yes | yes | yes
SPYM | Fri 2026-11-27 | 85.75 | 79.97 | +7.22% | 65.95 | yes | yes | yes | 37.48 | yes | yes | yes
XLV | Fri 2026-11-27 | 184.20 | 150.98 | +22.00% | 143.44 | yes | yes | yes | 91.32 | yes | yes | yes
XLI | Fri 2026-11-27 | 165.56 | 160.07 | +3.43% | 132.64 | yes | yes | yes | 79.08 | yes | yes | yes

Rule check: all ETFs with sufficient history hold price above the 20m, 50m and 200m SMAs, with the 20m SMA above the 50m SMA and both the 20m and 50m SMAs above the 200m SMA.

Noise episodes excluded (no alert fired):

Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLV | — | Fri 2019-05-31 | 87.28 | 87.38 | -0.11% | 1 | 28 days | Fri 2019-06-28 (recovered +5.33% above SMA) | -0.11% on Fri 2019-05-31 | ref 87.28 OK (sealed)
XLI | — | Fri 2022-12-30 | 98.21 | 98.54 | -0.33% | 1 | 32 days | Tue 2023-01-31 (recovered +3.53% above SMA) | -0.33% on Fri 2022-12-30 | ref 98.21 OK
ACWI | — | Tue 2023-10-31 | 90.02 | 90.37 | -0.39% | 1 | 30 days | Thu 2023-11-30 (recovered +8.57% above SMA) | -0.39% on Tue 2023-10-31 | ref 90.02 OK
XLI | — | Tue 2023-10-31 | 98.36 | 98.62 | -0.26% | 1 | 30 days | Thu 2023-11-30 (recovered +8.32% above SMA) | -0.26% on Tue 2023-10-31 | ref 98.36 OK
XLK | — | Mon 2025-03-31 | 103.24 | 103.58 | -0.32% | 1 | 30 days | Wed 2025-04-30 (recovered +0.53% above SMA) | -0.32% on Mon 2025-03-31 | ref 103.24 OK

