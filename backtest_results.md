# 5-Year 50-SMA Crossing Backtest — Forensic Edition

Window: 2018-01-01 to 2026-11-29.
Crossing = close falls below its 50 SMA after being at or above it the prior bar.
Alert = de-noised crossing: depth <= -1% OR below for 2+ bars. Data: Yahoo daily (max)
and monthly (15y); every event verified against stockanalysis.com full daily history.

## TradingView anchor verification (user's screenshots)

## XLP — Consumer Staples Select Sector SPDR Fund

- audit: daily: 335 calendar gaps > 15d (e.g. 1999-01-01 -> 1999-02-01)
- XLP 50m SMA at 2026-11 (incl. live month): computed 79.11 vs TradingView 78.71 (deviation 0.512%)
- XLP 50m SMA at 2026-11 (completed months only): computed 78.71 vs TradingView 78.71 (deviation 0.005%) MATCH

### 50-day SMA alerts (de-noised): 4 of 4 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2018-04-01 | 50.45 | 50.93 | -0.95% | 2 | no cross-source bar
Sat | 2018-12-01 | 50.78 | 52.28 | -2.87% | 1 | no cross-source bar
Sun | 2020-03-01 | 54.47 | 55.16 | -1.25% | 1 | no cross-source bar
Sun | 2023-10-01 | 67.86 | 68.91 | -1.52% | 1 | no cross-source bar

### 50-month SMA alerts (de-noised): 4 of 4 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2018-04-01 | 50.45 | 50.93 | -0.95% | 2 | no cross-source bar
Sat | 2018-12-01 | 50.78 | 52.28 | -2.87% | 1 | no cross-source bar
Sun | 2020-03-01 | 54.47 | 55.16 | -1.25% | 1 | no cross-source bar
Sun | 2023-10-01 | 67.86 | 68.91 | -1.52% | 1 | no cross-source bar

### Removed as noise: 0


## RSP — Invesco S&P 500 Equal Weight ETF

- audit: daily: 283 calendar gaps > 15d (e.g. 2003-05-01 -> 2003-06-01)

### 50-day SMA alerts (de-noised): 1 of 1 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2020-03-01 | 84.02 | 96.62 | -13.04% | 2 | no cross-source bar

### 50-month SMA alerts (de-noised): 1 of 1 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2020-03-01 | 84.02 | 96.62 | -13.04% | 2 | no cross-source bar

### Removed as noise: 0


## SOXX — iShares Semiconductor ETF

- audit: daily: 304 calendar gaps > 15d (e.g. 2001-08-01 -> 2001-09-01)

### 50-day SMA alerts (de-noised): 0 of 0 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---

### 50-month SMA alerts (de-noised): 0 of 0 raw

None in the window.

### Removed as noise: 0


## QQQ — Invesco QQQ Trust

- audit: daily: 332 calendar gaps > 15d (e.g. 1999-04-01 -> 1999-05-01)
- QQQ 50m SMA at 2025-11 (incl. live month): computed 414.28 vs TradingView 494.54 (deviation 16.229%)
- QQQ 50m SMA at 2025-11 (completed months only): computed 409.06 vs TradingView 494.54 (deviation 17.285%)
- QQQ 50m SMA at 2026-11 (incl. live month): computed 502.05 vs TradingView 494.54 (deviation 1.518%)
- QQQ 50m SMA at 2026-11 (completed months only): computed 494.58 vs TradingView 494.54 (deviation 0.009%) MATCH

### 50-day SMA alerts (de-noised): 1 of 1 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Thu | 2022-12-01 | 266.28 | 271.23 | -1.83% | 1 | no cross-source bar

### 50-month SMA alerts (de-noised): 1 of 1 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Thu | 2022-12-01 | 266.28 | 271.23 | -1.83% | 1 | no cross-source bar

### Removed as noise: 0


## ACWI — iShares MSCI ACWI ETF

- audit: daily: 224 calendar gaps > 15d (e.g. 2008-04-01 -> 2008-05-01)

### 50-day SMA alerts (de-noised): 2 of 2 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2020-03-01 | 62.57 | 67.72 | -7.61% | 1 | no cross-source bar
Thu | 2022-09-01 | 77.83 | 83.54 | -6.84% | 2 | no cross-source bar

### 50-month SMA alerts (de-noised): 2 of 2 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2020-03-01 | 62.57 | 67.72 | -7.61% | 1 | no cross-source bar
Thu | 2022-09-01 | 77.83 | 83.54 | -6.84% | 2 | no cross-source bar

### Removed as noise: 0


## VTI — Vanguard Total Stock Market ETF

- audit: daily: 305 calendar gaps > 15d (e.g. 2001-07-01 -> 2001-08-01)

### 50-day SMA alerts (de-noised): 1 of 2 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2020-03-01 | 128.91 | 132.91 | -3.01% | 1 | no cross-source bar

### 50-month SMA alerts (de-noised): 1 of 2 raw

Day | Month-end date | Close | 50m SMA | Gap | Months below | Cross-source check
--- | --- | --- | --- | --- | --- | ---
Sun | 2020-03-01 | 128.91 | 132.91 | -3.01% | 1 | no cross-source bar

### Removed as noise: 2

2022-09-01 (Thu), gap -0.07%, below 1 bars; 2022-09-01 (Thu), gap -0.07%, below 1 bars

## XLK — Technology Select Sector SPDR Fund

- audit: daily: 335 calendar gaps > 15d (e.g. 1999-01-01 -> 1999-02-01)

### 50-day SMA alerts (de-noised): 0 of 0 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---

### 50-month SMA alerts (de-noised): 0 of 0 raw

None in the window.

### Removed as noise: 0


## SPYM — SPDR Portfolio S&P 500 ETF

- audit: daily: 252 calendar gaps > 15d (e.g. 2005-12-01 -> 2006-01-01)

### 50-day SMA alerts (de-noised): 0 of 1 raw

Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check
--- | --- | --- | --- | --- | --- | ---

### 50-month SMA alerts (de-noised): 0 of 1 raw

None in the window.

### Removed as noise: 2

2020-03-01 (Sun), gap -0.65%, below 1 bars; 2020-03-01 (Sun), gap -0.65%, below 1 bars

## Current status (fresh data at run time)

Ticker | As of | Close | 50d SMA | Gap now | 50m SMA | Gap now | Cross-source
--- | --- | --- | --- | --- | --- | --- | ---
XLP | Fri 2026-11-27 | 92.68 | 79.11 | +17.15% | 78.71 | +17.74% | 92.68 (0.00%)
RSP | Fri 2026-11-27 | 218.38 | 176.28 | +23.88% | 174.70 | +25.00% | 218.38 (0.00%)
SOXX | Fri 2026-11-27 | 134.07 | 88.59 | +51.33% | 86.64 | +54.75% | 134.07 (0.00%)
QQQ | Fri 2026-11-27 | 650.99 | 502.05 | +29.67% | 494.58 | +31.62% | 650.99 (0.00%)
ACWI | Fri 2026-11-27 | 150.58 | 120.88 | +24.57% | 119.52 | +25.98% | 150.58 (0.00%)
VTI | Fri 2026-11-27 | 359.40 | 284.22 | +26.45% | 280.91 | +27.94% | 359.40 (0.00%)
XLK | Fri 2026-11-27 | 160.15 | 118.98 | +34.60% | 117.06 | +36.81% | 160.15 (0.00%)
SPYM | Fri 2026-11-27 | 85.75 | 67.63 | +26.79% | 66.82 | +28.32% | 85.75 (0.00%)

## Summary

Ticker | 50d raw | 50d alerts | 50m raw | 50m alerts | Noise removed
--- | --- | --- | --- | --- | ---
XLP | 4 | 4 | 4 | 4 | 0
RSP | 1 | 1 | 1 | 1 | 0
SOXX | 0 | 0 | 0 | 0 | 0
QQQ | 1 | 1 | 1 | 1 | 0
ACWI | 2 | 2 | 2 | 2 | 0
VTI | 2 | 1 | 2 | 1 | 2
XLK | 0 | 0 | 0 | 0 | 0
SPYM | 1 | 0 | 1 | 0 | 2
