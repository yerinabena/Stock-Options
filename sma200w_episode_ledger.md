# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2026-12-01; window 2018-01-01 → 2026-11-27 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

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
AAPL | Mon 2026-11-30 | 354.00 | 265.49 | 219.42 | 92.29 | above all 3 | +3.49% then +2.72% | PASS
AMAT | Mon 2026-11-30 | 331.63 | 319.75 | 221.83 | 87.14 | above all 3 | -23.72% then -14.99% | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Mon 2026-11-30 | 427.78 | 289.83 | 188.58 | 67.01 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Mon 2026-11-30 | 182.13 | 141.11 | 93.88 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Mon 2026-11-30 | 324.30 | 327.83 | 200.18 | 64.76 | below 20m | -7.15% then -0.55% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | Mon 2026-11-30 | 235.24 | 144.29 | 92.67 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Mon 2026-11-30 | 98.13 | 84.39 | 64.45 | 41.10 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | Mon 2026-11-30 | 328.40 | 227.31 | 139.59 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | Mon 2026-11-30 | 245.24 | 263.49 | 206.84 | 163.62 | below 20m | +17.22% then -4.88% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | Mon 2026-11-30 | 198.08 | 199.43 | 121.90 | 43.85 | below 20m | -27.21% then -17.16% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | Mon 2026-11-30 | 487.20 | 460.55 | 396.36 | 172.77 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Mon 2026-11-30 | 690.46 | 453.09 | 230.51 | 81.99 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Mon 2026-11-30 | 152.55 | 181.16 | 113.88 | 32.16 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | Mon 2026-11-30 | 110.44 | 181.15 | 144.24 | 70.45 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | Mon 2026-11-30 | 168.39 | 151.90 | 76.28 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Mon 2026-11-30 | 127.46 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Mon 2026-11-30 | 365.37 | 320.86 | 202.84 | 80.63 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | Mon 2026-11-30 | 284.44 | 221.25 | 195.57 | 110.76 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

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
XLP | 2026-11-27 | 91.21 | 78.89 | +15.62% | above | PASS
RSP | 2026-11-27 | 217.70 | 176.29 | +23.49% | above | PASS
SOXX | 2026-11-27 | 137.91 | 89.59 | +53.94% | above | PASS
QQQ | 2026-11-27 | 658.15 | 509.25 | +29.24% | above | PASS
ACWI | 2026-11-27 | 151.55 | 121.66 | +24.57% | above | PASS
VTI | 2026-11-27 | 361.08 | 286.35 | +26.10% | above | PASS
XLK | 2026-11-27 | 161.85 | 120.58 | +34.23% | above | PASS
SPYM | 2026-11-27 | 86.15 | 68.16 | +26.40% | above | PASS
XLV | 2026-11-27 | 183.30 | 144.84 | +26.55% | above | PASS
XLI | 2026-11-27 | 166.95 | 136.56 | +22.25% | above | PASS
AAPL | 2026-11-27 | 354.00 | 228.35 | +55.02% | above | PASS
AMAT | 2026-11-27 | 331.63 | 234.08 | +41.67% | above | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | 2026-11-27 | 427.78 | 202.86 | +110.88% | above | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | 2026-11-27 | 182.13 | 101.00 | +80.32% | above | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | 2026-11-27 | 324.30 | 216.71 | +49.65% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-7.15% then -0.55%)
CRWD | 2026-11-27 | 235.24 | 99.43 | +136.59% | above | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | 2026-11-27 | 98.13 | 66.55 | +47.46% | above | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DELL | 2026-11-27 | 328.40 | 152.16 | +115.83% | above | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
IBM | 2026-11-27 | 245.24 | 213.24 | +15.00% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
LRCX | 2026-11-27 | 198.08 | 129.68 | +52.75% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
MSFT | 2026-11-27 | 487.20 | 413.95 | +17.70% | above | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | 2026-11-27 | 690.46 | 251.49 | +174.54% | above | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | 2026-11-27 | 152.55 | 124.79 | +22.24% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
ORCL | 2026-11-27 | 110.44 | 152.07 | -27.37% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PLTR | 2026-11-27 | 168.39 | 84.73 | +98.73% | above | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | 2026-11-27 | 127.46 | insufficient history (21 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-11-27 | 365.37 | 217.99 | +67.61% | above | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TXN | 2026-11-27 | 284.44 | 198.61 | +43.22% | above | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

