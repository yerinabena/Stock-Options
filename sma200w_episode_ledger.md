# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2026-12-02; window 2018-01-01 → 2026-11-27 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Tue 2026-12-01 | 90.52 | 82.75 | 78.68 | 57.26 | above all 3 | — | PASS
RSP | Tue 2026-12-01 | 218.59 | 197.94 | 174.69 | 109.51 | above all 3 | — | PASS
SOXX | Tue 2026-12-01 | 144.86 | 124.28 | 86.71 | 35.42 | above all 3 | — | PASS
QQQ | Tue 2026-12-01 | 670.01 | 629.33 | 494.73 | 237.32 | above all 3 | — | PASS
ACWI | Tue 2026-12-01 | 152.93 | 143.85 | 119.54 | 78.35 | above all 3 | — | PASS
VTI | Tue 2026-12-01 | 364.42 | 339.05 | 280.94 | 162.50 | above all 3 | — | PASS
XLK | Tue 2026-12-01 | 165.54 | 152.18 | 117.09 | 53.15 | above all 3 | — | PASS
SPYM | Tue 2026-12-01 | 87.00 | 80.99 | 66.83 | 37.85 | above all 3 | — | PASS
XLV | Tue 2026-12-01 | 180.79 | 152.85 | 144.68 | 92.07 | above all 3 | — | PASS
XLI | Tue 2026-12-01 | 170.02 | 161.86 | 134.32 | 79.76 | above all 3 | — | PASS
AAPL | Tue 2026-12-01 | 351.19 | 272.08 | 223.73 | 94.01 | above all 3 | +3.49% then +2.72% | PASS
AMAT | Tue 2026-12-01 | 345.56 | 329.08 | 226.82 | 88.73 | above all 3 | -23.72% then -14.99% | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Tue 2026-12-01 | 463.70 | 306.08 | 195.86 | 69.10 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Tue 2026-12-01 | 195.71 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Tue 2026-12-01 | 341.86 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | Tue 2026-12-01 | 232.97 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Tue 2026-12-01 | 101.68 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | Tue 2026-12-01 | 353.01 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | Tue 2026-12-01 | 246.54 | 263.32 | 209.37 | 164.23 | below 20m | +17.22% then -4.88% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | Tue 2026-12-01 | 207.14 | 205.70 | 125.13 | 44.82 | above all 3 | -27.21% then -17.16% | FAIL: last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | Tue 2026-12-01 | 475.46 | 466.14 | 401.44 | 175.08 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Tue 2026-12-01 | 731.58 | 483.27 | 243.32 | 85.39 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Tue 2026-12-01 | 156.67 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | Tue 2026-12-01 | 109.23 | 179.69 | 145.22 | 70.89 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | Tue 2026-12-01 | 180.55 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Tue 2026-12-01 | 133.98 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Tue 2026-12-01 | 378.32 | 330.83 | 208.78 | 82.41 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | Tue 2026-12-01 | 295.00 | 226.48 | 198.17 | 112.06 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

Passing (included in all consolidated tables): XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI, AAPL.

## Consolidated ledger (2018-01-01 to last completed week-end)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | 1 | Fri 2018-04-20 | 50.49 | 51.48 | -1.93% | 11 | 77 days | Fri 2018-07-06 (recovered +0.80% above SMA) | -3.95% on Fri 2018-05-18 | ref 50.49 OK (sealed)
RSP | 2 | Fri 2020-03-13 | 90.52 | 98.36 | -7.97% | 11 | 77 days | Fri 2020-05-29 (recovered +1.87% above SMA) | -23.70% on Fri 2020-03-20 | ref 90.52 OK (sealed)
XLI | 3 | Fri 2020-03-13 | 62.94 | 71.03 | -11.39% | 12 | 84 days | Fri 2020-06-05 (recovered +4.82% above SMA) | -27.61% on Fri 2020-03-20 | ref 62.94 OK (sealed)
XLV | 4 | Fri 2025-05-09 | 132.68 | 136.49 | -2.79% | 15 | 105 days | Fri 2025-08-22 (recovered +1.13% above SMA) | -4.69% on Fri 2025-08-08 | ref 132.68 OK

## ONGOING 200-week episodes (passing tickers, completed weeks only)

Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | Recovered | Deepest | Cross-source
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
No passing ticker is below its 200w SMA as of the last completed week.

## Current 200-week status (completed weeks)

Ticker | Last week-end | Close | 200w SMA | Gap now | Price vs 200w | Gate verdict
--- | --- | --- | --- | --- | --- | ---
XLP | 2026-11-27 | 90.52 | 78.89 | +14.74% | above | PASS
RSP | 2026-11-27 | 218.59 | 176.29 | +24.00% | above | PASS
SOXX | 2026-11-27 | 144.86 | 89.59 | +61.70% | above | PASS
QQQ | 2026-11-27 | 670.01 | 509.25 | +31.57% | above | PASS
ACWI | 2026-11-27 | 152.93 | 121.66 | +25.70% | above | PASS
VTI | 2026-11-27 | 364.42 | 286.35 | +27.26% | above | PASS
XLK | 2026-11-27 | 165.54 | 120.58 | +37.29% | above | PASS
SPYM | 2026-11-27 | 87.00 | 68.16 | +27.65% | above | PASS
XLV | 2026-11-27 | 180.79 | 144.84 | +24.82% | above | PASS
XLI | 2026-11-27 | 170.02 | 136.56 | +24.50% | above | PASS
AAPL | 2026-11-27 | 351.19 | 228.35 | +53.79% | above | PASS
AMAT | 2026-11-27 | 345.56 | 234.08 | +47.63% | above | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | 2026-11-27 | 463.70 | 202.86 | +128.58% | above | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | 2026-11-27 | 195.71 | 101.00 | +93.76% | above | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | 2026-11-27 | 341.86 | 216.71 | +57.75% | above | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | 2026-11-27 | 232.97 | 99.43 | +134.31% | above | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | 2026-11-27 | 101.68 | 66.55 | +52.80% | above | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | 2026-11-27 | 353.01 | 152.16 | +132.01% | above | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | 2026-11-27 | 246.54 | 213.24 | +15.61% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | 2026-11-27 | 207.14 | 129.68 | +59.74% | above | FAIL: last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | 2026-11-27 | 475.46 | 413.95 | +14.86% | above | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | 2026-11-27 | 731.58 | 251.49 | +190.89% | above | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | 2026-11-27 | 156.67 | 124.79 | +25.55% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | 2026-11-27 | 109.23 | 152.07 | -28.17% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | 2026-11-27 | 180.55 | 84.73 | +113.08% | above | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | 2026-11-27 | 133.98 | insufficient history (21 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-11-27 | 378.32 | 217.99 | +73.55% | above | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | 2026-11-27 | 295.00 | 198.61 | +48.53% | above | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

