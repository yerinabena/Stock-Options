# 20-month SMA episode ledger — attached stocks (saved artifact)

Generated 2026-11-30; window 2018-01-01 to date. Same format and de-noise rules as the 50-month ETF ledger. Month-end closes derived from the validated Yahoo daily series.

## Current 20-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)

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

## Consolidated ledger (2018-01-01 to date)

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

