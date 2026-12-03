# 200-week SMA episode ledger — passing tickers only (saved artifact)

Generated 2026-12-02; window 2018-01-01 → 2026-11-27 (last completed week-end). Crossing = completed week-end close falls below its 200-week SMA after being at or above it the prior week-end. Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes derived from the validated Yahoo daily series; Yahoo weekly bars autopsied in the overlap; drift-guard sealed baseline verification throughout. Only tickers passing the rule gate are included.

## Removed from analysis — FAILED the pass rule (price above 20m > 50m > 200m + last 2 monthly bars green)

Pass rule: the PRICE must be ABOVE the 20-month, 50-month and 200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 completed monthly bars must be rising (green). A ticker failing either is REMOVED from every consolidated table below until it passes again; its per-ticker section keeps the full history. SMA-ordering violations (20m/50m vs 200m) FAIL the pass rule: the full 20m > 50m > 200m stack order is required.

Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict
--- | --- | --- | --- | --- | --- | --- | --- | ---
XLP | Wed 2026-12-02 | 91.67 | 82.75 | 78.68 | 57.26 | above all 3 | — | PASS
RSP | Wed 2026-12-02 | 219.62 | 197.94 | 174.69 | 109.51 | above all 3 | — | PASS
SOXX | Wed 2026-12-02 | 141.16 | 124.28 | 86.71 | 35.42 | above all 3 | — | PASS
QQQ | Wed 2026-12-02 | 666.26 | 629.33 | 494.73 | 237.32 | above all 3 | — | PASS
ACWI | Wed 2026-12-02 | 153.10 | 143.85 | 119.54 | 78.35 | above all 3 | — | PASS
VTI | Wed 2026-12-02 | 364.51 | 339.05 | 280.94 | 162.50 | above all 3 | — | PASS
XLK | Wed 2026-12-02 | 164.07 | 152.18 | 117.09 | 53.15 | above all 3 | — | PASS
SPYM | Wed 2026-12-02 | 86.97 | 80.99 | 66.83 | 37.85 | above all 3 | — | PASS
XLV | Wed 2026-12-02 | 183.84 | 152.85 | 144.68 | 92.07 | above all 3 | — | PASS
XLI | Wed 2026-12-02 | 170.88 | 161.86 | 134.32 | 79.76 | above all 3 | — | PASS
AAPL | Wed 2026-12-02 | 350.95 | 272.08 | 223.73 | 94.01 | above all 3 | +3.49% then +2.72% | PASS
ALAB | Wed 2026-12-02 | 207.54 | 205.68 | n/a | n/a | above 20m and 50m (no 200m yet) | -27.33% then -15.25% | FAIL: insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | Wed 2026-12-02 | 331.23 | 329.08 | 226.82 | 88.73 | above all 3 | -23.72% then -14.99% | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | Wed 2026-12-02 | 457.75 | 306.08 | 195.86 | 69.10 | above all 3 | -17.48% then -15.26% | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | Wed 2026-12-02 | 198.88 | 146.34 | 96.96 | n/a | above 20m and 50m (no 200m yet) | -17.06% then +7.86% | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | Wed 2026-12-02 | 340.36 | 335.67 | 205.78 | 66.37 | above all 3 | -7.15% then -0.55% | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | Wed 2026-12-02 | 43.73 | 41.48 | 44.95 | n/a | below 50m | +28.01% then +2.37% | FAIL: price below 50m SMA
CDNS | Wed 2026-12-02 | 307.10 | 326.08 | 280.56 | 107.11 | below 20m | -0.70% then -6.40% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | Wed 2026-12-02 | 34.85 | n/a | n/a | n/a | n/a (insufficient history) | +4.92% then +20.43% | FAIL: insufficient history (< 21 monthly bars)
CRWD | Wed 2026-12-02 | 239.25 | 151.65 | 96.55 | n/a | above 20m and 50m (no 200m yet) | -5.41% then -6.07% | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | Wed 2026-12-02 | 101.44 | 86.22 | 65.61 | 41.46 | above all 3 | -2.90% then -6.10% | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | Wed 2026-12-02 | 188.00 | 170.82 | 132.54 | n/a | above 20m and 50m (no 200m yet) | -14.09% then -27.38% | FAIL: last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | Wed 2026-12-02 | 357.15 | 239.17 | 145.47 | n/a | above 20m and 50m (no 200m yet) | -21.13% then -22.60% | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | Wed 2026-12-02 | 153.67 | 113.65 | 107.70 | 53.41 | above all 3 | +0.21% then -5.22% | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | Wed 2026-12-02 | 147.84 | 111.55 | 86.21 | 33.03 | above all 3 | -23.88% then +6.13% | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | Wed 2026-12-02 | 115.73 | 114.14 | 67.86 | 35.36 | above all 3 | -19.80% then -11.93% | FAIL: last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | Wed 2026-12-02 | 252.66 | 263.32 | 209.37 | 164.23 | below 20m | +17.22% then -4.88% | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | Wed 2026-12-02 | 41.25 | 36.73 | 33.29 | n/a | above 20m and 50m (no 200m yet) | +10.33% then -3.78% | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | Wed 2026-12-02 | 199.11 | 205.70 | 125.13 | 44.82 | below 20m | -27.21% then -17.16% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | Wed 2026-12-02 | 121.92 | 90.65 | 77.51 | 31.08 | above all 3 | -25.99% then +23.06% | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | Wed 2026-12-02 | 270.88 | 311.70 | 302.02 | n/a | below 20m, 50m | +1.25% then -7.10% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | Wed 2026-12-02 | 476.54 | 466.14 | 401.44 | 175.08 | above all 3 | +1.76% then -6.65% | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | Wed 2026-12-02 | 719.51 | 483.27 | 243.32 | 85.39 | above all 3 | -16.93% then -21.96% | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | Wed 2026-12-02 | 151.72 | 183.36 | 116.69 | 32.92 | below 20m | -10.39% then -25.45% | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | Wed 2026-12-02 | 210.34 | 118.67 | 96.26 | n/a | above 20m and 50m (no 200m yet) | -0.42% then +3.82% | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | Wed 2026-12-02 | 107.19 | 179.69 | 145.22 | 70.89 | below 20m, 50m | -4.83% then -15.48% | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | Wed 2026-12-02 | 404.58 | 245.78 | 181.61 | n/a | above 20m and 50m (no 200m yet) | -7.91% then +10.41% | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | Wed 2026-12-02 | 183.84 | 156.10 | 79.49 | n/a | above 20m and 50m (no 200m yet) | -1.57% then -8.54% | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | Wed 2026-12-02 | 131.38 | n/a | n/a | n/a | n/a (insufficient history) | -18.97% then -14.58% | FAIL: insufficient history (< 21 monthly bars)
TSM | Wed 2026-12-02 | 370.61 | 330.83 | 208.78 | 82.41 | above all 3 | -10.97% then -10.04% | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | Wed 2026-12-02 | 194.10 | 155.53 | 105.05 | n/a | above 20m and 50m (no 200m yet) | -29.89% then -8.56% | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | Wed 2026-12-02 | 284.85 | 226.48 | 198.17 | 112.06 | above all 3 | +7.41% then -5.45% | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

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
XLP | 2026-11-27 | 91.67 | 78.89 | +16.20% | above | PASS
RSP | 2026-11-27 | 219.62 | 176.29 | +24.58% | above | PASS
SOXX | 2026-11-27 | 141.16 | 89.59 | +57.57% | above | PASS
QQQ | 2026-11-27 | 666.26 | 509.25 | +30.83% | above | PASS
ACWI | 2026-11-27 | 153.10 | 121.66 | +25.84% | above | PASS
VTI | 2026-11-27 | 364.51 | 286.35 | +27.30% | above | PASS
XLK | 2026-11-27 | 164.07 | 120.58 | +36.07% | above | PASS
SPYM | 2026-11-27 | 86.97 | 68.16 | +27.60% | above | PASS
XLV | 2026-11-27 | 183.84 | 144.84 | +26.92% | above | PASS
XLI | 2026-11-27 | 170.88 | 136.56 | +25.13% | above | PASS
AAPL | 2026-11-27 | 350.95 | 228.35 | +53.69% | above | PASS
ALAB | 2026-11-27 | 207.54 | insufficient history (141 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history for 50m SMA (< 51 monthly bars); last 2 monthly bars not both green (-27.33% then -15.25%)
AMAT | 2026-11-27 | 331.23 | 234.08 | +41.50% | above | FAIL: last 2 monthly bars not both green (-23.72% then -14.99%)
AMD | 2026-11-27 | 457.75 | 202.86 | +125.65% | above | FAIL: last 2 monthly bars not both green (-17.48% then -15.26%)
ANET | 2026-11-27 | 198.88 | 101.00 | +96.90% | above | FAIL: last 2 monthly bars not both green (-17.06% then +7.86%)
AVGO | 2026-11-27 | 340.36 | 216.71 | +57.06% | above | FAIL: last 2 monthly bars not both green (-7.15% then -0.55%)
BSY | 2026-11-27 | 43.73 | 45.46 | -3.80% | NO — BELOW 200w | FAIL: price below 50m SMA
CDNS | 2026-11-27 | 307.10 | 288.91 | +6.29% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-0.70% then -6.40%)
CHYM | 2026-11-27 | 34.85 | insufficient history (77 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
CRWD | 2026-11-27 | 239.25 | 99.43 | +140.62% | above | FAIL: last 2 monthly bars not both green (-5.41% then -6.07%)
CSCO | 2026-11-27 | 101.44 | 66.55 | +52.44% | above | FAIL: last 2 monthly bars not both green (-2.90% then -6.10%)
DDOG | 2026-11-27 | 188.00 | 135.38 | +38.87% | above | FAIL: last 2 monthly bars not both green (-14.09% then -27.38%)
DELL | 2026-11-27 | 357.15 | 152.16 | +134.73% | above | FAIL: last 2 monthly bars not both green (-21.13% then -22.60%)
ENTG | 2026-11-27 | 153.67 | 109.53 | +40.30% | above | FAIL: last 2 monthly bars not both green (+0.21% then -5.22%)
FTNT | 2026-11-27 | 147.84 | 87.90 | +68.19% | above | FAIL: last 2 monthly bars not both green (-23.88% then +6.13%)
GLW | 2026-11-27 | 115.73 | 69.26 | +67.08% | above | FAIL: last 2 monthly bars not both green (-19.80% then -11.93%)
IBM | 2026-11-27 | 252.66 | 213.24 | +18.48% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (+17.22% then -4.88%)
IOT | 2026-11-27 | 41.25 | 35.16 | +17.32% | above | FAIL: last 2 monthly bars not both green (+10.33% then -3.78%)
LRCX | 2026-11-27 | 199.11 | 129.68 | +53.54% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-27.21% then -17.16%)
LSCC | 2026-11-27 | 121.92 | 78.12 | +56.07% | above | FAIL: last 2 monthly bars not both green (-25.99% then +23.06%)
MDB | 2026-11-27 | 270.88 | 309.74 | -12.55% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (+1.25% then -7.10%)
MSFT | 2026-11-27 | 476.54 | 413.95 | +15.12% | above | FAIL: last 2 monthly bars not both green (+1.76% then -6.65%)
MU | 2026-11-27 | 719.51 | 251.49 | +186.10% | above | FAIL: last 2 monthly bars not both green (-16.93% then -21.96%)
NVDA | 2026-11-27 | 151.72 | 124.79 | +21.58% | above | FAIL: price below 20m SMA; last 2 monthly bars not both green (-10.39% then -25.45%)
OKTA | 2026-11-27 | 210.34 | 96.85 | +117.19% | above | FAIL: last 2 monthly bars not both green (-0.42% then +3.82%)
ORCL | 2026-11-27 | 107.19 | 152.07 | -29.51% | NO — BELOW 200w | FAIL: price below 20m SMA; price below 50m SMA; last 2 monthly bars not both green (-4.83% then -15.48%)
PANW | 2026-11-27 | 404.58 | 185.07 | +118.61% | above | FAIL: last 2 monthly bars not both green (-7.91% then +10.41%)
PLTR | 2026-11-27 | 183.84 | 84.73 | +116.96% | above | FAIL: last 2 monthly bars not both green (-1.57% then -8.54%)
SKHY | 2026-11-27 | 131.38 | insufficient history (21 completed weekly bars; need 200+) | n/a | n/a | FAIL: insufficient history (< 21 monthly bars)
TSM | 2026-11-27 | 370.61 | 217.99 | +70.02% | above | FAIL: last 2 monthly bars not both green (-10.97% then -10.04%)
TWLO | 2026-11-27 | 194.10 | 107.32 | +80.87% | above | FAIL: last 2 monthly bars not both green (-29.89% then -8.56%)
TXN | 2026-11-27 | 284.85 | 198.61 | +43.42% | above | FAIL: last 2 monthly bars not both green (+7.41% then -5.45%)

