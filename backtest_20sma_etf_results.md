# 20-month SMA episode ledger — 10 ETFs (post-50m-recovery, rolling)

Window: 2018-01-01 to 2026-12-01. Same episode format and
de-noise rule as the 50-month ETF ledger and the 20-month stock ledger.
Crossing = month-end close falls below its 20-month SMA after being at or
above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below
for 2+ month-ends. Month-end closes derived from the validated Yahoo daily
series; Yahoo monthly bars only for pre-daily history, autopsied in overlap.
Post-recovery anchor per ETF = latest recovery among its VERIFIED 50m
episodes only (de-noise rule: depth <= -1% OR 2+ months below, AND span >= 60 days; noise
episodes are excluded) in the consolidated 50-month SMA episode ledger
(2018-01-01 -> 2026-11-29); an ongoing 50m episode still blocks the
anchor; ETFs never breached their 50m SMA keep the full window from
2018-01-01.

## XLP — Consumer Staples Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 336 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: XLP: 50m episodes since 2018-01-01 = 4 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2018-06-29; 20m ledger counted from Fri 2018-06-29

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-02-28 | 53.41 | 54.38 | -1.79% | 8 | 245 days | Wed 2018-10-31 (recovered +1.57% above SMA) | -7.88% on Thu 2018-05-31 | ref 53.41 OK (sealed)
2 | Thu 2023-08-31 | 72.76 | 74.16 | -1.88% | 5 | 153 days | Wed 2024-01-31 (recovered +0.13% above SMA) | -7.61% on Tue 2023-10-31 | ref 72.76 OK
3 | Tue 2025-09-30 | 78.37 | 79.69 | -1.66% | 4 | 122 days | Fri 2026-01-30 (recovered +3.93% above SMA) | -4.39% on Fri 2025-10-31 | ref 78.37 OK

## RSP — Invesco S&P 500 Equal Weight ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 284 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: RSP: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 4 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2020-02-28 | 103.47 | 105.69 | -2.10% | 5 | 154 days | Fri 2020-07-31 (recovered +2.55% above SMA) | -19.71% on Tue 2020-03-31 | ref 103.47 OK (sealed)
2 | Thu 2022-06-30 | 134.23 | 146.70 | -8.50% | 7 | 215 days | Tue 2023-01-31 (recovered +1.93% above SMA) | -14.32% on Fri 2022-09-30 | ref 134.23 OK
3 | Tue 2023-02-28 | 146.60 | 148.65 | -1.38% | 4 | 122 days | Fri 2023-06-30 (recovered +1.96% above SMA) | -5.14% on Wed 2023-05-31 | ref 146.60 OK
4 | Fri 2023-09-29 | 141.69 | 145.50 | -2.62% | 2 | 62 days | Thu 2023-11-30 (recovered +2.91% above SMA) | -6.05% on Tue 2023-10-31 | ref 141.69 OK

## SOXX — iShares Semiconductor ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 305 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: SOXX: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 18.11 | 18.56 | -2.44% | 3 | 92 days | Thu 2019-01-31 (recovered +1.06% above SMA) | -7.51% on Mon 2018-12-31 | ref 18.11 OK (sealed)
2 | Fri 2022-04-29 | 44.53 | 47.98 | -7.20% | 11 | 336 days | Fri 2023-03-31 (recovered +4.87% above SMA) | -27.28% on Fri 2022-09-30 | ref 44.53 OK
3 | Mon 2025-03-31 | 62.72 | 68.89 | -8.95% | 3 | 91 days | Mon 2025-06-30 (recovered +11.41% above SMA) | -11.33% on Wed 2025-04-30 | ref 62.72 OK

## QQQ — Invesco QQQ Trust

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 333 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: QQQ: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 313.25 | 340.03 | -7.88% | 13 | 397 days | Wed 2023-05-31 (recovered +7.88% above SMA) | -21.35% on Fri 2022-09-30 | ref 313.25 OK

## ACWI — iShares MSCI ACWI ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 225 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: ACWI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Wed 2022-11-30; 20m ledger counted from Wed 2022-11-30

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 68.74 | 70.14 | -1.99% | 4 | 120 days | Thu 2019-02-28 (recovered +0.16% above SMA) | -8.94% on Mon 2018-12-31 | ref 68.74 OK (sealed)
2 | Fri 2020-02-28 | 72.26 | 72.88 | -0.85% | 3 | 91 days | Fri 2020-05-29 (recovered +0.32% above SMA) | -13.51% on Tue 2020-03-31 | ref 72.26 OK (sealed)
3 | Fri 2022-04-29 | 91.73 | 96.30 | -4.74% | 14 | 427 days | Fri 2023-06-30 (recovered +4.47% above SMA) | -19.30% on Fri 2022-09-30 | ref 91.73 OK

## VTI — Vanguard Total Stock Market ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 306 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: VTI: 50m episodes since 2018-01-01 = 2 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 206.88 | 212.68 | -2.73% | 14 | 427 days | Fri 2023-06-30 (recovered +5.71% above SMA) | -16.92% on Fri 2022-09-30 | ref 206.88 OK

## XLK — Technology Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 336 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: XLK: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 70.71 | 72.03 | -1.84% | 11 | 336 days | Fri 2023-03-31 (recovered +3.92% above SMA) | -19.12% on Fri 2022-09-30 | ref 70.71 OK

## SPYM — SPDR Portfolio S&P 500 ETF

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 253 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: SPYM: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01

### 20-month SMA episode ledger 2018-01-01 to date: 1 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Fri 2022-04-29 | 48.45 | 48.61 | -0.33% | 13 | 397 days | Wed 2023-05-31 (recovered +0.49% above SMA) | -15.54% on Fri 2022-09-30 | ref 48.45 OK

## XLV — Health Care Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-10-01 -> 2016-11-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 336 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: XLV: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2025-08-29; 20m ledger counted from Fri 2025-08-29

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2022-08-31 | 124.76 | 128.02 | -2.55% | 2 | 61 days | Mon 2022-10-31 (recovered +2.64% above SMA) | -5.62% on Fri 2022-09-30 | ref 124.76 OK
2 | Fri 2023-09-29 | 128.74 | 131.19 | -1.87% | 2 | 62 days | Thu 2023-11-30 (recovered +0.52% above SMA) | -4.87% on Tue 2023-10-31 | ref 128.74 OK
3 | Wed 2025-04-30 | 140.47 | 142.93 | -1.72% | 6 | 184 days | Fri 2025-10-31 (recovered +0.48% above SMA) | -9.17% on Thu 2025-07-31 | ref 140.47 OK

## XLI — Industrial Select Sector SPDR Fund

- audit: month-end series: 1 calendar gaps > 45d (e.g. 2016-11-01 -> 2016-12-30)
- autopsy: yahoo monthly series has 1 extra bar(s) in already-seen months (e.g. 2026-11) — not one bar per month; excluded in favour of daily-derived month-ends
- autopsy: yahoo monthly vs daily-derived month-end overlap: 0/120 bars deviate > 0.5%
- drift-guard: 335 sealed baseline bars, 0 alarm(s)
- cross-source coverage: 2021-11-30 to 2026-11-30
- 50m recovery anchor: XLI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2020-07-31; 20m ledger counted from Fri 2020-07-31

### 20-month SMA episode ledger 2018-01-01 to date: 3 verified alert(s)

# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
1 | Wed 2018-10-31 | 69.88 | 72.39 | -3.47% | 4 | 120 days | Thu 2019-02-28 (recovered +4.16% above SMA) | -11.36% on Mon 2018-12-31 | ref 69.88 OK (sealed)
2 | Fri 2020-02-28 | 73.08 | 75.86 | -3.67% | 6 | 185 days | Mon 2020-08-31 (recovered +4.64% above SMA) | -21.29% on Tue 2020-03-31 | ref 73.08 OK (sealed)
3 | Fri 2022-04-29 | 95.14 | 96.41 | -1.32% | 7 | 215 days | Wed 2022-11-30 (recovered +3.03% above SMA) | -15.79% on Fri 2022-09-30 | ref 95.14 OK

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering deviations (20m/50m vs 200m) are reported as warnings but do not remove a ticker whose price is above all three.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Mon 2026-11-30 | 91.21 | 82.27 | 78.20 | 56.94 | above all 3 | — | PASS
RSP | Mon 2026-11-30 | 217.70 | 195.71 | 172.88 | 108.63 | above all 3 | — | PASS
SOXX | Mon 2026-11-30 | 137.91 | 120.52 | 84.67 | 34.76 | above all 3 | — | PASS
QQQ | Mon 2026-11-30 | 658.15 | 619.87 | 486.91 | 234.27 | above all 3 | — | PASS
ACWI | Mon 2026-11-30 | 151.55 | 142.09 | 118.07 | 77.81 | above all 3 | — | PASS
VTI | Mon 2026-11-30 | 361.08 | 334.74 | 277.31 | 160.99 | above all 3 | — | PASS
XLK | Mon 2026-11-30 | 161.85 | 149.25 | 115.04 | 52.40 | above all 3 | — | PASS
SPYM | Mon 2026-11-30 | 86.15 | 79.97 | 65.95 | 37.48 | above all 3 | — | PASS
XLV | Mon 2026-11-30 | 183.30 | 150.98 | 143.44 | 91.32 | above all 3 | — | PASS
XLI | Mon 2026-11-30 | 166.95 | 160.07 | 132.64 | 79.08 | above all 3 | — | PASS

Passing (included in all consolidated tables): XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI.

## All 10 ETFs — consolidated 20-month SMA episode ledger (2018-01-01 → 2026-11-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | 1 | Wed 2018-02-28 | 53.41 | 54.38 | -1.79% | 8 | 245 days | Wed 2018-10-31 (recovered +1.57% above SMA) | -7.88% on Thu 2018-05-31 | ref 53.41 OK (sealed)
ACWI | 2 | Wed 2018-10-31 | 68.74 | 70.14 | -1.99% | 4 | 120 days | Thu 2019-02-28 (recovered +0.16% above SMA) | -8.94% on Mon 2018-12-31 | ref 68.74 OK (sealed)
SOXX | 3 | Wed 2018-10-31 | 18.11 | 18.56 | -2.44% | 3 | 92 days | Thu 2019-01-31 (recovered +1.06% above SMA) | -7.51% on Mon 2018-12-31 | ref 18.11 OK (sealed)
XLI | 4 | Wed 2018-10-31 | 69.88 | 72.39 | -3.47% | 4 | 120 days | Thu 2019-02-28 (recovered +4.16% above SMA) | -11.36% on Mon 2018-12-31 | ref 69.88 OK (sealed)
ACWI | 5 | Fri 2020-02-28 | 72.26 | 72.88 | -0.85% | 3 | 91 days | Fri 2020-05-29 (recovered +0.32% above SMA) | -13.51% on Tue 2020-03-31 | ref 72.26 OK (sealed)
RSP | 6 | Fri 2020-02-28 | 103.47 | 105.69 | -2.10% | 5 | 154 days | Fri 2020-07-31 (recovered +2.55% above SMA) | -19.71% on Tue 2020-03-31 | ref 103.47 OK (sealed)
XLI | 7 | Fri 2020-02-28 | 73.08 | 75.86 | -3.67% | 6 | 185 days | Mon 2020-08-31 (recovered +4.64% above SMA) | -21.29% on Tue 2020-03-31 | ref 73.08 OK (sealed)
ACWI | 8 | Fri 2022-04-29 | 91.73 | 96.30 | -4.74% | 14 | 427 days | Fri 2023-06-30 (recovered +4.47% above SMA) | -19.30% on Fri 2022-09-30 | ref 91.73 OK
QQQ | 9 | Fri 2022-04-29 | 313.25 | 340.03 | -7.88% | 13 | 397 days | Wed 2023-05-31 (recovered +7.88% above SMA) | -21.35% on Fri 2022-09-30 | ref 313.25 OK
SOXX | 10 | Fri 2022-04-29 | 44.53 | 47.98 | -7.20% | 11 | 336 days | Fri 2023-03-31 (recovered +4.87% above SMA) | -27.28% on Fri 2022-09-30 | ref 44.53 OK
SPYM | 11 | Fri 2022-04-29 | 48.45 | 48.61 | -0.33% | 13 | 397 days | Wed 2023-05-31 (recovered +0.49% above SMA) | -15.54% on Fri 2022-09-30 | ref 48.45 OK
VTI | 12 | Fri 2022-04-29 | 206.88 | 212.68 | -2.73% | 14 | 427 days | Fri 2023-06-30 (recovered +5.71% above SMA) | -16.92% on Fri 2022-09-30 | ref 206.88 OK
XLI | 13 | Fri 2022-04-29 | 95.14 | 96.41 | -1.32% | 7 | 215 days | Wed 2022-11-30 (recovered +3.03% above SMA) | -15.79% on Fri 2022-09-30 | ref 95.14 OK
XLK | 14 | Fri 2022-04-29 | 70.71 | 72.03 | -1.84% | 11 | 336 days | Fri 2023-03-31 (recovered +3.92% above SMA) | -19.12% on Fri 2022-09-30 | ref 70.71 OK
RSP | 15 | Thu 2022-06-30 | 134.23 | 146.70 | -8.50% | 7 | 215 days | Tue 2023-01-31 (recovered +1.93% above SMA) | -14.32% on Fri 2022-09-30 | ref 134.23 OK
XLV | 16 | Wed 2022-08-31 | 124.76 | 128.02 | -2.55% | 2 | 61 days | Mon 2022-10-31 (recovered +2.64% above SMA) | -5.62% on Fri 2022-09-30 | ref 124.76 OK
RSP | 17 | Tue 2023-02-28 | 146.60 | 148.65 | -1.38% | 4 | 122 days | Fri 2023-06-30 (recovered +1.96% above SMA) | -5.14% on Wed 2023-05-31 | ref 146.60 OK
XLP | 18 | Thu 2023-08-31 | 72.76 | 74.16 | -1.88% | 5 | 153 days | Wed 2024-01-31 (recovered +0.13% above SMA) | -7.61% on Tue 2023-10-31 | ref 72.76 OK
RSP | 19 | Fri 2023-09-29 | 141.69 | 145.50 | -2.62% | 2 | 62 days | Thu 2023-11-30 (recovered +2.91% above SMA) | -6.05% on Tue 2023-10-31 | ref 141.69 OK
XLV | 20 | Fri 2023-09-29 | 128.74 | 131.19 | -1.87% | 2 | 62 days | Thu 2023-11-30 (recovered +0.52% above SMA) | -4.87% on Tue 2023-10-31 | ref 128.74 OK
SOXX | 21 | Mon 2025-03-31 | 62.72 | 68.89 | -8.95% | 3 | 91 days | Mon 2025-06-30 (recovered +11.41% above SMA) | -11.33% on Wed 2025-04-30 | ref 62.72 OK
XLV | 22 | Wed 2025-04-30 | 140.47 | 142.93 | -1.72% | 6 | 184 days | Fri 2025-10-31 (recovered +0.48% above SMA) | -9.17% on Thu 2025-07-31 | ref 140.47 OK
XLP | 23 | Tue 2025-09-30 | 78.37 | 79.69 | -1.66% | 4 | 122 days | Fri 2026-01-30 (recovered +3.93% above SMA) | -4.39% on Fri 2025-10-31 | ref 78.37 OK

Consolidated: 23 verified alerts across 10 of 10 ETFs (0 removed — failed the 20m > 50m > 200m rule, see removal section). Monthly de-noise: depth <= -1% OR below for 2+ month-ends, AND calendar span >= 60 days.

Post-50m-recovery anchors (from the consolidated 50m ledger):

- XLP: 50m episodes since 2018-01-01 = 4 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2018-06-29; 20m ledger counted from Fri 2018-06-29
- RSP: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- SOXX: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- QQQ: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- ACWI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Wed 2022-11-30; 20m ledger counted from Wed 2022-11-30
- VTI: 50m episodes since 2018-01-01 = 2 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- XLK: 50m episodes since 2018-01-01 = 0 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- SPYM: 50m episodes since 2018-01-01 = 1 (0 verified after de-noise, 0 ongoing); last verified 50m recovery = never breached (full window from start); 20m ledger counted from Mon 2018-01-01
- XLV: 50m episodes since 2018-01-01 = 1 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2025-08-29; 20m ledger counted from Fri 2025-08-29
- XLI: 50m episodes since 2018-01-01 = 2 (1 verified after de-noise, 0 ongoing); last verified 50m recovery = Fri 2020-07-31; 20m ledger counted from Fri 2020-07-31

## All 10 ETFs — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2026-11-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
SOXX | 1 | Wed 2018-10-31 | 18.11 | 18.56 | -2.44% | 3 | 92 days | Thu 2019-01-31 (recovered +1.06% above SMA) | -7.51% on Mon 2018-12-31 | ref 18.11 OK (sealed)
RSP | 2 | Fri 2020-02-28 | 103.47 | 105.69 | -2.10% | 5 | 154 days | Fri 2020-07-31 (recovered +2.55% above SMA) | -19.71% on Tue 2020-03-31 | ref 103.47 OK (sealed)
QQQ | 3 | Fri 2022-04-29 | 313.25 | 340.03 | -7.88% | 13 | 397 days | Wed 2023-05-31 (recovered +7.88% above SMA) | -21.35% on Fri 2022-09-30 | ref 313.25 OK
SOXX | 4 | Fri 2022-04-29 | 44.53 | 47.98 | -7.20% | 11 | 336 days | Fri 2023-03-31 (recovered +4.87% above SMA) | -27.28% on Fri 2022-09-30 | ref 44.53 OK
SPYM | 5 | Fri 2022-04-29 | 48.45 | 48.61 | -0.33% | 13 | 397 days | Wed 2023-05-31 (recovered +0.49% above SMA) | -15.54% on Fri 2022-09-30 | ref 48.45 OK
VTI | 6 | Fri 2022-04-29 | 206.88 | 212.68 | -2.73% | 14 | 427 days | Fri 2023-06-30 (recovered +5.71% above SMA) | -16.92% on Fri 2022-09-30 | ref 206.88 OK
XLI | 7 | Fri 2022-04-29 | 95.14 | 96.41 | -1.32% | 7 | 215 days | Wed 2022-11-30 (recovered +3.03% above SMA) | -15.79% on Fri 2022-09-30 | ref 95.14 OK
XLK | 8 | Fri 2022-04-29 | 70.71 | 72.03 | -1.84% | 11 | 336 days | Fri 2023-03-31 (recovered +3.92% above SMA) | -19.12% on Fri 2022-09-30 | ref 70.71 OK
RSP | 9 | Thu 2022-06-30 | 134.23 | 146.70 | -8.50% | 7 | 215 days | Tue 2023-01-31 (recovered +1.93% above SMA) | -14.32% on Fri 2022-09-30 | ref 134.23 OK
RSP | 10 | Tue 2023-02-28 | 146.60 | 148.65 | -1.38% | 4 | 122 days | Fri 2023-06-30 (recovered +1.96% above SMA) | -5.14% on Wed 2023-05-31 | ref 146.60 OK
XLP | 11 | Thu 2023-08-31 | 72.76 | 74.16 | -1.88% | 5 | 153 days | Wed 2024-01-31 (recovered +0.13% above SMA) | -7.61% on Tue 2023-10-31 | ref 72.76 OK
RSP | 12 | Fri 2023-09-29 | 141.69 | 145.50 | -2.62% | 2 | 62 days | Thu 2023-11-30 (recovered +2.91% above SMA) | -6.05% on Tue 2023-10-31 | ref 141.69 OK
SOXX | 13 | Mon 2025-03-31 | 62.72 | 68.89 | -8.95% | 3 | 91 days | Mon 2025-06-30 (recovered +11.41% above SMA) | -11.33% on Wed 2025-04-30 | ref 62.72 OK
XLP | 14 | Tue 2025-09-30 | 78.37 | 79.69 | -1.66% | 4 | 122 days | Fri 2026-01-30 (recovered +3.93% above SMA) | -4.39% on Fri 2025-10-31 | ref 78.37 OK

Post-recovery consolidated: 14 verified alerts after the anchors above; 0 ETFs removed by the 20m > 50m > 200m rule gate.

## All 10 ETFs — consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No verified alert in this window. This table fills automatically the moment any month-end close crosses below its 20m SMA.

## Current 20-month status (completed months, fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA.

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Mon 2026-11-30 | 91.21 | 82.27 | +10.87% | 78.20 | yes | yes | yes | 56.94 | yes | yes | yes
RSP | Mon 2026-11-30 | 217.70 | 195.71 | +11.23% | 172.88 | yes | yes | yes | 108.63 | yes | yes | yes
SOXX | Mon 2026-11-30 | 137.91 | 120.52 | +14.43% | 84.67 | yes | yes | yes | 34.76 | yes | yes | yes
QQQ | Mon 2026-11-30 | 658.15 | 619.87 | +6.18% | 486.91 | yes | yes | yes | 234.27 | yes | yes | yes
ACWI | Mon 2026-11-30 | 151.55 | 142.09 | +6.66% | 118.07 | yes | yes | yes | 77.81 | yes | yes | yes
VTI | Mon 2026-11-30 | 361.08 | 334.74 | +7.87% | 277.31 | yes | yes | yes | 160.99 | yes | yes | yes
XLK | Mon 2026-11-30 | 161.85 | 149.25 | +8.44% | 115.04 | yes | yes | yes | 52.40 | yes | yes | yes
SPYM | Mon 2026-11-30 | 86.15 | 79.97 | +7.72% | 65.95 | yes | yes | yes | 37.48 | yes | yes | yes
XLV | Mon 2026-11-30 | 183.30 | 150.98 | +21.40% | 143.44 | yes | yes | yes | 91.32 | yes | yes | yes
XLI | Mon 2026-11-30 | 166.95 | 160.07 | +4.30% | 132.64 | yes | yes | yes | 79.08 | yes | yes | yes

Rule check: all ETFs with sufficient history hold price above the 20m, 50m and 200m SMAs, with the 20m SMA above the 50m SMA and both the 20m and 50m SMAs above the 200m SMA.

