# 20-month SMA episode ledger — attached stocks (saved artifact)

Generated 2026-12-02; window 2018-01-01 to date. Same format and de-noise rules as the 50-month ETF ledger. Month-end closes derived from the validated Yahoo daily series.

## Current 20-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Tue 2026-12-01 | 351.19 | 272.08 | +29.08% | 223.73 | yes | yes | yes | 89.19 | yes | yes | yes
AMAT | Tue 2026-12-01 | 345.56 | 329.08 | +5.01% | 226.82 | yes | yes | yes | 89.05 | yes | yes | yes
AMD | Tue 2026-12-01 | 463.70 | 306.08 | +51.50% | 195.86 | yes | yes | yes | 71.73 | yes | yes | yes
ANET | Tue 2026-12-01 | 195.71 | 146.34 | +33.74% | 96.96 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AVGO | Tue 2026-12-01 | 341.86 | 335.67 | +1.84% | 205.78 | yes | yes | yes | 66.37 | yes | yes | yes
CRWD | Tue 2026-12-01 | 232.97 | 151.65 | +53.62% | 96.55 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CSCO | Tue 2026-12-01 | 101.68 | 86.22 | +17.94% | 65.61 | yes | yes | yes | 41.46 | yes | yes | yes
DELL | Tue 2026-12-01 | 353.01 | 239.17 | +47.60% | 145.47 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
IBM | Tue 2026-12-01 | 246.54 | 263.32 | -6.37% | 209.37 | NO — BELOW 20m | yes | yes | 144.89 | yes | yes | yes
LRCX | Tue 2026-12-01 | 207.14 | 205.70 | +0.70% | 125.13 | yes | yes | yes | 44.03 | yes | yes | yes
MSFT | Tue 2026-12-01 | 475.46 | 466.14 | +2.00% | 401.44 | yes | yes | yes | 172.61 | yes | yes | yes
MU | Tue 2026-12-01 | 731.58 | 483.27 | +51.38% | 243.32 | yes | yes | yes | 86.54 | yes | yes | yes
NVDA | Tue 2026-12-01 | 156.67 | 183.36 | -14.56% | 116.69 | NO — BELOW 20m | yes | yes | 32.92 | yes | yes | yes
ORCL | Tue 2026-12-01 | 109.23 | 179.69 | -39.21% | 145.22 | NO — BELOW 20m | NO — BELOW 50m | yes | 65.78 | yes | yes | yes
PLTR | Tue 2026-12-01 | 180.55 | 156.10 | +15.66% | 79.49 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
SKHY | Tue 2026-12-01 | 133.98 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
TSM | Tue 2026-12-01 | 378.32 | 330.83 | +14.36% | 208.78 | yes | yes | yes | 82.41 | yes | yes | yes
TXN | Tue 2026-12-01 | 295.00 | 226.48 | +30.25% | 198.17 | yes | yes | yes | 108.64 | yes | yes | yes

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Tue 2026-12-01 | 351.19 | 272.08 | 223.73 | 89.19 | above all 3 | +3.49% then +2.72% | PASS
AMAT | Tue 2026-12-01 | 345.56 | 329.08 | 226.82 | 89.05 | above all 3 | -23.72% then -14.99% | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Tue 2026-12-01 | 463.70 | 306.08 | 195.86 | 71.73 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Tue 2026-12-01 | 195.71 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Tue 2026-12-01 | 341.86 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | Tue 2026-12-01 | 232.97 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Tue 2026-12-01 | 101.68 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | Tue 2026-12-01 | 353.01 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | Tue 2026-12-01 | 246.54 | 263.32 | 209.37 | 144.89 | below 20m | +17.22% then -4.88% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | Tue 2026-12-01 | 207.14 | 205.70 | 125.13 | 44.03 | above all 3 | -27.21% then -17.16% | FAIL: last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | Tue 2026-12-01 | 475.46 | 466.14 | 401.44 | 172.61 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Tue 2026-12-01 | 731.58 | 483.27 | 243.32 | 86.54 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Tue 2026-12-01 | 156.67 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | Tue 2026-12-01 | 109.23 | 179.69 | 145.22 | 65.78 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | Tue 2026-12-01 | 180.55 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Tue 2026-12-01 | 133.98 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Tue 2026-12-01 | 378.32 | 330.83 | 208.78 | 82.41 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | Tue 2026-12-01 | 295.00 | 226.48 | 198.17 | 108.64 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

Passing (included in all consolidated tables): AAPL.

## Consolidated ledger (2018-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
AAPL | 2 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
AAPL | 3 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

## Consolidated 20-month SMA episode ledger (2024-01-01 to date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ledger window: 2018-01-01 → 2026-12-02 (full window, as required). The joint 50m recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-29. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
AAPL | 2 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
AAPL | 3 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

Full-window consolidated: 3 verified alerts (2018-01-01 → 2026-12-02), of which 0 began after the joint 50m recovery anchor Fri 2025-08-29 (broken out below); 17 tickers removed by the pass rule gate.

### Of which began after the joint 50m recovery anchor (Fri 2025-08-29)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 20m SMA after Fri 2025-08-29.

Post-anchor: 0 verified alerts after Fri 2025-08-29.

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

Ledger window: 2018-01-01 → 2026-12-02 (full window, as required). The joint 200-WEEK recovery of all 10 ETFs is the gate that switches this all-stocks ledger ON; its anchor is Fri 2025-08-22. Tickers whose PRICE is below the 20m/50m/200m stack, or whose last 2 completed monthly bars are not both rising (green), are removed (see removal section).

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | 1 | Mon 2018-12-31 | 39.44 | 44.04 | -10.46% | 3 | 88 days | Fri 2019-03-29 (recovered +5.32% above SMA) | -10.46% on Mon 2018-12-31 | ref 39.44 OK (sealed)
AAPL | 2 | Wed 2022-11-30 | 148.03 | 152.10 | -2.67% | 4 | 121 days | Fri 2023-03-31 (recovered +6.75% above SMA) | -14.53% on Fri 2022-12-30 | ref 148.03 OK
AAPL | 3 | Fri 2025-05-30 | 200.85 | 208.71 | -3.76% | 3 | 91 days | Fri 2025-08-29 (recovered +8.84% above SMA) | -3.76% on Fri 2025-05-30 | ref 200.85 OK

Full-window consolidated: 3 verified alerts (2018-01-01 → 2026-12-02), of which 0 began after the joint 200W recovery anchor Fri 2025-08-22 (broken out below); 17 tickers removed by the pass rule gate.

### Of which began after the joint 200W recovery anchor (Fri 2025-08-22)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 20m SMA after Fri 2025-08-22.

Post-anchor: 0 verified alerts after Fri 2025-08-22.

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
No stock month-end close slid below its 50m SMA on or after 2018-01-01.

Consolidated 50m: 0 verified alerts across 1 of 18 stocks (17 removed — failed the pass rule).

## All stocks — recovery for consolidated 50-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2018-01-01 to date)

Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No stock month-end close slid below its 50m SMA after Fri 2025-08-29.

Post-recovery 50m consolidated: 0 verified alerts after Fri 2025-08-29; 17 tickers removed by the pass rule gate.

## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)

Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No 20-month SMA episode has begun on or after 2026-11-29. This table fills automatically the moment any month-end close crosses below.

## Current 20-month status (completed months, fresh data at run time)

Rule check per ticker: price must be ABOVE all three of the 20-month, 50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA. The 200-month SMA spans more than 16 years, so its pre-daily segment (before 2016-11) comes from the Yahoo monthly series — see each ticker's audit/autopsy lines for that segment's verified gaps.

Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
AAPL | Tue 2026-12-01 | 351.19 | 272.08 | +29.08% | 223.73 | yes | yes | yes | 89.19 | yes | yes | yes
AMAT | Tue 2026-12-01 | 345.56 | 329.08 | +5.01% | 226.82 | yes | yes | yes | 89.05 | yes | yes | yes
AMD | Tue 2026-12-01 | 463.70 | 306.08 | +51.50% | 195.86 | yes | yes | yes | 71.73 | yes | yes | yes
ANET | Tue 2026-12-01 | 195.71 | 146.34 | +33.74% | 96.96 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
AVGO | Tue 2026-12-01 | 341.86 | 335.67 | +1.84% | 205.78 | yes | yes | yes | 66.37 | yes | yes | yes
CRWD | Tue 2026-12-01 | 232.97 | 151.65 | +53.62% | 96.55 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
CSCO | Tue 2026-12-01 | 101.68 | 86.22 | +17.94% | 65.61 | yes | yes | yes | 41.46 | yes | yes | yes
DELL | Tue 2026-12-01 | 353.01 | 239.17 | +47.60% | 145.47 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
IBM | Tue 2026-12-01 | 246.54 | 263.32 | -6.37% | 209.37 | NO — BELOW 20m | yes | yes | 144.89 | yes | yes | yes
LRCX | Tue 2026-12-01 | 207.14 | 205.70 | +0.70% | 125.13 | yes | yes | yes | 44.03 | yes | yes | yes
MSFT | Tue 2026-12-01 | 475.46 | 466.14 | +2.00% | 401.44 | yes | yes | yes | 172.61 | yes | yes | yes
MU | Tue 2026-12-01 | 731.58 | 483.27 | +51.38% | 243.32 | yes | yes | yes | 86.54 | yes | yes | yes
NVDA | Tue 2026-12-01 | 156.67 | 183.36 | -14.56% | 116.69 | NO — BELOW 20m | yes | yes | 32.92 | yes | yes | yes
ORCL | Tue 2026-12-01 | 109.23 | 179.69 | -39.21% | 145.22 | NO — BELOW 20m | NO — BELOW 50m | yes | 65.78 | yes | yes | yes
PLTR | Tue 2026-12-01 | 180.55 | 156.10 | +15.66% | 79.49 | yes | yes | yes | insufficient history (< 201 monthly bars) | n/a | n/a | n/a
SKHY | Tue 2026-12-01 | 133.98 | insufficient history (< 21 monthly bars) | - | insufficient history (< 51 monthly bars) | n/a | n/a | n/a | n/a | n/a | n/a | n/a
TSM | Tue 2026-12-01 | 378.32 | 330.83 | +14.36% | 208.78 | yes | yes | yes | 82.41 | yes | yes | yes
TXN | Tue 2026-12-01 | 295.00 | 226.48 | +30.25% | 198.17 | yes | yes | yes | 108.64 | yes | yes | yes

Rule breaches: 3 — see NO rows above.

