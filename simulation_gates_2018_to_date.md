# Gate simulation — full episode detail, 2018-01-01 → date (rolling)

Offline recomputation from the **sealed baseline** (`data/baseline/month_end_closes.json`, append-only, drift-guarded) — no network, so the numbers below cannot drift. This is the independent simulation companion to the committed ledgers; the engines remain canonical and the four-eyes verifier (`verify_pipeline.py`, 287 checks) reconciles the two.

**De-noise rules (user-mandated, boundary-pinned by selftests):**

- Monthly/weekly tiers (20m, 50m, 200w): depth ≤ −1% OR ≥ 2 bars below, AND span ≥ 60 days.
- Daily tier: ≥ 4 bars below AND span ≥ 4 days.
- Pass rule (strict): price above 20m, 50m, 200m AND 20m > 50m > 200m stack order; stocks additionally last 2 monthly bars green.

## Pass-rule snapshot (strict stack order, latest completed month)

| Ticker | Close | 20m | 50m | 200m | Stack order | Verdict |
|---|---|---|---|---|---|---|
| XLP | 91.21 | 82.27 | 78.20 | 56.94 | OK | PASS |
| RSP | 217.70 | 195.71 | 172.88 | 108.63 | OK | PASS |
| SOXX | 137.91 | 120.52 | 84.67 | 34.76 | OK | PASS |
| QQQ | 658.15 | 619.87 | 486.91 | 234.27 | OK | PASS |
| ACWI | 151.55 | 142.09 | 118.07 | 77.81 | OK | PASS |
| VTI | 361.08 | 334.74 | 277.31 | 160.99 | OK | PASS |
| XLK | 161.85 | 149.25 | 115.04 | 52.40 | OK | PASS |
| SPYM | 86.15 | 79.97 | 65.95 | 37.48 | OK | PASS |
| XLV | 183.30 | 150.98 | 143.44 | 91.32 | OK | PASS |
| XLI | 166.95 | 160.07 | 132.64 | 79.08 | OK | PASS |
| AAPL | 354.00 | 265.49 | 219.42 | 87.42 | OK | PASS |
| AMAT | 331.63 | 319.75 | 221.83 | 87.42 | OK | FAIL (price/green) |
| AMD | 427.78 | 289.83 | 188.58 | 69.69 | OK | FAIL (price/green) |
| ANET | 182.13 | 141.11 | 93.88 | n/a | — | FAIL (price/green) |
| AVGO | 324.30 | 327.83 | 200.18 | 64.76 | OK | FAIL (price/green) |
| CRWD | 235.24 | 144.29 | 92.67 | n/a | — | FAIL (price/green) |
| CSCO | 98.13 | 84.39 | 64.45 | 41.10 | OK | FAIL (price/green) |
| DELL | 328.40 | 227.31 | 139.59 | n/a | — | FAIL (price/green) |
| IBM | 245.24 | 263.49 | 206.84 | 143.83 | OK | FAIL (price/green) |
| LRCX | 198.08 | 199.43 | 121.90 | 43.04 | OK | FAIL (price/green) |
| MSFT | 487.20 | 460.55 | 396.36 | 170.23 | OK | FAIL (price/green) |
| MU | 690.46 | 453.09 | 230.51 | 83.18 | OK | FAIL (price/green) |
| NVDA | 152.55 | 181.16 | 113.88 | 32.16 | OK | FAIL (price/green) |
| ORCL | 110.44 | 181.15 | 144.24 | 65.25 | OK | FAIL (price/green) |
| PLTR | 168.39 | 151.90 | 76.28 | n/a | — | FAIL (price/green) |
| SKHY | 127.46 | n/a | n/a | n/a | — | FAIL (price/green) |
| TSM | 365.37 | 320.86 | 202.84 | 80.63 | OK | FAIL (price/green) |
| TXN | 284.44 | 221.25 | 195.57 | 107.26 | OK | FAIL (price/green) |

**Passing: 11/28** — XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI, AAPL. Failing: 17/28.

## Per-ticker summary — verified episode counts 2018-01-01 → date

| Ticker | 20m | 50m | 50d | 200w | Total | Deepest 20m | Deepest 50d | Now below |
|---|---|---|---|---|---|---|---|---|
| XLP | 3 | 1 | 38 | 0 | 42 | -7.9% | -20.8% | — |
| RSP | 4 | 0 | 38 | 0 | 42 | -19.7% | -33.6% | — |
| SOXX | 3 | 0 | 39 | 0 | 42 | -27.3% | -28.0% | 50d |
| QQQ | 1 | 0 | 34 | 0 | 35 | -21.3% | -22.4% | 50d |
| ACWI | 3 | 1 | 39 | 0 | 43 | -19.3% | -27.5% | 50d |
| VTI | 1 | 0 | 34 | 0 | 35 | -16.9% | -28.6% | 50d |
| XLK | 1 | 0 | 33 | 0 | 34 | -19.1% | -23.8% | 50d |
| SPYM | 1 | 0 | 32 | 0 | 33 | -15.5% | -28.1% | 50d |
| XLV | 3 | 1 | 39 | 1 | 44 | -9.2% | -23.9% | — |
| XLI | 3 | 1 | 42 | 0 | 46 | -21.3% | -36.2% | 50d |
| AAPL | 3 | 0 | 40 | 0 | 43 | -14.5% | -24.8% | — |
| AMAT | 4 | 0 | 36 | 0 | 40 | -34.8% | -35.3% | 50d |
| AMD | 3 | 2 | 42 | 1 | 48 | -39.6% | -37.7% | 50d |
| ANET | 2 | 1 | 46 | 0 | 49 | -23.2% | -31.9% | 50d |
| AVGO | 3 | 0 | 48 | 0 | 51 | -15.1% | -42.3% | 50d |
| CRWD | 2 | 0 | 31 | 1 | 34 | -47.4% | -42.9% | 50d |
| CSCO | 4 | 3 | 40 | 3 | 50 | -23.3% | -27.2% | 50d |
| DELL | 3 | 0 | 35 | 0 | 38 | -29.9% | -41.0% | 50d |
| IBM | 8 | 2 | 38 | 1 | 49 | -22.8% | -29.6% | 20m |
| LRCX | 4 | 0 | 42 | 0 | 46 | -35.0% | -36.2% | 50d |
| MSFT | 3 | 0 | 35 | 0 | 38 | -17.2% | -19.5% | 50d |
| MU | 3 | 1 | 45 | 3 | 52 | -34.0% | -36.8% | 50d |
| NVDA | 2 | 0 | 38 | 0 | 40 | -39.7% | -39.4% | 50d |
| ORCL | 4 | 1 | 41 | 1 | 47 | -38.5% | -33.0% | 20m, 50m, 50d, 200w |
| PLTR | 1 | 0 | 31 | 0 | 32 | -12.5% | -43.3% | 50d |
| SKHY | 0 | 0 | 1 | 0 | 1 | — | -34.0% | 50d |
| TSM | 4 | 2 | 38 | 2 | 46 | -40.7% | -24.5% | 50d |
| TXN | 6 | 2 | 41 | 1 | 50 | -16.3% | -24.5% | 50d |

Deepest columns show the single worst close-vs-SMA gap of any verified episode in that tier. 'Now below' lists tiers with an ONGOING episode as of the last sealed bar.

## XLP — 20-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-28 | 8 | 245 | 53.41 | 54.38 | -1.79% | -7.88% (Thu 2018-05-31) | Wed 2018-10-31 | recovered |
| 2 | Thu 2023-08-31 | 5 | 153 | 72.76 | 74.16 | -1.88% | -7.61% (Tue 2023-10-31) | Wed 2024-01-31 | recovered |
| 3 | Tue 2025-09-30 | 4 | 122 | 78.37 | 79.69 | -1.66% | -4.39% (Fri 2025-10-31) | Fri 2026-01-30 | recovered |

## XLP — 50-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-04-30 | 2 | 60 | 50.45 | 50.93 | -0.95% | -2.75% (Thu 2018-05-31) | Fri 2018-06-29 | recovered |

## XLP — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2018-02-02 | 87 | 126 | 56.47 | 56.85 | -0.67% | -7.70% (Fri 2018-03-23) | Fri 2018-06-08 | recovered |
| 2 | Tue 2018-09-25 | 5 | 7 | 53.86 | 53.95 | -0.16% | -0.28% (Mon 2018-10-01) | Tue 2018-10-02 | recovered |
| 3 | Tue 2018-10-09 | 8 | 10 | 54.06 | 54.14 | -0.14% | -3.74% (Thu 2018-10-11) | Fri 2018-10-19 | recovered |
| 4 | Fri 2018-12-14 | 31 | 48 | 54.50 | 54.93 | -0.78% | -10.87% (Mon 2018-12-24) | Thu 2019-01-31 | recovered |
| 5 | Wed 2019-05-29 | 4 | 6 | 56.17 | 56.49 | -0.56% | -1.65% (Fri 2019-05-31) | Tue 2019-06-04 | recovered |
| 6 | Thu 2019-11-07 | 4 | 6 | 60.80 | 60.91 | -0.19% | -0.40% (Mon 2019-11-11) | Wed 2019-11-13 | recovered |
| 7 | Mon 2020-02-24 | 7 | 9 | 63.16 | 63.42 | -0.41% | -8.27% (Fri 2020-02-28) | Wed 2020-03-04 | recovered |
| 8 | Thu 2020-03-05 | 27 | 40 | 62.03 | 63.11 | -1.71% | -20.78% (Mon 2020-03-23) | Tue 2020-04-14 | recovered |
| 9 | Wed 2020-06-24 | 4 | 6 | 57.91 | 58.66 | -1.28% | -2.50% (Fri 2020-06-26) | Tue 2020-06-30 | recovered |
| 10 | Mon 2020-09-21 | 7 | 9 | 62.83 | 63.66 | -1.31% | -2.35% (Wed 2020-09-23) | Wed 2020-09-30 | recovered |
| 11 | Mon 2020-10-26 | 8 | 10 | 64.55 | 64.76 | -0.33% | -3.68% (Fri 2020-10-30) | Thu 2020-11-05 | recovered |
| 12 | Mon 2021-01-11 | 40 | 58 | 66.33 | 66.54 | -0.32% | -3.94% (Fri 2021-02-26) | Wed 2021-03-10 | recovered |
| 13 | Wed 2021-06-16 | 19 | 28 | 69.79 | 70.21 | -0.60% | -2.03% (Fri 2021-06-18) | Wed 2021-07-14 | recovered |
| 14 | Fri 2021-09-17 | 25 | 35 | 71.36 | 71.64 | -0.39% | -3.79% (Thu 2021-09-30) | Fri 2021-10-22 | recovered |
| 15 | Fri 2022-02-11 | 4 | 6 | 75.25 | 75.61 | -0.47% | -0.86% (Mon 2022-02-14) | Thu 2022-02-17 | recovered |
| 16 | Tue 2022-02-22 | 23 | 31 | 75.44 | 75.99 | -0.72% | -5.56% (Fri 2022-03-11) | Fri 2022-03-25 | recovered |
| 17 | Wed 2022-05-18 | 44 | 65 | 71.83 | 76.42 | -6.01% | -8.81% (Fri 2022-06-17) | Fri 2022-07-22 | recovered |
| 18 | Tue 2022-08-30 | 8 | 13 | 73.56 | 73.92 | -0.49% | -2.58% (Tue 2022-09-06) | Mon 2022-09-12 | recovered |
| 19 | Tue 2022-09-13 | 31 | 43 | 71.79 | 74.16 | -3.19% | -9.10% (Fri 2022-09-30) | Wed 2022-10-26 | recovered |
| 20 | Thu 2023-01-12 | 49 | 71 | 74.39 | 74.75 | -0.48% | -3.80% (Thu 2023-01-19) | Fri 2023-03-24 | recovered |
| 21 | Mon 2023-05-22 | 39 | 58 | 74.77 | 75.20 | -0.57% | -3.63% (Tue 2023-05-30) | Wed 2023-07-19 | recovered |
| 22 | Tue 2023-08-15 | 63 | 90 | 73.63 | 74.36 | -0.98% | -7.56% (Fri 2023-10-06) | Mon 2023-11-13 | recovered |
| 23 | Thu 2024-04-04 | 12 | 18 | 74.21 | 74.50 | -0.39% | -2.11% (Mon 2024-04-15) | Mon 2024-04-22 | recovered |
| 24 | Fri 2024-06-28 | 4 | 7 | 76.58 | 76.82 | -0.32% | -1.08% (Mon 2024-07-01) | Fri 2024-07-05 | recovered |
| 25 | Mon 2024-10-07 | 5 | 7 | 80.66 | 81.48 | -1.00% | -1.00% (Mon 2024-10-07) | Mon 2024-10-14 | recovered |
| 26 | Mon 2024-10-21 | 24 | 32 | 81.55 | 82.15 | -0.73% | -3.13% (Wed 2024-11-06) | Fri 2024-11-22 | recovered |
| 27 | Tue 2024-12-17 | 25 | 41 | 81.47 | 81.48 | -0.01% | -5.22% (Fri 2025-01-10) | Mon 2025-01-27 | recovered |
| 28 | Tue 2025-01-28 | 9 | 13 | 78.76 | 79.92 | -1.45% | -1.45% (Tue 2025-02-04) | Mon 2025-02-10 | recovered |
| 29 | Tue 2025-03-18 | 7 | 9 | 79.75 | 79.82 | -0.09% | -1.67% (Tue 2025-03-25) | Thu 2025-03-27 | recovered |
| 30 | Fri 2025-04-04 | 6 | 10 | 78.46 | 80.64 | -2.70% | -5.22% (Tue 2025-04-08) | Mon 2025-04-14 | recovered |
| 31 | Tue 2025-06-24 | 5 | 7 | 81.33 | 81.44 | -0.13% | -1.52% (Thu 2025-06-26) | Tue 2025-07-01 | recovered |
| 32 | Tue 2025-07-08 | 10 | 14 | 81.35 | 81.45 | -0.12% | -1.65% (Tue 2025-07-15) | Tue 2025-07-22 | recovered |
| 33 | Mon 2025-07-28 | 7 | 9 | 80.66 | 81.44 | -0.96% | -1.94% (Thu 2025-07-31) | Wed 2025-08-06 | recovered |
| 34 | Mon 2025-08-25 | 65 | 92 | 81.06 | 81.34 | -0.34% | -4.25% (Mon 2025-11-03) | Tue 2025-11-25 | recovered |
| 35 | Wed 2025-12-31 | 5 | 8 | 77.68 | 77.95 | -0.34% | -1.49% (Wed 2026-01-07) | Thu 2026-01-08 | recovered |
| 36 | Tue 2026-03-17 | 31 | 44 | 84.70 | 84.86 | -0.19% | -4.85% (Tue 2026-03-24) | Thu 2026-04-30 | recovered |
| 37 | Fri 2026-05-29 | 5 | 7 | 82.91 | 83.04 | -0.16% | -1.48% (Tue 2026-06-02) | Fri 2026-06-05 | recovered |
| 38 | Fri 2026-09-04 | 25 | 38 | 84.58 | 85.03 | -0.53% | -4.87% (Thu 2026-10-01) | Mon 2026-10-12 | recovered |

## XLP — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## RSP — 20-month SMA ledger

Sealed month-end history: 2003-05-01 → 2026-11-30 (283 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2020-02-28 | 5 | 154 | 103.47 | 105.69 | -2.10% | -19.71% (Tue 2020-03-31) | Fri 2020-07-31 | recovered |
| 2 | Thu 2022-06-30 | 7 | 215 | 134.23 | 146.70 | -8.50% | -14.32% (Fri 2022-09-30) | Tue 2023-01-31 | recovered |
| 3 | Tue 2023-02-28 | 4 | 122 | 146.60 | 148.65 | -1.38% | -5.14% (Wed 2023-05-31) | Fri 2023-06-30 | recovered |
| 4 | Fri 2023-09-29 | 2 | 62 | 141.69 | 145.50 | -2.62% | -6.05% (Tue 2023-10-31) | Thu 2023-11-30 | recovered |

## RSP — 50-month SMA ledger

Sealed month-end history: 2003-05-01 → 2026-11-30 (283 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## RSP — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 13 | 18 | 99.23 | 102.21 | -2.92% | -5.38% (Thu 2018-02-08) | Fri 2018-02-23 | recovered |
| 2 | Tue 2018-02-27 | 8 | 10 | 101.94 | 102.56 | -0.60% | -2.74% (Thu 2018-03-01) | Fri 2018-03-09 | recovered |
| 3 | Wed 2018-03-14 | 22 | 33 | 102.72 | 102.82 | -0.09% | -5.10% (Fri 2018-03-23) | Mon 2018-04-16 | recovered |
| 4 | Fri 2018-04-20 | 5 | 7 | 100.28 | 100.60 | -0.32% | -1.24% (Tue 2018-04-24) | Fri 2018-04-27 | recovered |
| 5 | Mon 2018-04-30 | 7 | 9 | 99.85 | 100.67 | -0.82% | -1.79% (Thu 2018-05-03) | Wed 2018-05-09 | recovered |
| 6 | Thu 2018-10-04 | 41 | 60 | 105.93 | 106.38 | -0.42% | -8.12% (Wed 2018-10-24) | Mon 2018-12-03 | recovered |
| 7 | Tue 2018-12-04 | 29 | 44 | 99.80 | 101.61 | -1.78% | -12.69% (Mon 2018-12-24) | Thu 2019-01-17 | recovered |
| 8 | Mon 2019-05-13 | 19 | 28 | 103.35 | 105.53 | -2.07% | -4.58% (Fri 2019-05-31) | Mon 2019-06-10 | recovered |
| 9 | Fri 2019-08-02 | 23 | 34 | 106.46 | 106.96 | -0.47% | -4.60% (Wed 2019-08-14) | Thu 2019-09-05 | recovered |
| 10 | Tue 2019-10-01 | 8 | 10 | 106.40 | 106.82 | -0.39% | -2.29% (Tue 2019-10-08) | Fri 2019-10-11 | recovered |
| 11 | Mon 2020-02-24 | 44 | 63 | 114.01 | 116.31 | -1.98% | -33.57% (Mon 2020-03-23) | Mon 2020-04-27 | recovered |
| 12 | Mon 2020-09-21 | 10 | 14 | 106.56 | 108.93 | -2.18% | -3.96% (Wed 2020-09-23) | Mon 2020-10-05 | recovered |
| 13 | Tue 2020-10-27 | 5 | 7 | 110.15 | 110.60 | -0.41% | -3.39% (Wed 2020-10-28) | Tue 2020-11-03 | recovered |
| 14 | Thu 2021-07-15 | 4 | 6 | 150.43 | 150.46 | -0.02% | -2.51% (Mon 2021-07-19) | Wed 2021-07-21 | recovered |
| 15 | Fri 2021-09-17 | 4 | 6 | 153.04 | 153.51 | -0.30% | -2.46% (Tue 2021-09-21) | Thu 2021-09-23 | recovered |
| 16 | Tue 2021-09-28 | 12 | 16 | 152.00 | 153.75 | -1.14% | -2.58% (Thu 2021-09-30) | Thu 2021-10-14 | recovered |
| 17 | Tue 2021-11-30 | 5 | 7 | 153.59 | 156.71 | -1.99% | -3.24% (Wed 2021-12-01) | Tue 2021-12-07 | recovered |
| 18 | Tue 2022-01-18 | 16 | 22 | 159.01 | 159.93 | -0.57% | -5.13% (Thu 2022-01-27) | Wed 2022-02-09 | recovered |
| 19 | Thu 2022-02-10 | 24 | 35 | 157.40 | 158.30 | -0.57% | -5.44% (Tue 2022-03-08) | Thu 2022-03-17 | recovered |
| 20 | Fri 2022-04-22 | 60 | 89 | 152.39 | 154.99 | -1.68% | -11.43% (Thu 2022-06-16) | Wed 2022-07-20 | recovered |
| 21 | Wed 2022-08-31 | 4 | 7 | 140.76 | 141.91 | -0.81% | -1.94% (Tue 2022-09-06) | Wed 2022-09-07 | recovered |
| 22 | Tue 2022-09-13 | 32 | 44 | 141.28 | 143.05 | -1.24% | -10.55% (Fri 2022-09-30) | Thu 2022-10-27 | recovered |
| 23 | Thu 2022-12-22 | 7 | 13 | 140.39 | 141.09 | -0.50% | -1.68% (Wed 2022-12-28) | Wed 2023-01-04 | recovered |
| 24 | Fri 2023-02-24 | 4 | 6 | 146.85 | 147.24 | -0.27% | -0.67% (Wed 2023-03-01) | Thu 2023-03-02 | recovered |
| 25 | Tue 2023-03-07 | 28 | 41 | 146.43 | 147.90 | -1.00% | -6.81% (Thu 2023-03-23) | Mon 2023-04-17 | recovered |
| 26 | Tue 2023-05-02 | 12 | 16 | 142.84 | 143.63 | -0.55% | -1.89% (Thu 2023-05-04) | Thu 2023-05-18 | recovered |
| 27 | Tue 2023-05-23 | 7 | 10 | 141.55 | 142.41 | -0.61% | -2.03% (Wed 2023-05-31) | Fri 2023-06-02 | recovered |
| 28 | Tue 2023-08-15 | 11 | 15 | 149.25 | 150.06 | -0.54% | -2.57% (Thu 2023-08-24) | Wed 2023-08-30 | recovered |
| 29 | Thu 2023-08-31 | 52 | 75 | 149.92 | 150.49 | -0.38% | -6.90% (Fri 2023-10-27) | Tue 2023-11-14 | recovered |
| 30 | Fri 2024-04-12 | 17 | 25 | 161.98 | 163.42 | -0.88% | -2.67% (Thu 2024-04-18) | Tue 2024-05-07 | recovered |
| 31 | Wed 2024-06-26 | 9 | 14 | 163.96 | 164.28 | -0.19% | -0.97% (Mon 2024-07-01) | Wed 2024-07-10 | recovered |
| 32 | Mon 2024-12-16 | 22 | 36 | 181.56 | 181.90 | -0.19% | -4.17% (Thu 2024-12-19) | Tue 2025-01-21 | recovered |
| 33 | Mon 2025-03-03 | 43 | 60 | 178.26 | 179.03 | -0.43% | -13.10% (Tue 2025-04-08) | Fri 2025-05-02 | recovered |
| 34 | Wed 2025-10-29 | 9 | 13 | 188.33 | 188.86 | -0.28% | -1.47% (Thu 2025-11-06) | Tue 2025-11-11 | recovered |
| 35 | Thu 2025-11-13 | 8 | 12 | 188.03 | 188.86 | -0.44% | -3.35% (Thu 2025-11-20) | Tue 2025-11-25 | recovered |
| 36 | Fri 2026-03-06 | 23 | 34 | 198.15 | 199.27 | -0.56% | -5.30% (Mon 2026-03-30) | Thu 2026-04-09 | recovered |
| 37 | Tue 2026-09-08 | 30 | 42 | 216.73 | 217.25 | -0.24% | -4.04% (Wed 2026-09-30) | Tue 2026-10-20 | recovered |
| 38 | Thu 2026-11-19 | 4 | 6 | 211.63 | 214.95 | -1.54% | -3.43% (Fri 2026-11-20) | Wed 2026-11-25 | recovered |

## RSP — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SOXX — 20-month SMA ledger

Sealed month-end history: 2001-08-01 → 2026-11-30 (304 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-10-31 | 3 | 92 | 18.11 | 18.56 | -2.44% | -7.51% (Mon 2018-12-31) | Thu 2019-01-31 | recovered |
| 2 | Fri 2022-04-29 | 11 | 336 | 44.53 | 47.98 | -7.20% | -27.28% (Fri 2022-09-30) | Fri 2023-03-31 | recovered |
| 3 | Mon 2025-03-31 | 3 | 91 | 62.72 | 68.89 | -8.95% | -11.33% (Wed 2025-04-30) | Mon 2025-06-30 | recovered |

## SOXX — 50-month SMA ledger

Sealed month-end history: 2001-08-01 → 2026-11-30 (304 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SOXX — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-07 | 5 | 7 | 19.18 | 19.56 | -1.98% | -5.95% (Thu 2018-02-08) | Wed 2018-02-14 | recovered |
| 2 | Tue 2018-03-27 | 14 | 21 | 20.01 | 20.42 | -2.00% | -6.03% (Fri 2018-04-06) | Tue 2018-04-17 | recovered |
| 3 | Wed 2018-04-18 | 15 | 21 | 20.24 | 20.24 | -0.02% | -7.56% (Wed 2018-04-25) | Wed 2018-05-09 | recovered |
| 4 | Mon 2018-06-25 | 10 | 15 | 20.09 | 20.38 | -1.43% | -4.08% (Tue 2018-07-03) | Tue 2018-07-10 | recovered |
| 5 | Wed 2018-07-11 | 11 | 15 | 20.15 | 20.55 | -1.93% | -2.10% (Mon 2018-07-16) | Thu 2018-07-26 | recovered |
| 6 | Fri 2018-07-27 | 4 | 6 | 20.68 | 20.68 | -0.02% | -0.98% (Mon 2018-07-30) | Thu 2018-08-02 | recovered |
| 7 | Fri 2018-08-10 | 10 | 14 | 20.44 | 20.70 | -1.25% | -2.92% (Fri 2018-08-17) | Fri 2018-08-24 | recovered |
| 8 | Tue 2018-09-25 | 48 | 69 | 20.66 | 20.68 | -0.08% | -14.30% (Wed 2018-10-24) | Mon 2018-12-03 | recovered |
| 9 | Tue 2018-12-04 | 23 | 36 | 18.27 | 18.77 | -2.67% | -10.99% (Mon 2018-12-24) | Wed 2019-01-09 | recovered |
| 10 | Mon 2019-05-13 | 31 | 44 | 21.31 | 21.98 | -3.06% | -10.79% (Tue 2019-05-28) | Wed 2019-06-26 | recovered |
| 11 | Fri 2019-08-23 | 4 | 6 | 21.87 | 22.38 | -2.28% | -2.28% (Fri 2019-08-23) | Thu 2019-08-29 | recovered |
| 12 | Mon 2020-02-24 | 35 | 50 | 27.18 | 28.28 | -3.88% | -27.99% (Mon 2020-03-16) | Tue 2020-04-14 | recovered |
| 13 | Wed 2021-03-03 | 8 | 12 | 44.95 | 45.06 | -0.26% | -7.65% (Mon 2021-03-08) | Mon 2021-03-15 | recovered |
| 14 | Fri 2021-04-30 | 5 | 7 | 46.89 | 46.89 | -0.00% | -2.57% (Tue 2021-05-04) | Fri 2021-05-07 | recovered |
| 15 | Mon 2021-05-10 | 10 | 14 | 44.83 | 46.78 | -4.16% | -7.70% (Wed 2021-05-12) | Mon 2021-05-24 | recovered |
| 16 | Tue 2021-08-17 | 4 | 6 | 49.41 | 49.47 | -0.13% | -1.48% (Wed 2021-08-18) | Mon 2021-08-23 | recovered |
| 17 | Tue 2021-09-28 | 14 | 20 | 50.36 | 51.08 | -1.41% | -5.47% (Mon 2021-10-04) | Mon 2021-10-18 | recovered |
| 18 | Tue 2022-01-18 | 44 | 63 | 56.80 | 58.99 | -3.71% | -14.83% (Thu 2022-01-27) | Tue 2022-03-22 | recovered |
| 19 | Tue 2022-04-05 | 40 | 58 | 49.99 | 51.99 | -3.83% | -12.23% (Wed 2022-05-11) | Thu 2022-06-02 | recovered |
| 20 | Wed 2022-06-08 | 27 | 41 | 46.23 | 46.75 | -1.12% | -14.66% (Fri 2022-07-01) | Tue 2022-07-19 | recovered |
| 21 | Mon 2022-08-29 | 50 | 71 | 42.00 | 42.75 | -1.76% | -17.97% (Fri 2022-10-14) | Tue 2022-11-08 | recovered |
| 22 | Thu 2022-12-22 | 9 | 15 | 38.73 | 39.11 | -0.96% | -4.71% (Wed 2022-12-28) | Fri 2023-01-06 | recovered |
| 23 | Wed 2023-04-19 | 18 | 26 | 46.70 | 46.88 | -0.39% | -4.75% (Tue 2023-04-25) | Mon 2023-05-15 | recovered |
| 24 | Wed 2023-08-09 | 15 | 21 | 55.64 | 56.16 | -0.92% | -5.58% (Thu 2023-08-17) | Wed 2023-08-30 | recovered |
| 25 | Thu 2023-09-07 | 25 | 35 | 55.17 | 56.30 | -2.01% | -8.09% (Thu 2023-09-21) | Thu 2023-10-12 | recovered |
| 26 | Fri 2023-10-13 | 17 | 25 | 52.97 | 54.20 | -2.27% | -8.56% (Thu 2023-10-26) | Tue 2023-11-07 | recovered |
| 27 | Mon 2024-04-15 | 15 | 21 | 71.77 | 72.65 | -1.21% | -9.23% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 28 | Tue 2024-07-23 | 41 | 58 | 80.86 | 81.29 | -0.53% | -17.43% (Wed 2024-08-07) | Thu 2024-09-19 | recovered |
| 29 | Thu 2024-10-31 | 4 | 6 | 72.75 | 75.29 | -3.38% | -3.38% (Thu 2024-10-31) | Wed 2024-11-06 | recovered |
| 30 | Tue 2024-11-12 | 23 | 34 | 74.37 | 75.22 | -1.13% | -6.54% (Fri 2024-11-15) | Mon 2024-12-16 | recovered |
| 31 | Wed 2024-12-18 | 4 | 6 | 71.86 | 74.36 | -3.36% | -4.78% (Thu 2024-12-19) | Tue 2024-12-24 | recovered |
| 32 | Mon 2025-01-27 | 7 | 9 | 70.85 | 73.41 | -3.49% | -3.49% (Mon 2025-01-27) | Wed 2025-02-05 | recovered |
| 33 | Thu 2025-02-06 | 5 | 7 | 73.43 | 73.47 | -0.04% | -1.61% (Fri 2025-02-07) | Thu 2025-02-13 | recovered |
| 34 | Mon 2025-02-24 | 48 | 67 | 72.91 | 73.83 | -1.25% | -24.37% (Tue 2025-04-08) | Fri 2025-05-02 | recovered |
| 35 | Tue 2025-11-18 | 6 | 8 | 92.33 | 94.48 | -2.28% | -5.68% (Thu 2025-11-20) | Wed 2025-11-26 | recovered |
| 36 | Thu 2026-03-05 | 4 | 6 | 112.59 | 113.00 | -0.36% | -4.68% (Fri 2026-03-06) | Wed 2026-03-11 | recovered |
| 37 | Thu 2026-03-12 | 16 | 25 | 110.06 | 113.96 | -3.42% | -10.09% (Mon 2026-03-30) | Mon 2026-04-06 | recovered |
| 38 | Wed 2026-07-15 | 46 | 65 | 185.09 | 188.07 | -1.59% | -18.04% (Wed 2026-07-29) | Fri 2026-09-18 | recovered |
| 39 | Wed 2026-10-14 | 33 | 47 | 173.14 | 179.48 | -3.53% | -26.60% (Fri 2026-11-20) | — | **ONGOING** |

## SOXX — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## QQQ — 20-month SMA ledger

Sealed month-end history: 1999-04-01 → 2026-11-30 (332 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-04-29 | 13 | 397 | 313.25 | 340.03 | -7.88% | -21.35% (Fri 2022-09-30) | Wed 2023-05-31 | recovered |

## QQQ — 50-month SMA ledger

Sealed month-end history: 1999-04-01 → 2026-11-30 (332 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## QQQ — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-07 | 5 | 7 | 160.21 | 160.48 | -0.17% | -4.35% (Thu 2018-02-08) | Wed 2018-02-14 | recovered |
| 2 | Thu 2018-03-22 | 17 | 26 | 162.80 | 166.25 | -2.07% | -6.11% (Mon 2018-04-02) | Tue 2018-04-17 | recovered |
| 3 | Fri 2018-04-20 | 10 | 14 | 162.30 | 164.16 | -1.13% | -3.60% (Tue 2018-04-24) | Fri 2018-05-04 | recovered |
| 4 | Fri 2018-10-05 | 68 | 102 | 180.15 | 182.30 | -1.18% | -13.59% (Mon 2018-12-24) | Tue 2019-01-15 | recovered |
| 5 | Fri 2019-05-17 | 20 | 31 | 183.04 | 183.49 | -0.25% | -7.29% (Mon 2019-06-03) | Mon 2019-06-17 | recovered |
| 6 | Wed 2019-08-14 | 15 | 22 | 182.76 | 188.11 | -2.85% | -3.57% (Fri 2019-08-23) | Thu 2019-09-05 | recovered |
| 7 | Fri 2019-09-27 | 5 | 7 | 187.03 | 189.02 | -1.06% | -2.45% (Wed 2019-10-02) | Fri 2019-10-04 | recovered |
| 8 | Tue 2020-02-25 | 34 | 49 | 215.37 | 220.77 | -2.45% | -22.38% (Mon 2020-03-16) | Tue 2020-04-14 | recovered |
| 9 | Thu 2020-09-17 | 7 | 11 | 270.32 | 272.82 | -0.92% | -3.36% (Wed 2020-09-23) | Mon 2020-09-28 | recovered |
| 10 | Wed 2020-10-28 | 5 | 7 | 271.64 | 281.10 | -3.36% | -4.10% (Fri 2020-10-30) | Wed 2020-11-04 | recovered |
| 11 | Tue 2021-03-02 | 11 | 15 | 318.40 | 320.52 | -0.66% | -6.32% (Mon 2021-03-08) | Wed 2021-03-17 | recovered |
| 12 | Thu 2021-03-18 | 10 | 14 | 312.04 | 320.93 | -2.77% | -3.00% (Thu 2021-03-25) | Thu 2021-04-01 | recovered |
| 13 | Mon 2021-05-10 | 8 | 10 | 325.76 | 325.87 | -0.03% | -2.76% (Wed 2021-05-12) | Thu 2021-05-20 | recovered |
| 14 | Mon 2021-09-27 | 15 | 21 | 370.35 | 370.65 | -0.08% | -4.78% (Mon 2021-10-04) | Mon 2021-10-18 | recovered |
| 15 | Wed 2022-01-05 | 52 | 76 | 384.29 | 393.45 | -2.33% | -11.74% (Thu 2022-01-27) | Tue 2022-03-22 | recovered |
| 16 | Fri 2022-04-08 | 68 | 102 | 349.15 | 349.52 | -0.11% | -13.53% (Wed 2022-05-11) | Tue 2022-07-19 | recovered |
| 17 | Tue 2022-08-30 | 7 | 10 | 301.02 | 304.71 | -1.21% | -4.11% (Tue 2022-09-06) | Fri 2022-09-09 | recovered |
| 18 | Tue 2022-09-13 | 42 | 58 | 293.70 | 307.40 | -4.46% | -12.42% (Tue 2022-10-11) | Thu 2022-11-10 | recovered |
| 19 | Thu 2022-12-15 | 17 | 27 | 276.89 | 278.11 | -0.44% | -6.51% (Wed 2022-12-28) | Wed 2023-01-11 | recovered |
| 20 | Tue 2023-08-15 | 10 | 14 | 366.42 | 369.66 | -0.88% | -3.23% (Fri 2023-08-18) | Tue 2023-08-29 | recovered |
| 21 | Fri 2023-09-15 | 17 | 25 | 370.81 | 372.97 | -0.58% | -4.62% (Tue 2023-09-26) | Tue 2023-10-10 | recovered |
| 22 | Wed 2023-10-18 | 12 | 16 | 363.37 | 366.63 | -0.89% | -5.86% (Thu 2023-10-26) | Fri 2023-11-03 | recovered |
| 23 | Mon 2024-04-15 | 15 | 21 | 431.06 | 437.95 | -1.57% | -5.22% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 24 | Wed 2024-07-24 | 16 | 22 | 463.38 | 472.50 | -1.93% | -8.03% (Mon 2024-08-05) | Thu 2024-08-15 | recovered |
| 25 | Tue 2024-09-03 | 7 | 9 | 461.81 | 473.56 | -2.48% | -5.00% (Fri 2024-09-06) | Thu 2024-09-12 | recovered |
| 26 | Mon 2025-02-24 | 47 | 66 | 519.87 | 523.60 | -0.71% | -16.32% (Tue 2025-04-08) | Thu 2025-05-01 | recovered |
| 27 | Mon 2025-11-17 | 6 | 8 | 603.66 | 606.35 | -0.44% | -3.53% (Thu 2025-11-20) | Tue 2025-11-25 | recovered |
| 28 | Mon 2025-12-15 | 4 | 4 | 610.54 | 613.56 | -0.49% | -2.14% (Wed 2025-12-17) | Fri 2025-12-19 | recovered |
| 29 | Tue 2026-02-03 | 15 | 22 | 616.52 | 618.73 | -0.36% | -3.59% (Thu 2026-02-05) | Wed 2026-02-25 | recovered |
| 30 | Thu 2026-02-26 | 28 | 41 | 609.24 | 615.89 | -1.08% | -7.75% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 31 | Wed 2026-07-15 | 14 | 20 | 717.74 | 718.07 | -0.05% | -7.55% (Wed 2026-07-29) | Tue 2026-08-04 | recovered |
| 32 | Thu 2026-08-20 | 5 | 7 | 710.93 | 713.05 | -0.30% | -0.97% (Mon 2026-08-24) | Thu 2026-08-27 | recovered |
| 33 | Fri 2026-10-16 | 8 | 12 | 709.80 | 726.77 | -2.34% | -3.01% (Thu 2026-10-22) | Wed 2026-10-28 | recovered |
| 34 | Thu 2026-10-29 | 22 | 32 | 715.34 | 725.41 | -1.39% | -14.42% (Fri 2026-11-20) | — | **ONGOING** |

## QQQ — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## ACWI — 20-month SMA ledger

Sealed month-end history: 2008-04-01 → 2026-11-30 (224 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-10-31 | 4 | 120 | 68.74 | 70.14 | -1.99% | -8.94% (Mon 2018-12-31) | Thu 2019-02-28 | recovered |
| 2 | Fri 2020-02-28 | 3 | 91 | 72.26 | 72.88 | -0.85% | -13.51% (Tue 2020-03-31) | Fri 2020-05-29 | recovered |
| 3 | Fri 2022-04-29 | 14 | 427 | 91.73 | 96.30 | -4.74% | -19.30% (Fri 2022-09-30) | Fri 2023-06-30 | recovered |

## ACWI — 50-month SMA ledger

Sealed month-end history: 2008-04-01 → 2026-11-30 (224 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-09-30 | 2 | 61 | 77.83 | 83.54 | -6.84% | -6.84% (Fri 2022-09-30) | Wed 2022-11-30 | recovered |

## ACWI — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 8 | 10 | 71.53 | 73.35 | -2.49% | -4.84% (Thu 2018-02-08) | Thu 2018-02-15 | recovered |
| 2 | Tue 2018-02-27 | 8 | 10 | 73.64 | 73.74 | -0.14% | -2.55% (Thu 2018-03-01) | Fri 2018-03-09 | recovered |
| 3 | Tue 2018-03-13 | 23 | 34 | 73.86 | 73.98 | -0.17% | -5.08% (Fri 2018-03-23) | Mon 2018-04-16 | recovered |
| 4 | Fri 2018-04-20 | 12 | 18 | 72.46 | 72.49 | -0.04% | -1.23% (Tue 2018-04-24) | Tue 2018-05-08 | recovered |
| 5 | Tue 2018-06-19 | 14 | 21 | 72.01 | 72.91 | -1.23% | -3.26% (Wed 2018-06-27) | Tue 2018-07-10 | recovered |
| 6 | Wed 2018-07-11 | 4 | 6 | 71.87 | 72.64 | -1.06% | -1.06% (Wed 2018-07-11) | Tue 2018-07-17 | recovered |
| 7 | Fri 2018-08-10 | 6 | 10 | 72.65 | 72.76 | -0.15% | -1.37% (Wed 2018-08-15) | Mon 2018-08-20 | recovered |
| 8 | Thu 2018-09-06 | 5 | 7 | 72.74 | 72.80 | -0.08% | -0.55% (Fri 2018-09-07) | Thu 2018-09-13 | recovered |
| 9 | Thu 2018-10-04 | 41 | 60 | 73.38 | 73.46 | -0.11% | -7.48% (Mon 2018-10-29) | Mon 2018-12-03 | recovered |
| 10 | Tue 2018-12-04 | 29 | 44 | 68.75 | 70.30 | -2.21% | -10.45% (Mon 2018-12-24) | Thu 2019-01-17 | recovered |
| 11 | Mon 2019-05-13 | 19 | 28 | 71.05 | 72.82 | -2.43% | -3.78% (Fri 2019-05-31) | Mon 2019-06-10 | recovered |
| 12 | Thu 2019-08-01 | 24 | 35 | 73.16 | 73.31 | -0.20% | -4.44% (Wed 2019-08-14) | Thu 2019-09-05 | recovered |
| 13 | Mon 2020-02-24 | 44 | 63 | 77.60 | 79.87 | -2.85% | -27.45% (Mon 2020-03-23) | Mon 2020-04-27 | recovered |
| 14 | Mon 2020-09-21 | 8 | 10 | 78.80 | 79.73 | -1.16% | -2.65% (Wed 2020-09-23) | Thu 2020-10-01 | recovered |
| 15 | Mon 2020-10-26 | 7 | 9 | 81.05 | 81.09 | -0.04% | -3.50% (Wed 2020-10-28) | Wed 2020-11-04 | recovered |
| 16 | Wed 2021-03-03 | 4 | 6 | 93.00 | 93.03 | -0.03% | -1.50% (Thu 2021-03-04) | Tue 2021-03-09 | recovered |
| 17 | Fri 2021-09-17 | 4 | 6 | 102.76 | 102.94 | -0.18% | -1.91% (Mon 2021-09-20) | Thu 2021-09-23 | recovered |
| 18 | Mon 2021-09-27 | 13 | 17 | 102.84 | 102.98 | -0.14% | -3.28% (Mon 2021-10-04) | Thu 2021-10-14 | recovered |
| 19 | Tue 2021-11-30 | 5 | 7 | 102.88 | 104.10 | -1.17% | -2.28% (Wed 2021-12-01) | Tue 2021-12-07 | recovered |
| 20 | Mon 2021-12-13 | 8 | 10 | 103.57 | 104.54 | -0.93% | -2.85% (Mon 2021-12-20) | Thu 2021-12-23 | recovered |
| 21 | Wed 2022-01-05 | 4 | 6 | 104.52 | 105.24 | -0.68% | -1.14% (Mon 2022-01-10) | Tue 2022-01-11 | recovered |
| 22 | Thu 2022-01-13 | 46 | 68 | 104.44 | 105.15 | -0.68% | -8.85% (Mon 2022-03-07) | Tue 2022-03-22 | recovered |
| 23 | Mon 2022-04-11 | 69 | 101 | 97.51 | 98.53 | -1.03% | -10.57% (Thu 2022-06-16) | Thu 2022-07-21 | recovered |
| 24 | Tue 2022-08-30 | 7 | 10 | 86.46 | 87.41 | -1.09% | -3.44% (Tue 2022-09-06) | Fri 2022-09-09 | recovered |
| 25 | Tue 2022-09-13 | 33 | 45 | 85.30 | 87.69 | -2.72% | -10.40% (Fri 2022-09-30) | Fri 2022-10-28 | recovered |
| 26 | Fri 2023-02-24 | 4 | 6 | 88.16 | 88.68 | -0.58% | -0.58% (Fri 2023-02-24) | Thu 2023-03-02 | recovered |
| 27 | Tue 2023-03-07 | 16 | 22 | 88.75 | 89.11 | -0.41% | -3.65% (Wed 2023-03-15) | Wed 2023-03-29 | recovered |
| 28 | Tue 2023-08-15 | 10 | 14 | 95.12 | 96.19 | -1.11% | -2.57% (Fri 2023-08-18) | Tue 2023-08-29 | recovered |
| 29 | Tue 2023-09-05 | 7 | 9 | 96.21 | 96.34 | -0.14% | -1.14% (Thu 2023-09-07) | Thu 2023-09-14 | recovered |
| 30 | Fri 2023-09-15 | 35 | 49 | 95.82 | 96.46 | -0.66% | -5.34% (Fri 2023-10-27) | Fri 2023-11-03 | recovered |
| 31 | Mon 2024-04-15 | 10 | 14 | 106.29 | 107.35 | -0.99% | -2.72% (Fri 2024-04-19) | Mon 2024-04-29 | recovered |
| 32 | Wed 2024-07-24 | 5 | 7 | 112.02 | 112.77 | -0.67% | -1.19% (Thu 2024-07-25) | Wed 2024-07-31 | recovered |
| 33 | Thu 2024-08-01 | 10 | 14 | 112.10 | 112.89 | -0.70% | -4.89% (Mon 2024-08-05) | Thu 2024-08-15 | recovered |
| 34 | Wed 2024-12-18 | 20 | 34 | 117.19 | 120.36 | -2.63% | -3.00% (Fri 2025-01-10) | Tue 2025-01-21 | recovered |
| 35 | Thu 2025-03-06 | 37 | 54 | 118.70 | 120.38 | -1.39% | -12.89% (Tue 2025-04-08) | Tue 2025-04-29 | recovered |
| 36 | Mon 2025-11-17 | 6 | 8 | 138.58 | 139.03 | -0.32% | -2.59% (Thu 2025-11-20) | Tue 2025-11-25 | recovered |
| 37 | Tue 2026-03-03 | 25 | 36 | 143.68 | 144.95 | -0.88% | -6.65% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 38 | Wed 2026-07-22 | 7 | 9 | 156.19 | 156.23 | -0.03% | -2.33% (Wed 2026-07-29) | Fri 2026-07-31 | recovered |
| 39 | Wed 2026-10-14 | 33 | 47 | 158.75 | 160.46 | -1.07% | -9.53% (Fri 2026-11-20) | — | **ONGOING** |

## ACWI — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## VTI — 20-month SMA ledger

Sealed month-end history: 2001-07-01 → 2026-11-30 (305 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-04-29 | 14 | 427 | 206.88 | 212.68 | -2.73% | -16.92% (Fri 2022-09-30) | Fri 2023-06-30 | recovered |

## VTI — 50-month SMA ledger

Sealed month-end history: 2001-07-01 → 2026-11-30 (305 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## VTI — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 8 | 10 | 135.74 | 139.37 | -2.60% | -5.07% (Thu 2018-02-08) | Thu 2018-02-15 | recovered |
| 2 | Wed 2018-02-28 | 4 | 6 | 139.00 | 140.20 | -0.86% | -2.03% (Thu 2018-03-01) | Tue 2018-03-06 | recovered |
| 3 | Mon 2018-03-19 | 20 | 29 | 139.84 | 140.94 | -0.78% | -5.38% (Fri 2018-03-23) | Tue 2018-04-17 | recovered |
| 4 | Fri 2018-04-20 | 12 | 18 | 137.50 | 138.06 | -0.40% | -1.83% (Thu 2018-05-03) | Tue 2018-05-08 | recovered |
| 5 | Fri 2018-10-05 | 40 | 59 | 147.63 | 148.44 | -0.55% | -8.01% (Mon 2018-10-29) | Mon 2018-12-03 | recovered |
| 6 | Tue 2018-12-04 | 29 | 44 | 138.33 | 141.73 | -2.40% | -12.87% (Mon 2018-12-24) | Thu 2019-01-17 | recovered |
| 7 | Fri 2019-05-17 | 14 | 21 | 146.24 | 146.74 | -0.34% | -4.21% (Mon 2019-06-03) | Fri 2019-06-07 | recovered |
| 8 | Fri 2019-08-09 | 18 | 27 | 148.92 | 149.83 | -0.61% | -3.52% (Wed 2019-08-14) | Thu 2019-09-05 | recovered |
| 9 | Tue 2019-10-01 | 8 | 10 | 149.03 | 150.20 | -0.78% | -2.31% (Wed 2019-10-02) | Fri 2019-10-11 | recovered |
| 10 | Mon 2020-02-24 | 43 | 60 | 164.30 | 166.31 | -1.21% | -28.57% (Mon 2020-03-23) | Fri 2020-04-24 | recovered |
| 11 | Fri 2020-09-18 | 8 | 12 | 169.09 | 169.36 | -0.16% | -3.01% (Wed 2020-09-23) | Wed 2020-09-30 | recovered |
| 12 | Tue 2020-10-27 | 6 | 8 | 172.93 | 173.20 | -0.16% | -3.45% (Fri 2020-10-30) | Wed 2020-11-04 | recovered |
| 13 | Tue 2021-09-28 | 12 | 16 | 224.34 | 229.14 | -2.10% | -3.17% (Mon 2021-10-04) | Thu 2021-10-14 | recovered |
| 14 | Tue 2021-11-30 | 4 | 6 | 233.45 | 233.80 | -0.15% | -1.60% (Wed 2021-12-01) | Mon 2021-12-06 | recovered |
| 15 | Wed 2022-01-05 | 50 | 72 | 237.25 | 238.87 | -0.68% | -8.06% (Thu 2022-01-27) | Fri 2022-03-18 | recovered |
| 16 | Thu 2022-04-21 | 60 | 89 | 220.22 | 222.14 | -0.87% | -11.53% (Thu 2022-06-16) | Tue 2022-07-19 | recovered |
| 17 | Tue 2022-08-30 | 7 | 10 | 200.03 | 200.54 | -0.25% | -2.59% (Tue 2022-09-06) | Fri 2022-09-09 | recovered |
| 18 | Tue 2022-09-13 | 33 | 45 | 197.77 | 202.22 | -2.20% | -10.74% (Fri 2022-09-30) | Fri 2022-10-28 | recovered |
| 19 | Fri 2022-12-16 | 15 | 25 | 192.69 | 193.41 | -0.37% | -3.35% (Wed 2022-12-28) | Tue 2023-01-10 | recovered |
| 20 | Thu 2023-03-09 | 16 | 22 | 196.57 | 200.38 | -1.90% | -4.02% (Mon 2023-03-13) | Fri 2023-03-31 | recovered |
| 21 | Tue 2023-08-15 | 10 | 14 | 220.37 | 220.90 | -0.24% | -1.96% (Thu 2023-08-17) | Tue 2023-08-29 | recovered |
| 22 | Fri 2023-09-15 | 35 | 49 | 221.03 | 222.69 | -0.75% | -5.96% (Fri 2023-10-27) | Fri 2023-11-03 | recovered |
| 23 | Fri 2024-04-12 | 16 | 24 | 253.00 | 253.14 | -0.06% | -3.24% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 24 | Fri 2024-08-02 | 9 | 13 | 262.90 | 267.99 | -1.90% | -4.73% (Mon 2024-08-05) | Thu 2024-08-15 | recovered |
| 25 | Mon 2024-12-30 | 4 | 7 | 290.82 | 293.84 | -1.03% | -1.57% (Thu 2025-01-02) | Mon 2025-01-06 | recovered |
| 26 | Tue 2025-01-07 | 7 | 10 | 291.41 | 294.30 | -0.98% | -2.42% (Fri 2025-01-10) | Fri 2025-01-17 | recovered |
| 27 | Fri 2025-02-21 | 48 | 69 | 295.92 | 296.85 | -0.31% | -14.66% (Tue 2025-04-08) | Thu 2025-05-01 | recovered |
| 28 | Mon 2025-11-17 | 6 | 8 | 326.43 | 329.54 | -0.94% | -2.88% (Thu 2025-11-20) | Tue 2025-11-25 | recovered |
| 29 | Thu 2026-02-12 | 5 | 8 | 336.01 | 338.89 | -0.85% | -0.85% (Thu 2026-02-12) | Fri 2026-02-20 | recovered |
| 30 | Fri 2026-02-27 | 27 | 40 | 338.77 | 339.26 | -0.15% | -6.89% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 31 | Thu 2026-07-23 | 6 | 8 | 364.69 | 367.64 | -0.80% | -1.96% (Wed 2026-07-29) | Fri 2026-07-31 | recovered |
| 32 | Mon 2026-09-28 | 4 | 4 | 375.84 | 375.89 | -0.01% | -0.51% (Wed 2026-09-30) | Fri 2026-10-02 | recovered |
| 33 | Wed 2026-10-14 | 5 | 7 | 376.88 | 378.55 | -0.44% | -1.15% (Fri 2026-10-16) | Wed 2026-10-21 | recovered |
| 34 | Fri 2026-10-30 | 21 | 31 | 371.57 | 377.44 | -1.55% | -9.00% (Fri 2026-11-20) | — | **ONGOING** |

## VTI — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## XLK — 20-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-04-29 | 11 | 336 | 70.71 | 72.03 | -1.84% | -19.12% (Fri 2022-09-30) | Fri 2023-03-31 | recovered |

## XLK — 50-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## XLK — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-07 | 5 | 7 | 32.34 | 32.76 | -1.28% | -5.30% (Thu 2018-02-08) | Wed 2018-02-14 | recovered |
| 2 | Thu 2018-03-22 | 16 | 25 | 33.02 | 33.77 | -2.22% | -5.11% (Mon 2018-04-02) | Mon 2018-04-16 | recovered |
| 3 | Fri 2018-04-20 | 10 | 14 | 33.10 | 33.45 | -1.05% | -3.27% (Tue 2018-04-24) | Fri 2018-05-04 | recovered |
| 4 | Fri 2018-10-05 | 71 | 105 | 36.81 | 36.99 | -0.48% | -14.16% (Mon 2018-12-24) | Fri 2019-01-18 | recovered |
| 5 | Fri 2019-05-17 | 14 | 21 | 37.69 | 37.78 | -0.23% | -6.67% (Mon 2019-06-03) | Fri 2019-06-07 | recovered |
| 6 | Fri 2019-08-23 | 4 | 6 | 38.59 | 39.67 | -2.74% | -2.74% (Fri 2019-08-23) | Thu 2019-08-29 | recovered |
| 7 | Mon 2020-02-24 | 35 | 50 | 47.66 | 47.76 | -0.21% | -23.84% (Mon 2020-03-23) | Tue 2020-04-14 | recovered |
| 8 | Mon 2020-10-26 | 7 | 9 | 57.94 | 58.82 | -1.50% | -5.61% (Fri 2020-10-30) | Wed 2020-11-04 | recovered |
| 9 | Wed 2021-03-03 | 6 | 8 | 64.71 | 66.01 | -1.97% | -4.63% (Mon 2021-03-08) | Thu 2021-03-11 | recovered |
| 10 | Thu 2021-03-18 | 6 | 8 | 65.00 | 66.17 | -1.77% | -2.31% (Thu 2021-03-25) | Fri 2021-03-26 | recovered |
| 11 | Mon 2021-05-10 | 8 | 10 | 67.76 | 67.98 | -0.32% | -3.40% (Wed 2021-05-12) | Thu 2021-05-20 | recovered |
| 12 | Mon 2021-09-27 | 14 | 18 | 77.59 | 77.66 | -0.08% | -4.57% (Mon 2021-10-04) | Fri 2021-10-15 | recovered |
| 13 | Wed 2022-01-05 | 52 | 76 | 84.16 | 84.39 | -0.27% | -10.27% (Tue 2022-03-08) | Tue 2022-03-22 | recovered |
| 14 | Wed 2022-04-06 | 70 | 104 | 77.17 | 77.43 | -0.34% | -11.80% (Thu 2022-06-16) | Tue 2022-07-19 | recovered |
| 15 | Mon 2022-08-29 | 9 | 14 | 69.02 | 69.10 | -0.13% | -4.92% (Tue 2022-09-06) | Mon 2022-09-12 | recovered |
| 16 | Tue 2022-09-13 | 33 | 45 | 66.00 | 69.73 | -5.35% | -13.78% (Fri 2022-09-30) | Fri 2022-10-28 | recovered |
| 17 | Mon 2022-10-31 | 8 | 10 | 63.94 | 64.20 | -0.42% | -6.55% (Thu 2022-11-03) | Thu 2022-11-10 | recovered |
| 18 | Fri 2022-12-16 | 16 | 26 | 63.74 | 63.78 | -0.06% | -5.67% (Thu 2023-01-05) | Wed 2023-01-11 | recovered |
| 19 | Fri 2023-08-04 | 17 | 25 | 85.58 | 85.73 | -0.18% | -4.38% (Thu 2023-08-17) | Tue 2023-08-29 | recovered |
| 20 | Tue 2023-09-12 | 20 | 28 | 85.27 | 86.43 | -1.34% | -5.59% (Tue 2023-09-26) | Tue 2023-10-10 | recovered |
| 21 | Wed 2023-10-18 | 11 | 15 | 83.86 | 84.36 | -0.60% | -4.80% (Thu 2023-10-26) | Thu 2023-11-02 | recovered |
| 22 | Fri 2024-04-12 | 16 | 24 | 102.71 | 103.14 | -0.42% | -6.49% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 23 | Wed 2024-07-24 | 17 | 23 | 107.94 | 111.06 | -2.81% | -10.84% (Wed 2024-08-07) | Fri 2024-08-16 | recovered |
| 24 | Wed 2024-08-28 | 10 | 15 | 109.71 | 110.71 | -0.90% | -7.12% (Fri 2024-09-06) | Thu 2024-09-12 | recovered |
| 25 | Tue 2025-01-07 | 8 | 14 | 116.98 | 117.24 | -0.22% | -3.09% (Mon 2025-01-13) | Tue 2025-01-21 | recovered |
| 26 | Mon 2025-01-27 | 10 | 14 | 113.78 | 117.61 | -3.25% | -3.25% (Mon 2025-01-27) | Mon 2025-02-10 | recovered |
| 27 | Fri 2025-02-21 | 48 | 69 | 117.44 | 117.76 | -0.27% | -18.47% (Tue 2025-04-08) | Thu 2025-05-01 | recovered |
| 28 | Mon 2025-11-17 | 10 | 15 | 141.82 | 142.78 | -0.68% | -4.87% (Thu 2025-11-20) | Tue 2025-12-02 | recovered |
| 29 | Fri 2025-12-12 | 5 | 7 | 143.69 | 144.55 | -0.60% | -3.51% (Wed 2025-12-17) | Fri 2025-12-19 | recovered |
| 30 | Tue 2026-02-03 | 44 | 64 | 142.08 | 144.54 | -1.70% | -9.02% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 31 | Wed 2026-07-15 | 14 | 20 | 181.58 | 182.35 | -0.42% | -8.93% (Wed 2026-07-29) | Tue 2026-08-04 | recovered |
| 32 | Thu 2026-10-15 | 9 | 13 | 189.19 | 189.97 | -0.41% | -3.93% (Thu 2026-10-22) | Wed 2026-10-28 | recovered |
| 33 | Thu 2026-10-29 | 22 | 32 | 188.74 | 189.76 | -0.54% | -19.20% (Fri 2026-11-20) | — | **ONGOING** |

## XLK — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SPYM — 20-month SMA ledger

Sealed month-end history: 2005-12-01 → 2026-11-30 (252 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-04-29 | 13 | 397 | 48.45 | 48.61 | -0.33% | -15.54% (Fri 2022-09-30) | Wed 2023-05-31 | recovered |

## SPYM — 50-month SMA ledger

Sealed month-end history: 2005-12-01 → 2026-11-30 (252 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SPYM — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 8 | 10 | 31.07 | 31.80 | -2.29% | -5.08% (Thu 2018-02-08) | Thu 2018-02-15 | recovered |
| 2 | Wed 2018-02-28 | 6 | 8 | 31.78 | 31.99 | -0.67% | -1.90% (Thu 2018-03-01) | Thu 2018-03-08 | recovered |
| 3 | Fri 2018-03-16 | 21 | 32 | 32.15 | 32.16 | -0.03% | -5.50% (Fri 2018-03-23) | Tue 2018-04-17 | recovered |
| 4 | Fri 2018-04-20 | 12 | 18 | 31.30 | 31.47 | -0.53% | -1.86% (Tue 2018-04-24) | Tue 2018-05-08 | recovered |
| 5 | Fri 2018-10-05 | 40 | 59 | 33.70 | 33.75 | -0.13% | -7.71% (Mon 2018-10-29) | Mon 2018-12-03 | recovered |
| 6 | Tue 2018-12-04 | 29 | 44 | 31.62 | 32.34 | -2.24% | -12.95% (Mon 2018-12-24) | Thu 2019-01-17 | recovered |
| 7 | Fri 2019-05-17 | 14 | 21 | 33.66 | 33.68 | -0.05% | -4.12% (Mon 2019-06-03) | Fri 2019-06-07 | recovered |
| 8 | Fri 2019-08-09 | 18 | 27 | 34.36 | 34.55 | -0.54% | -3.49% (Wed 2019-08-14) | Thu 2019-09-05 | recovered |
| 9 | Tue 2019-10-01 | 8 | 10 | 34.40 | 34.65 | -0.71% | -2.33% (Wed 2019-10-02) | Fri 2019-10-11 | recovered |
| 10 | Mon 2020-02-24 | 38 | 53 | 37.91 | 38.44 | -1.37% | -28.06% (Mon 2020-03-23) | Fri 2020-04-17 | recovered |
| 11 | Mon 2020-04-20 | 4 | 4 | 33.08 | 33.49 | -1.23% | -3.84% (Tue 2020-04-21) | Fri 2020-04-24 | recovered |
| 12 | Fri 2020-09-18 | 9 | 13 | 39.01 | 39.22 | -0.55% | -3.49% (Wed 2020-09-23) | Thu 2020-10-01 | recovered |
| 13 | Mon 2020-10-26 | 7 | 9 | 39.89 | 39.98 | -0.22% | -3.96% (Wed 2020-10-28) | Wed 2020-11-04 | recovered |
| 14 | Mon 2021-09-27 | 14 | 18 | 52.07 | 52.12 | -0.09% | -3.21% (Mon 2021-10-04) | Fri 2021-10-15 | recovered |
| 15 | Thu 2022-01-13 | 44 | 64 | 54.64 | 54.93 | -0.52% | -7.44% (Wed 2022-02-23) | Fri 2022-03-18 | recovered |
| 16 | Thu 2022-04-21 | 60 | 89 | 51.53 | 51.78 | -0.48% | -11.06% (Thu 2022-06-16) | Tue 2022-07-19 | recovered |
| 17 | Tue 2022-08-30 | 7 | 10 | 46.82 | 47.02 | -0.44% | -2.59% (Tue 2022-09-06) | Fri 2022-09-09 | recovered |
| 18 | Tue 2022-09-13 | 33 | 45 | 46.24 | 47.40 | -2.44% | -10.81% (Fri 2022-09-30) | Fri 2022-10-28 | recovered |
| 19 | Fri 2022-12-16 | 15 | 25 | 45.29 | 45.36 | -0.15% | -3.04% (Wed 2022-12-28) | Tue 2023-01-10 | recovered |
| 20 | Thu 2023-03-09 | 14 | 20 | 46.03 | 46.90 | -1.86% | -3.48% (Mon 2023-03-13) | Wed 2023-03-29 | recovered |
| 21 | Tue 2023-08-15 | 10 | 14 | 52.10 | 52.16 | -0.11% | -1.74% (Thu 2023-08-24) | Tue 2023-08-29 | recovered |
| 22 | Fri 2023-09-15 | 35 | 49 | 52.30 | 52.61 | -0.59% | -5.64% (Fri 2023-10-27) | Fri 2023-11-03 | recovered |
| 23 | Mon 2024-04-15 | 15 | 21 | 59.32 | 60.00 | -1.13% | -3.00% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 24 | Thu 2024-08-01 | 10 | 14 | 63.86 | 63.93 | -0.12% | -4.80% (Mon 2024-08-05) | Thu 2024-08-15 | recovered |
| 25 | Mon 2024-12-30 | 4 | 7 | 69.20 | 69.75 | -0.79% | -1.41% (Thu 2025-01-02) | Mon 2025-01-06 | recovered |
| 26 | Tue 2025-01-07 | 7 | 10 | 69.27 | 69.84 | -0.81% | -2.24% (Fri 2025-01-10) | Fri 2025-01-17 | recovered |
| 27 | Mon 2025-02-24 | 47 | 66 | 70.26 | 70.49 | -0.32% | -14.22% (Tue 2025-04-08) | Thu 2025-05-01 | recovered |
| 28 | Mon 2025-11-17 | 6 | 8 | 78.32 | 78.70 | -0.49% | -2.50% (Thu 2025-11-20) | Tue 2025-11-25 | recovered |
| 29 | Thu 2026-02-12 | 5 | 8 | 80.16 | 80.89 | -0.90% | -0.90% (Thu 2026-02-12) | Fri 2026-02-20 | recovered |
| 30 | Fri 2026-02-27 | 27 | 40 | 80.76 | 80.94 | -0.23% | -6.79% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 31 | Thu 2026-07-23 | 6 | 8 | 86.91 | 87.67 | -0.87% | -1.94% (Wed 2026-07-29) | Fri 2026-07-31 | recovered |
| 32 | Fri 2026-10-30 | 21 | 31 | 88.95 | 90.31 | -1.51% | -9.15% (Fri 2026-11-20) | — | **ONGOING** |

## SPYM — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## XLV — 20-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2022-08-31 | 2 | 61 | 124.76 | 128.02 | -2.55% | -5.62% (Fri 2022-09-30) | Mon 2022-10-31 | recovered |
| 2 | Fri 2023-09-29 | 2 | 62 | 128.74 | 131.19 | -1.87% | -4.87% (Tue 2023-10-31) | Thu 2023-11-30 | recovered |
| 3 | Wed 2025-04-30 | 6 | 184 | 140.47 | 142.93 | -1.72% | -9.17% (Thu 2025-07-31) | Fri 2025-10-31 | recovered |

## XLV — 50-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2025-05-30 | 3 | 91 | 132.64 | 135.75 | -2.29% | -4.21% (Thu 2025-07-31) | Fri 2025-08-29 | recovered |

## XLV — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 9 | 11 | 83.04 | 84.98 | -2.29% | -4.83% (Thu 2018-02-08) | Fri 2018-02-16 | recovered |
| 2 | Wed 2018-02-28 | 7 | 9 | 84.14 | 85.42 | -1.50% | -3.04% (Thu 2018-03-01) | Fri 2018-03-09 | recovered |
| 3 | Thu 2018-03-15 | 30 | 43 | 85.69 | 85.81 | -0.14% | -6.88% (Fri 2018-03-23) | Fri 2018-04-27 | recovered |
| 4 | Mon 2018-04-30 | 9 | 11 | 82.26 | 83.16 | -1.08% | -3.12% (Thu 2018-05-03) | Fri 2018-05-11 | recovered |
| 5 | Wed 2018-10-10 | 4 | 6 | 92.18 | 92.44 | -0.29% | -2.99% (Thu 2018-10-11) | Tue 2018-10-16 | recovered |
| 6 | Thu 2018-10-18 | 14 | 20 | 92.35 | 92.68 | -0.36% | -5.82% (Wed 2018-10-24) | Wed 2018-11-07 | recovered |
| 7 | Mon 2018-11-12 | 11 | 16 | 91.69 | 92.27 | -0.63% | -2.74% (Wed 2018-11-21) | Wed 2018-11-28 | recovered |
| 8 | Fri 2018-12-14 | 23 | 35 | 88.96 | 91.36 | -2.63% | -10.63% (Mon 2018-12-24) | Fri 2019-01-18 | recovered |
| 9 | Thu 2019-01-24 | 4 | 6 | 88.81 | 89.01 | -0.22% | -1.06% (Mon 2019-01-28) | Wed 2019-01-30 | recovered |
| 10 | Thu 2019-04-11 | 16 | 25 | 90.64 | 91.38 | -0.81% | -5.96% (Wed 2019-04-17) | Mon 2019-05-06 | recovered |
| 11 | Tue 2019-05-07 | 20 | 29 | 88.88 | 90.43 | -1.71% | -3.21% (Mon 2019-05-13) | Wed 2019-06-05 | recovered |
| 12 | Wed 2019-07-31 | 29 | 42 | 91.14 | 91.55 | -0.45% | -3.41% (Fri 2019-08-23) | Wed 2019-09-11 | recovered |
| 13 | Tue 2019-09-24 | 15 | 21 | 90.67 | 91.02 | -0.38% | -3.03% (Wed 2019-10-02) | Tue 2019-10-15 | recovered |
| 14 | Mon 2020-02-24 | 32 | 44 | 100.17 | 102.61 | -2.38% | -23.86% (Mon 2020-03-23) | Wed 2020-04-08 | recovered |
| 15 | Wed 2020-06-24 | 4 | 6 | 97.75 | 100.03 | -2.28% | -2.53% (Fri 2020-06-26) | Tue 2020-06-30 | recovered |
| 16 | Thu 2020-09-17 | 12 | 18 | 105.70 | 105.93 | -0.22% | -4.36% (Thu 2020-09-24) | Mon 2020-10-05 | recovered |
| 17 | Tue 2020-10-27 | 6 | 8 | 105.89 | 106.08 | -0.18% | -3.95% (Thu 2020-10-29) | Wed 2020-11-04 | recovered |
| 18 | Fri 2021-02-19 | 16 | 24 | 114.41 | 114.82 | -0.36% | -3.68% (Thu 2021-03-04) | Mon 2021-03-15 | recovered |
| 19 | Tue 2021-03-16 | 4 | 6 | 115.32 | 115.39 | -0.06% | -0.68% (Thu 2021-03-18) | Mon 2021-03-22 | recovered |
| 20 | Mon 2021-09-20 | 25 | 35 | 131.15 | 132.95 | -1.35% | -5.75% (Mon 2021-10-04) | Mon 2021-10-25 | recovered |
| 21 | Tue 2021-11-30 | 4 | 6 | 129.73 | 130.81 | -0.83% | -0.98% (Wed 2021-12-01) | Mon 2021-12-06 | recovered |
| 22 | Thu 2022-01-13 | 41 | 61 | 134.30 | 135.07 | -0.57% | -5.46% (Wed 2022-02-23) | Tue 2022-03-15 | recovered |
| 23 | Tue 2022-04-26 | 46 | 66 | 132.20 | 134.12 | -1.43% | -8.83% (Tue 2022-06-14) | Fri 2022-07-01 | recovered |
| 24 | Fri 2022-08-26 | 9 | 14 | 127.29 | 129.78 | -1.92% | -4.08% (Wed 2022-08-31) | Fri 2022-09-09 | recovered |
| 25 | Tue 2022-09-13 | 29 | 41 | 127.03 | 130.03 | -2.31% | -6.13% (Tue 2022-09-27) | Mon 2022-10-24 | recovered |
| 26 | Mon 2023-01-09 | 58 | 84 | 133.40 | 135.31 | -1.41% | -5.97% (Fri 2023-03-10) | Mon 2023-04-03 | recovered |
| 27 | Tue 2023-05-23 | 16 | 23 | 130.00 | 131.26 | -0.96% | -3.52% (Tue 2023-05-30) | Thu 2023-06-15 | recovered |
| 28 | Mon 2023-06-26 | 4 | 4 | 131.25 | 131.64 | -0.30% | -0.73% (Wed 2023-06-28) | Fri 2023-06-30 | recovered |
| 29 | Thu 2023-07-06 | 6 | 8 | 130.52 | 131.24 | -0.55% | -1.64% (Fri 2023-07-07) | Fri 2023-07-14 | recovered |
| 30 | Tue 2023-09-05 | 54 | 76 | 132.19 | 133.16 | -0.73% | -5.83% (Fri 2023-10-27) | Mon 2023-11-20 | recovered |
| 31 | Tue 2024-04-02 | 27 | 37 | 144.19 | 144.50 | -0.21% | -4.30% (Wed 2024-04-17) | Thu 2024-05-09 | recovered |
| 32 | Wed 2024-10-02 | 7 | 9 | 152.90 | 153.17 | -0.17% | -1.50% (Mon 2024-10-07) | Fri 2024-10-11 | recovered |
| 33 | Tue 2024-10-15 | 65 | 98 | 152.85 | 153.68 | -0.54% | -7.05% (Thu 2024-12-19) | Tue 2025-01-21 | recovered |
| 34 | Tue 2025-03-25 | 53 | 77 | 145.27 | 146.02 | -0.51% | -8.80% (Tue 2025-04-08) | Tue 2025-06-10 | recovered |
| 35 | Tue 2025-06-17 | 8 | 13 | 133.47 | 134.75 | -0.95% | -1.80% (Mon 2025-06-23) | Mon 2025-06-30 | recovered |
| 36 | Thu 2025-07-17 | 4 | 6 | 132.72 | 133.76 | -0.78% | -1.90% (Mon 2025-07-21) | Wed 2025-07-23 | recovered |
| 37 | Thu 2025-07-31 | 10 | 14 | 130.43 | 133.93 | -2.61% | -3.63% (Thu 2025-08-07) | Thu 2025-08-14 | recovered |
| 38 | Thu 2026-03-05 | 52 | 75 | 153.91 | 156.60 | -1.72% | -7.01% (Fri 2026-03-27) | Tue 2026-05-19 | recovered |
| 39 | Thu 2026-10-01 | 4 | 6 | 166.20 | 168.44 | -1.33% | -1.40% (Fri 2026-10-02) | Wed 2026-10-07 | recovered |

## XLV — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2025-05-09 | 15 | 105 | 132.68 | 136.49 | -2.79% | -4.69% (Fri 2025-08-08) | Fri 2025-08-22 | recovered |

## XLI — 20-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-10-31 | 4 | 120 | 69.88 | 72.39 | -3.47% | -11.36% (Mon 2018-12-31) | Thu 2019-02-28 | recovered |
| 2 | Fri 2020-02-28 | 6 | 185 | 73.08 | 75.86 | -3.67% | -21.29% (Tue 2020-03-31) | Mon 2020-08-31 | recovered |
| 3 | Fri 2022-04-29 | 7 | 215 | 95.14 | 96.41 | -1.32% | -15.79% (Fri 2022-09-30) | Wed 2022-11-30 | recovered |

## XLI — 50-month SMA ledger

Sealed month-end history: 1999-01-01 → 2026-11-30 (335 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2020-03-31 | 4 | 122 | 59.01 | 69.67 | -15.30% | -15.30% (Tue 2020-03-31) | Fri 2020-07-31 | recovered |

## XLI — 50-day SMA (daily bars)

Sealed daily history: 2016-12-01 → 2026-11-30 (2512 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 8 | 10 | 74.45 | 76.44 | -2.60% | -4.73% (Thu 2018-02-08) | Thu 2018-02-15 | recovered |
| 2 | Wed 2018-02-28 | 7 | 9 | 76.65 | 77.30 | -0.84% | -2.82% (Fri 2018-03-02) | Fri 2018-03-09 | recovered |
| 3 | Mon 2018-03-12 | 26 | 37 | 77.48 | 77.49 | -0.02% | -5.84% (Fri 2018-03-23) | Wed 2018-04-18 | recovered |
| 4 | Tue 2018-04-24 | 12 | 16 | 73.40 | 75.46 | -2.73% | -5.01% (Wed 2018-05-02) | Thu 2018-05-10 | recovered |
| 5 | Tue 2018-06-19 | 20 | 29 | 73.23 | 74.58 | -1.82% | -3.99% (Wed 2018-06-27) | Wed 2018-07-18 | recovered |
| 6 | Wed 2018-10-10 | 67 | 99 | 75.40 | 77.52 | -2.74% | -13.98% (Mon 2018-12-24) | Thu 2019-01-17 | recovered |
| 7 | Mon 2019-05-13 | 25 | 36 | 74.10 | 75.96 | -2.45% | -4.97% (Fri 2019-05-31) | Tue 2019-06-18 | recovered |
| 8 | Thu 2019-08-01 | 24 | 35 | 76.31 | 76.35 | -0.05% | -4.80% (Thu 2019-08-15) | Thu 2019-09-05 | recovered |
| 9 | Tue 2019-10-01 | 8 | 10 | 75.77 | 76.48 | -0.93% | -2.70% (Wed 2019-10-02) | Fri 2019-10-11 | recovered |
| 10 | Mon 2020-02-24 | 46 | 65 | 81.21 | 82.88 | -2.02% | -36.20% (Mon 2020-03-23) | Wed 2020-04-29 | recovered |
| 11 | Fri 2020-05-01 | 5 | 7 | 62.27 | 63.66 | -2.18% | -2.75% (Mon 2020-05-04) | Fri 2020-05-08 | recovered |
| 12 | Tue 2020-05-12 | 4 | 6 | 60.57 | 61.43 | -1.40% | -3.41% (Wed 2020-05-13) | Mon 2020-05-18 | recovered |
| 13 | Tue 2020-10-27 | 5 | 7 | 77.41 | 78.40 | -1.26% | -4.46% (Wed 2020-10-28) | Tue 2020-11-03 | recovered |
| 14 | Mon 2021-01-25 | 8 | 10 | 87.91 | 88.28 | -0.42% | -4.01% (Fri 2021-01-29) | Thu 2021-02-04 | recovered |
| 15 | Wed 2021-06-16 | 11 | 15 | 102.50 | 102.82 | -0.31% | -3.15% (Fri 2021-06-18) | Thu 2021-07-01 | recovered |
| 16 | Tue 2021-07-13 | 6 | 8 | 102.63 | 103.27 | -0.62% | -3.25% (Mon 2021-07-19) | Wed 2021-07-21 | recovered |
| 17 | Tue 2021-09-07 | 28 | 38 | 102.78 | 103.39 | -0.59% | -4.78% (Thu 2021-09-30) | Fri 2021-10-15 | recovered |
| 18 | Tue 2021-11-30 | 4 | 6 | 100.77 | 103.23 | -2.39% | -3.76% (Wed 2021-12-01) | Mon 2021-12-06 | recovered |
| 19 | Fri 2021-12-17 | 5 | 10 | 102.44 | 104.24 | -1.73% | -3.66% (Mon 2021-12-20) | Mon 2021-12-27 | recovered |
| 20 | Tue 2022-01-18 | 40 | 57 | 104.63 | 104.94 | -0.30% | -6.84% (Wed 2022-02-23) | Wed 2022-03-16 | recovered |
| 21 | Wed 2022-04-06 | 8 | 13 | 99.82 | 100.54 | -0.72% | -1.39% (Tue 2022-04-12) | Tue 2022-04-19 | recovered |
| 22 | Fri 2022-04-22 | 31 | 46 | 98.43 | 100.36 | -1.92% | -8.94% (Fri 2022-05-20) | Tue 2022-06-07 | recovered |
| 23 | Wed 2022-06-08 | 29 | 43 | 95.48 | 96.76 | -1.32% | -9.82% (Thu 2022-06-16) | Thu 2022-07-21 | recovered |
| 24 | Tue 2022-09-13 | 30 | 42 | 92.25 | 93.49 | -1.32% | -11.20% (Fri 2022-09-30) | Tue 2022-10-25 | recovered |
| 25 | Thu 2023-03-09 | 16 | 22 | 100.88 | 101.14 | -0.25% | -4.38% (Fri 2023-03-17) | Fri 2023-03-31 | recovered |
| 26 | Tue 2023-04-04 | 8 | 13 | 99.09 | 100.66 | -1.56% | -2.79% (Wed 2023-04-05) | Mon 2023-04-17 | recovered |
| 27 | Tue 2023-05-02 | 11 | 15 | 99.49 | 99.73 | -0.24% | -1.63% (Thu 2023-05-04) | Wed 2023-05-17 | recovered |
| 28 | Tue 2023-05-23 | 7 | 10 | 98.56 | 99.06 | -0.51% | -2.22% (Wed 2023-05-31) | Fri 2023-06-02 | recovered |
| 29 | Wed 2023-08-16 | 9 | 13 | 106.94 | 107.19 | -0.23% | -1.82% (Thu 2023-08-24) | Tue 2023-08-29 | recovered |
| 30 | Tue 2023-09-05 | 48 | 66 | 106.97 | 108.07 | -1.02% | -6.59% (Fri 2023-10-27) | Fri 2023-11-10 | recovered |
| 31 | Wed 2024-04-17 | 4 | 6 | 121.11 | 121.68 | -0.47% | -1.13% (Fri 2024-04-19) | Tue 2024-04-23 | recovered |
| 32 | Tue 2024-05-28 | 16 | 23 | 122.94 | 123.86 | -0.74% | -2.13% (Wed 2024-05-29) | Thu 2024-06-20 | recovered |
| 33 | Fri 2024-06-21 | 13 | 20 | 122.97 | 123.10 | -0.10% | -2.03% (Mon 2024-07-01) | Thu 2024-07-11 | recovered |
| 34 | Fri 2024-08-02 | 4 | 6 | 122.73 | 123.38 | -0.53% | -2.18% (Mon 2024-08-05) | Thu 2024-08-08 | recovered |
| 35 | Wed 2024-12-11 | 24 | 37 | 138.68 | 138.83 | -0.10% | -4.83% (Thu 2025-01-02) | Fri 2025-01-17 | recovered |
| 36 | Fri 2025-02-21 | 5 | 7 | 134.84 | 136.33 | -1.09% | -1.47% (Mon 2025-02-24) | Fri 2025-02-28 | recovered |
| 37 | Mon 2025-03-03 | 41 | 58 | 134.39 | 135.92 | -1.13% | -12.82% (Tue 2025-04-08) | Wed 2025-04-30 | recovered |
| 38 | Thu 2025-11-13 | 10 | 15 | 152.00 | 153.14 | -0.75% | -3.39% (Thu 2025-11-20) | Fri 2025-11-28 | recovered |
| 39 | Thu 2026-03-12 | 18 | 27 | 165.24 | 168.62 | -2.00% | -7.42% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 40 | Thu 2026-08-20 | 52 | 75 | 179.77 | 181.59 | -1.00% | -6.04% (Tue 2026-09-15) | Tue 2026-11-03 | recovered |
| 41 | Wed 2026-11-04 | 5 | 7 | 169.46 | 170.15 | -0.40% | -4.31% (Thu 2026-11-05) | Wed 2026-11-11 | recovered |
| 42 | Fri 2026-11-13 | 11 | 17 | 168.78 | 168.96 | -0.11% | -6.88% (Fri 2026-11-20) | — | **ONGOING** |

## XLI — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AAPL — 20-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-12-31 | 3 | 88 | 39.44 | 44.04 | -10.46% | -10.46% (Mon 2018-12-31) | Fri 2019-03-29 | recovered |
| 2 | Wed 2022-11-30 | 4 | 121 | 148.03 | 152.10 | -2.67% | -14.53% (Fri 2022-12-30) | Fri 2023-03-31 | recovered |
| 3 | Fri 2025-05-30 | 3 | 91 | 200.85 | 208.71 | -3.76% | -3.76% (Fri 2025-05-30) | Fri 2025-08-29 | recovered |

## AAPL — 50-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AAPL — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Thu 2018-01-25 | 15 | 21 | 42.78 | 43.28 | -1.15% | -9.47% (Thu 2018-02-08) | Thu 2018-02-15 | recovered |
| 2 | Tue 2018-03-27 | 5 | 8 | 42.09 | 43.01 | -2.15% | -3.12% (Wed 2018-03-28) | Wed 2018-04-04 | recovered |
| 3 | Fri 2018-04-20 | 8 | 12 | 41.43 | 43.13 | -3.93% | -6.04% (Fri 2018-04-27) | Wed 2018-05-02 | recovered |
| 4 | Wed 2018-10-24 | 6 | 8 | 53.77 | 55.25 | -2.67% | -4.03% (Mon 2018-10-29) | Thu 2018-11-01 | recovered |
| 5 | Fri 2018-11-02 | 58 | 89 | 51.87 | 55.29 | -6.19% | -23.26% (Mon 2018-12-24) | Wed 2019-01-30 | recovered |
| 6 | Mon 2019-05-13 | 20 | 29 | 46.43 | 48.57 | -4.41% | -10.91% (Mon 2019-06-03) | Tue 2019-06-11 | recovered |
| 7 | Wed 2019-06-12 | 4 | 6 | 48.55 | 48.60 | -0.11% | -0.83% (Fri 2019-06-14) | Tue 2019-06-18 | recovered |
| 8 | Mon 2020-02-24 | 35 | 50 | 74.55 | 76.43 | -2.47% | -24.82% (Mon 2020-03-23) | Tue 2020-04-14 | recovered |
| 9 | Wed 2020-10-21 | 11 | 15 | 116.87 | 117.37 | -0.42% | -7.10% (Fri 2020-10-30) | Thu 2020-11-05 | recovered |
| 10 | Wed 2021-02-17 | 34 | 49 | 130.84 | 131.59 | -0.57% | -11.32% (Mon 2021-03-08) | Wed 2021-04-07 | recovered |
| 11 | Mon 2021-05-10 | 4 | 4 | 126.85 | 126.93 | -0.06% | -3.21% (Wed 2021-05-12) | Fri 2021-05-14 | recovered |
| 12 | Mon 2021-05-17 | 19 | 28 | 126.27 | 127.15 | -0.69% | -3.51% (Thu 2021-06-03) | Mon 2021-06-14 | recovered |
| 13 | Fri 2021-09-17 | 22 | 32 | 146.06 | 148.35 | -1.55% | -5.84% (Mon 2021-10-04) | Tue 2021-10-19 | recovered |
| 14 | Wed 2022-01-19 | 7 | 9 | 166.23 | 167.79 | -0.93% | -5.90% (Thu 2022-01-27) | Fri 2022-01-28 | recovered |
| 15 | Wed 2022-02-16 | 23 | 34 | 172.55 | 172.66 | -0.07% | -10.39% (Mon 2022-03-14) | Tue 2022-03-22 | recovered |
| 16 | Thu 2022-04-14 | 13 | 20 | 165.29 | 167.79 | -1.49% | -5.86% (Tue 2022-04-26) | Wed 2022-05-04 | recovered |
| 17 | Thu 2022-05-05 | 42 | 63 | 156.77 | 165.43 | -5.23% | -15.35% (Thu 2022-05-19) | Thu 2022-07-07 | recovered |
| 18 | Fri 2022-09-02 | 5 | 10 | 155.81 | 156.85 | -0.66% | -2.07% (Thu 2022-09-08) | Mon 2022-09-12 | recovered |
| 19 | Tue 2022-09-13 | 33 | 45 | 153.84 | 158.92 | -3.20% | -13.48% (Fri 2022-09-30) | Fri 2022-10-28 | recovered |
| 20 | Tue 2022-11-01 | 8 | 10 | 150.65 | 151.10 | -0.30% | -8.89% (Wed 2022-11-09) | Fri 2022-11-11 | recovered |
| 21 | Tue 2022-12-06 | 5 | 7 | 142.91 | 145.52 | -1.79% | -3.00% (Wed 2022-12-07) | Tue 2022-12-13 | recovered |
| 22 | Wed 2022-12-14 | 25 | 40 | 143.21 | 145.28 | -1.43% | -12.36% (Tue 2023-01-03) | Mon 2023-01-23 | recovered |
| 23 | Fri 2023-08-04 | 18 | 26 | 181.99 | 187.09 | -2.72% | -7.05% (Thu 2023-08-17) | Wed 2023-08-30 | recovered |
| 24 | Wed 2023-09-06 | 25 | 35 | 182.91 | 186.72 | -2.04% | -6.46% (Wed 2023-09-27) | Wed 2023-10-11 | recovered |
| 25 | Tue 2023-10-17 | 12 | 16 | 177.15 | 177.79 | -0.36% | -5.72% (Thu 2023-10-26) | Thu 2023-11-02 | recovered |
| 26 | Tue 2024-01-02 | 12 | 17 | 185.64 | 186.84 | -0.64% | -3.51% (Wed 2024-01-17) | Fri 2024-01-19 | recovered |
| 27 | Tue 2024-01-30 | 62 | 90 | 188.04 | 190.93 | -1.51% | -9.05% (Wed 2024-03-06) | Mon 2024-04-29 | recovered |
| 28 | Mon 2024-08-05 | 4 | 4 | 209.27 | 212.97 | -1.74% | -2.88% (Tue 2024-08-06) | Fri 2024-08-09 | recovered |
| 29 | Wed 2024-09-04 | 11 | 15 | 220.85 | 222.16 | -0.59% | -2.95% (Mon 2024-09-16) | Thu 2024-09-19 | recovered |
| 30 | Thu 2024-10-31 | 5 | 7 | 225.91 | 227.17 | -0.55% | -2.21% (Mon 2024-11-04) | Thu 2024-11-07 | recovered |
| 31 | Fri 2025-01-10 | 23 | 34 | 236.85 | 238.71 | -0.78% | -6.95% (Tue 2025-01-21) | Thu 2025-02-13 | recovered |
| 32 | Mon 2025-03-03 | 4 | 4 | 238.03 | 239.96 | -0.80% | -1.57% (Thu 2025-03-06) | Fri 2025-03-07 | recovered |
| 33 | Mon 2025-03-10 | 44 | 63 | 227.48 | 238.21 | -4.50% | -24.06% (Tue 2025-04-08) | Mon 2025-05-12 | recovered |
| 34 | Tue 2025-05-20 | 12 | 17 | 206.86 | 207.46 | -0.29% | -5.43% (Fri 2025-05-23) | Fri 2025-06-06 | recovered |
| 35 | Mon 2025-06-09 | 14 | 21 | 201.45 | 203.23 | -0.88% | -2.90% (Tue 2025-06-17) | Mon 2025-06-30 | recovered |
| 36 | Wed 2025-12-31 | 21 | 33 | 271.86 | 272.66 | -0.29% | -8.98% (Tue 2026-01-20) | Mon 2026-02-02 | recovered |
| 37 | Thu 2026-02-12 | 6 | 11 | 261.73 | 268.08 | -2.37% | -4.37% (Fri 2026-02-13) | Mon 2026-02-23 | recovered |
| 38 | Fri 2026-02-27 | 32 | 47 | 264.18 | 265.38 | -0.45% | -5.16% (Mon 2026-03-30) | Wed 2026-04-15 | recovered |
| 39 | Thu 2026-06-25 | 4 | 6 | 275.15 | 291.15 | -5.50% | -5.50% (Thu 2026-06-25) | Wed 2026-07-01 | recovered |
| 40 | Mon 2026-08-10 | 6 | 8 | 308.26 | 309.70 | -0.47% | -2.33% (Wed 2026-08-12) | Tue 2026-08-18 | recovered |

## AAPL — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AMAT — 20-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2018-08-31 | 10 | 301 | 43.02 | 47.21 | -8.87% | -30.43% (Wed 2018-10-31) | Fri 2019-06-28 | recovered |
| 2 | Fri 2022-04-29 | 11 | 336 | 110.35 | 120.43 | -8.37% | -34.84% (Fri 2022-09-30) | Fri 2023-03-31 | recovered |
| 3 | Fri 2025-02-28 | 4 | 122 | 158.07 | 178.89 | -11.64% | -18.73% (Mon 2025-03-31) | Mon 2025-06-30 | recovered |
| 4 | Thu 2025-07-31 | 2 | 61 | 180.06 | 183.43 | -1.83% | -12.33% (Fri 2025-08-29) | Tue 2025-09-30 | recovered |

## AMAT — 50-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AMAT — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2018-01-30 | 12 | 16 | 53.38 | 54.11 | -1.35% | -13.78% (Thu 2018-02-08) | Thu 2018-02-15 | recovered |
| 2 | Tue 2018-03-27 | 11 | 16 | 55.44 | 55.99 | -0.98% | -5.84% (Fri 2018-04-06) | Thu 2018-04-12 | recovered |
| 3 | Wed 2018-04-18 | 16 | 22 | 54.73 | 55.93 | -2.15% | -13.16% (Tue 2018-04-24) | Thu 2018-05-10 | recovered |
| 4 | Thu 2018-05-17 | 12 | 19 | 53.96 | 54.91 | -1.73% | -9.51% (Fri 2018-05-18) | Tue 2018-06-05 | recovered |
| 5 | Wed 2018-06-06 | 38 | 55 | 52.53 | 52.77 | -0.46% | -11.23% (Tue 2018-07-03) | Tue 2018-07-31 | recovered |
| 6 | Wed 2018-08-15 | 68 | 97 | 47.51 | 47.84 | -0.68% | -21.60% (Thu 2018-10-11) | Tue 2018-11-20 | recovered |
| 7 | Thu 2018-12-06 | 20 | 32 | 34.69 | 35.15 | -1.32% | -14.82% (Mon 2018-12-24) | Mon 2019-01-07 | recovered |
| 8 | Thu 2019-05-09 | 4 | 6 | 40.94 | 41.32 | -0.92% | -5.53% (Mon 2019-05-13) | Wed 2019-05-15 | recovered |
| 9 | Mon 2019-05-20 | 14 | 21 | 40.35 | 41.68 | -3.18% | -7.29% (Fri 2019-05-31) | Mon 2019-06-10 | recovered |
| 10 | Wed 2019-06-12 | 4 | 6 | 41.50 | 41.99 | -1.16% | -3.42% (Mon 2019-06-17) | Tue 2019-06-18 | recovered |
| 11 | Fri 2019-08-23 | 4 | 6 | 45.12 | 46.22 | -2.39% | -2.39% (Fri 2019-08-23) | Thu 2019-08-29 | recovered |
| 12 | Mon 2020-02-24 | 46 | 65 | 61.08 | 62.10 | -1.64% | -35.34% (Fri 2020-03-20) | Wed 2020-04-29 | recovered |
| 13 | Thu 2020-04-30 | 4 | 6 | 49.68 | 50.78 | -2.17% | -6.94% (Fri 2020-05-01) | Wed 2020-05-06 | recovered |
| 14 | Thu 2020-09-03 | 24 | 35 | 61.46 | 63.20 | -2.75% | -12.54% (Fri 2020-09-11) | Thu 2020-10-08 | recovered |
| 15 | Mon 2020-10-26 | 5 | 7 | 59.51 | 60.78 | -2.08% | -5.15% (Wed 2020-10-28) | Mon 2020-11-02 | recovered |
| 16 | Mon 2021-05-10 | 8 | 10 | 124.69 | 126.97 | -1.80% | -9.51% (Wed 2021-05-12) | Thu 2021-05-20 | recovered |
| 17 | Thu 2021-07-15 | 4 | 6 | 133.20 | 133.92 | -0.54% | -4.25% (Fri 2021-07-16) | Wed 2021-07-21 | recovered |
| 18 | Wed 2021-08-11 | 12 | 16 | 134.82 | 137.16 | -1.70% | -6.55% (Wed 2021-08-18) | Fri 2021-08-27 | recovered |
| 19 | Tue 2021-09-28 | 15 | 21 | 132.89 | 136.37 | -2.55% | -7.73% (Mon 2021-10-04) | Tue 2021-10-19 | recovered |
| 20 | Tue 2022-01-18 | 46 | 65 | 152.36 | 153.24 | -0.58% | -16.31% (Mon 2022-03-07) | Thu 2022-03-24 | recovered |
| 21 | Thu 2022-03-31 | 40 | 57 | 131.80 | 133.50 | -1.27% | -14.83% (Wed 2022-05-11) | Fri 2022-05-27 | recovered |
| 22 | Fri 2022-06-03 | 31 | 47 | 114.96 | 116.91 | -1.67% | -19.68% (Thu 2022-06-16) | Wed 2022-07-20 | recovered |
| 23 | Fri 2022-08-26 | 44 | 63 | 98.80 | 99.13 | -0.33% | -19.67% (Tue 2022-10-11) | Fri 2022-10-28 | recovered |
| 24 | Thu 2022-12-22 | 9 | 15 | 97.60 | 97.93 | -0.34% | -4.91% (Wed 2022-12-28) | Fri 2023-01-06 | recovered |
| 25 | Wed 2023-04-05 | 27 | 40 | 117.32 | 117.49 | -0.15% | -5.73% (Wed 2023-04-19) | Mon 2023-05-15 | recovered |
| 26 | Tue 2023-09-12 | 22 | 30 | 143.97 | 144.76 | -0.55% | -6.98% (Tue 2023-09-26) | Thu 2023-10-12 | recovered |
| 27 | Fri 2023-10-13 | 17 | 25 | 141.14 | 143.04 | -1.33% | -8.25% (Wed 2023-10-25) | Tue 2023-11-07 | recovered |
| 28 | Wed 2024-04-17 | 7 | 9 | 199.89 | 200.80 | -0.45% | -6.21% (Mon 2024-04-22) | Fri 2024-04-26 | recovered |
| 29 | Wed 2024-07-17 | 49 | 70 | 220.07 | 227.52 | -3.27% | -20.32% (Wed 2024-08-07) | Wed 2024-09-25 | recovered |
| 30 | Tue 2024-10-15 | 17 | 23 | 191.02 | 195.46 | -2.27% | -6.31% (Thu 2024-10-17) | Thu 2024-11-07 | recovered |
| 31 | Mon 2024-11-11 | 37 | 56 | 188.56 | 190.81 | -1.18% | -11.53% (Fri 2024-11-15) | Mon 2025-01-06 | recovered |
| 32 | Fri 2025-02-21 | 47 | 68 | 171.98 | 175.25 | -1.86% | -21.90% (Fri 2025-04-04) | Wed 2025-04-30 | recovered |
| 33 | Fri 2025-08-15 | 22 | 33 | 161.76 | 183.53 | -11.86% | -13.76% (Wed 2025-09-03) | Wed 2025-09-17 | recovered |
| 34 | Thu 2026-03-26 | 4 | 6 | 338.55 | 343.61 | -1.47% | -6.18% (Mon 2026-03-30) | Wed 2026-04-01 | recovered |
| 35 | Fri 2026-07-24 | 46 | 67 | 536.25 | 537.49 | -0.23% | -19.15% (Wed 2026-07-29) | Tue 2026-09-29 | recovered |
| 36 | Tue 2026-10-13 | 34 | 48 | 464.24 | 488.66 | -5.00% | -28.90% (Fri 2026-11-20) | — | **ONGOING** |

## AMAT — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AMD — 20-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Thu 2018-03-29 | 2 | 63 | 10.05 | 11.25 | -10.63% | -10.63% (Thu 2018-03-29) | Thu 2018-05-31 | recovered |
| 2 | Fri 2022-04-29 | 11 | 336 | 85.52 | 101.03 | -15.36% | -39.64% (Mon 2022-10-31) | Fri 2023-03-31 | recovered |
| 3 | Fri 2024-11-29 | 7 | 213 | 137.18 | 138.90 | -1.24% | -29.79% (Wed 2025-04-30) | Mon 2025-06-30 | recovered |

## AMD — 50-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-09-30 | 2 | 61 | 63.36 | 67.79 | -6.53% | -12.30% (Mon 2022-10-31) | Wed 2022-11-30 | recovered |
| 2 | Fri 2025-02-28 | 4 | 122 | 99.86 | 113.38 | -11.92% | -14.59% (Wed 2025-04-30) | Mon 2025-06-30 | recovered |

## AMD — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Thu 2018-03-08 | 34 | 49 | 11.97 | 12.01 | -0.30% | -19.17% (Mon 2018-04-02) | Thu 2018-04-26 | recovered |
| 2 | Thu 2018-10-18 | 31 | 46 | 26.62 | 26.77 | -0.55% | -37.68% (Mon 2018-10-29) | Mon 2018-12-03 | recovered |
| 3 | Tue 2018-12-04 | 21 | 34 | 21.12 | 23.40 | -9.73% | -20.15% (Mon 2018-12-24) | Mon 2019-01-07 | recovered |
| 4 | Wed 2019-07-31 | 6 | 8 | 30.45 | 31.05 | -1.94% | -10.22% (Mon 2019-08-05) | Thu 2019-08-08 | recovered |
| 5 | Wed 2019-08-14 | 5 | 7 | 30.24 | 31.67 | -4.52% | -6.33% (Thu 2019-08-15) | Wed 2019-08-21 | recovered |
| 6 | Fri 2019-08-23 | 35 | 52 | 29.54 | 31.54 | -6.33% | -8.09% (Wed 2019-10-02) | Mon 2019-10-14 | recovered |
| 7 | Tue 2020-02-25 | 6 | 8 | 47.57 | 48.93 | -2.79% | -10.35% (Thu 2020-02-27) | Wed 2020-03-04 | recovered |
| 8 | Thu 2020-03-05 | 22 | 32 | 48.11 | 49.56 | -2.92% | -21.23% (Mon 2020-03-16) | Mon 2020-04-06 | recovered |
| 9 | Tue 2020-06-23 | 11 | 16 | 53.99 | 54.18 | -0.35% | -7.10% (Fri 2020-06-26) | Thu 2020-07-09 | recovered |
| 10 | Mon 2020-10-19 | 5 | 7 | 82.00 | 82.06 | -0.08% | -3.53% (Wed 2020-10-21) | Mon 2020-10-26 | recovered |
| 11 | Tue 2020-10-27 | 6 | 8 | 78.88 | 81.98 | -3.79% | -8.33% (Mon 2020-11-02) | Wed 2020-11-04 | recovered |
| 12 | Wed 2021-01-27 | 10 | 14 | 88.84 | 91.14 | -2.53% | -6.20% (Fri 2021-01-29) | Wed 2021-02-10 | recovered |
| 13 | Tue 2021-02-16 | 41 | 58 | 91.46 | 91.97 | -0.56% | -17.05% (Mon 2021-03-08) | Thu 2021-04-15 | recovered |
| 14 | Fri 2021-04-16 | 5 | 7 | 82.15 | 82.81 | -0.80% | -3.92% (Tue 2021-04-20) | Fri 2021-04-23 | recovered |
| 15 | Mon 2021-05-03 | 19 | 25 | 78.55 | 80.93 | -2.95% | -8.29% (Thu 2021-05-13) | Fri 2021-05-28 | recovered |
| 16 | Tue 2021-09-28 | 11 | 15 | 101.52 | 105.11 | -3.42% | -5.37% (Mon 2021-10-04) | Wed 2021-10-13 | recovered |
| 17 | Wed 2022-01-05 | 54 | 78 | 136.15 | 143.21 | -4.93% | -26.96% (Thu 2022-01-27) | Thu 2022-03-24 | recovered |
| 18 | Thu 2022-03-31 | 32 | 47 | 109.34 | 115.32 | -5.18% | -21.35% (Tue 2022-04-26) | Tue 2022-05-17 | recovered |
| 19 | Wed 2022-05-18 | 7 | 9 | 96.28 | 101.09 | -4.76% | -8.96% (Tue 2022-05-24) | Fri 2022-05-27 | recovered |
| 20 | Fri 2022-06-10 | 26 | 40 | 94.82 | 96.55 | -1.79% | -19.49% (Fri 2022-07-01) | Wed 2022-07-20 | recovered |
| 21 | Mon 2022-08-29 | 52 | 73 | 88.49 | 88.86 | -0.41% | -30.81% (Mon 2022-10-10) | Thu 2022-11-10 | recovered |
| 22 | Thu 2022-12-22 | 12 | 20 | 63.86 | 66.74 | -4.31% | -7.92% (Thu 2023-01-05) | Wed 2023-01-11 | recovered |
| 23 | Mon 2023-04-24 | 4 | 4 | 87.57 | 88.45 | -1.00% | -5.31% (Tue 2023-04-25) | Fri 2023-04-28 | recovered |
| 24 | Thu 2023-07-20 | 8 | 12 | 110.25 | 113.61 | -2.96% | -4.11% (Wed 2023-07-26) | Tue 2023-08-01 | recovered |
| 25 | Tue 2023-08-08 | 42 | 59 | 113.23 | 116.08 | -2.45% | -11.82% (Thu 2023-09-21) | Fri 2023-10-06 | recovered |
| 26 | Tue 2023-10-17 | 11 | 15 | 105.14 | 105.19 | -0.05% | -9.68% (Thu 2023-10-26) | Wed 2023-11-01 | recovered |
| 27 | Mon 2024-03-25 | 4 | 7 | 178.63 | 179.70 | -0.60% | -1.36% (Tue 2024-03-26) | Mon 2024-04-01 | recovered |
| 28 | Tue 2024-04-02 | 38 | 52 | 178.70 | 181.65 | -1.63% | -18.26% (Fri 2024-04-19) | Fri 2024-05-24 | recovered |
| 29 | Mon 2024-06-10 | 7 | 10 | 160.34 | 161.21 | -0.54% | -2.91% (Tue 2024-06-18) | Thu 2024-06-20 | recovered |
| 30 | Wed 2024-07-17 | 23 | 33 | 159.43 | 163.79 | -2.66% | -18.86% (Wed 2024-08-07) | Mon 2024-08-19 | recovered |
| 31 | Mon 2024-08-26 | 12 | 17 | 149.99 | 154.12 | -2.68% | -11.32% (Fri 2024-09-06) | Thu 2024-09-12 | recovered |
| 32 | Wed 2024-10-30 | 97 | 145 | 148.60 | 155.35 | -4.35% | -17.18% (Thu 2024-12-19) | Mon 2025-03-24 | recovered |
| 33 | Thu 2025-03-27 | 25 | 36 | 106.65 | 109.83 | -2.89% | -25.91% (Tue 2025-04-08) | Fri 2025-05-02 | recovered |
| 34 | Fri 2025-09-05 | 19 | 27 | 151.14 | 161.10 | -6.18% | -6.18% (Fri 2025-09-05) | Thu 2025-10-02 | recovered |
| 35 | Thu 2025-11-20 | 36 | 55 | 206.02 | 213.61 | -3.55% | -14.17% (Wed 2025-12-17) | Wed 2026-01-14 | recovered |
| 36 | Wed 2026-02-04 | 34 | 49 | 200.19 | 221.83 | -9.75% | -13.13% (Thu 2026-02-05) | Wed 2026-03-25 | recovered |
| 37 | Thu 2026-03-26 | 5 | 7 | 203.77 | 214.35 | -4.94% | -8.09% (Mon 2026-03-30) | Thu 2026-04-02 | recovered |
| 38 | Mon 2026-07-27 | 6 | 8 | 494.95 | 509.47 | -2.85% | -15.72% (Wed 2026-07-29) | Tue 2026-08-04 | recovered |
| 39 | Wed 2026-08-05 | 7 | 9 | 482.05 | 514.62 | -6.33% | -8.49% (Mon 2026-08-10) | Fri 2026-08-14 | recovered |
| 40 | Mon 2026-08-17 | 15 | 22 | 506.00 | 510.06 | -0.80% | -10.37% (Mon 2026-08-24) | Tue 2026-09-08 | recovered |
| 41 | Fri 2026-10-30 | 8 | 12 | 504.80 | 548.29 | -7.93% | -26.12% (Thu 2026-11-05) | Wed 2026-11-11 | recovered |
| 42 | Fri 2026-11-13 | 11 | 17 | 534.06 | 554.55 | -3.70% | -25.95% (Wed 2026-11-25) | — | **ONGOING** |

## AMD — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2025-02-07 | 14 | 98 | 107.56 | 115.42 | -6.81% | -26.28% (Fri 2025-04-04) | Fri 2025-05-16 | recovered |

## ANET — 20-month SMA ledger

Sealed month-end history: 2014-07-01 → 2026-11-30 (149 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2019-08-30 | 11 | 336 | 14.16 | 16.27 | -12.93% | -23.23% (Fri 2019-11-29) | Fri 2020-07-31 | recovered |
| 2 | Mon 2020-08-31 | 3 | 91 | 13.97 | 14.93 | -6.47% | -13.24% (Wed 2020-09-30) | Mon 2020-11-30 | recovered |

## ANET — 50-month SMA ledger

Sealed month-end history: 2014-07-01 → 2026-11-30 (149 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2020-09-30 | 2 | 61 | 12.93 | 13.08 | -1.15% | -1.42% (Fri 2020-10-30) | Mon 2020-11-30 | recovered |

## ANET — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2018-02-16 | 5 | 10 | 15.59 | 15.90 | -1.96% | -6.86% (Wed 2018-02-21) | Mon 2018-02-26 | recovered |
| 2 | Thu 2018-03-22 | 29 | 42 | 17.11 | 17.16 | -0.27% | -11.56% (Mon 2018-04-16) | Thu 2018-05-03 | recovered |
| 3 | Fri 2018-05-04 | 19 | 28 | 15.32 | 16.70 | -8.29% | -8.29% (Fri 2018-05-04) | Fri 2018-06-01 | recovered |
| 4 | Mon 2018-06-25 | 9 | 14 | 16.24 | 16.37 | -0.80% | -3.09% (Wed 2018-06-27) | Mon 2018-07-09 | recovered |
| 5 | Wed 2018-09-05 | 13 | 19 | 17.02 | 17.03 | -0.04% | -3.22% (Mon 2018-09-17) | Mon 2018-09-24 | recovered |
| 6 | Wed 2018-09-26 | 27 | 37 | 16.49 | 17.11 | -3.63% | -20.07% (Thu 2018-10-11) | Fri 2018-11-02 | recovered |
| 7 | Mon 2018-11-05 | 19 | 28 | 15.56 | 15.99 | -2.68% | -10.62% (Tue 2018-11-20) | Mon 2018-12-03 | recovered |
| 8 | Fri 2018-12-07 | 28 | 42 | 14.07 | 14.80 | -4.97% | -17.48% (Mon 2018-12-24) | Fri 2019-01-18 | recovered |
| 9 | Mon 2019-01-28 | 4 | 4 | 13.46 | 13.76 | -2.22% | -6.01% (Tue 2019-01-29) | Fri 2019-02-01 | recovered |
| 10 | Fri 2019-05-03 | 41 | 60 | 17.40 | 19.02 | -8.53% | -19.29% (Mon 2019-05-13) | Tue 2019-07-02 | recovered |
| 11 | Fri 2019-08-02 | 28 | 41 | 15.26 | 16.26 | -6.18% | -15.38% (Thu 2019-08-15) | Thu 2019-09-12 | recovered |
| 12 | Thu 2019-09-19 | 5 | 7 | 15.26 | 15.36 | -0.65% | -2.29% (Tue 2019-09-24) | Thu 2019-09-26 | recovered |
| 13 | Mon 2019-09-30 | 9 | 11 | 14.93 | 15.05 | -0.76% | -5.56% (Thu 2019-10-03) | Fri 2019-10-11 | recovered |
| 14 | Fri 2019-11-01 | 41 | 62 | 11.58 | 14.74 | -21.43% | -21.43% (Fri 2019-11-01) | Thu 2020-01-02 | recovered |
| 15 | Mon 2020-02-24 | 30 | 42 | 13.36 | 13.53 | -1.26% | -26.25% (Mon 2020-03-16) | Mon 2020-04-06 | recovered |
| 16 | Fri 2020-06-19 | 20 | 31 | 13.63 | 13.68 | -0.39% | -5.74% (Mon 2020-06-29) | Mon 2020-07-20 | recovered |
| 17 | Mon 2020-08-10 | 17 | 23 | 13.90 | 14.16 | -1.78% | -5.61% (Fri 2020-08-14) | Wed 2020-09-02 | recovered |
| 18 | Thu 2020-09-03 | 24 | 35 | 13.55 | 14.04 | -3.45% | -12.52% (Mon 2020-09-21) | Thu 2020-10-08 | recovered |
| 19 | Mon 2020-10-26 | 5 | 7 | 13.05 | 13.36 | -2.28% | -4.62% (Thu 2020-10-29) | Mon 2020-11-02 | recovered |
| 20 | Mon 2021-02-22 | 24 | 32 | 18.26 | 18.87 | -3.25% | -11.16% (Mon 2021-03-08) | Fri 2021-03-26 | recovered |
| 21 | Thu 2021-08-12 | 6 | 8 | 22.94 | 23.03 | -0.39% | -2.01% (Wed 2021-08-18) | Fri 2021-08-20 | recovered |
| 22 | Tue 2021-08-31 | 26 | 37 | 23.10 | 23.16 | -0.27% | -6.12% (Thu 2021-09-30) | Thu 2021-10-07 | recovered |
| 23 | Thu 2022-01-13 | 22 | 33 | 32.80 | 33.07 | -0.81% | -10.82% (Tue 2022-01-25) | Tue 2022-02-15 | recovered |
| 24 | Thu 2022-02-17 | 18 | 27 | 32.31 | 32.54 | -0.72% | -10.19% (Mon 2022-03-07) | Wed 2022-03-16 | recovered |
| 25 | Wed 2022-04-20 | 54 | 79 | 31.79 | 31.93 | -0.45% | -18.81% (Mon 2022-06-13) | Fri 2022-07-08 | recovered |
| 26 | Mon 2022-07-11 | 4 | 4 | 25.43 | 25.48 | -0.22% | -3.16% (Tue 2022-07-12) | Fri 2022-07-15 | recovered |
| 27 | Thu 2022-09-15 | 13 | 19 | 29.23 | 29.24 | -0.03% | -8.09% (Mon 2022-09-26) | Tue 2022-10-04 | recovered |
| 28 | Fri 2022-10-07 | 14 | 20 | 29.10 | 30.18 | -3.58% | -15.87% (Fri 2022-10-14) | Thu 2022-10-27 | recovered |
| 29 | Fri 2022-12-16 | 27 | 42 | 30.91 | 30.94 | -0.07% | -13.61% (Thu 2023-01-05) | Fri 2023-01-27 | recovered |
| 30 | Tue 2023-05-02 | 17 | 23 | 33.74 | 38.74 | -12.88% | -14.32% (Wed 2023-05-03) | Thu 2023-05-25 | recovered |
| 31 | Wed 2023-06-21 | 4 | 6 | 37.88 | 38.41 | -1.37% | -2.89% (Fri 2023-06-23) | Tue 2023-06-27 | recovered |
| 32 | Wed 2023-10-25 | 4 | 6 | 46.52 | 46.99 | -1.00% | -9.54% (Thu 2023-10-26) | Tue 2023-10-31 | recovered |
| 33 | Fri 2024-04-12 | 18 | 26 | 67.81 | 70.36 | -3.63% | -12.26% (Mon 2024-04-22) | Wed 2024-05-08 | recovered |
| 34 | Wed 2024-07-24 | 5 | 7 | 81.47 | 82.39 | -1.12% | -5.48% (Tue 2024-07-30) | Wed 2024-07-31 | recovered |
| 35 | Fri 2024-08-02 | 4 | 6 | 79.83 | 82.61 | -3.35% | -4.68% (Mon 2024-08-05) | Thu 2024-08-08 | recovered |
| 36 | Tue 2024-09-03 | 6 | 8 | 81.68 | 85.82 | -4.83% | -8.28% (Fri 2024-09-06) | Wed 2024-09-11 | recovered |
| 37 | Thu 2024-11-14 | 5 | 7 | 96.49 | 96.85 | -0.37% | -4.89% (Mon 2024-11-18) | Thu 2024-11-21 | recovered |
| 38 | Wed 2025-02-12 | 53 | 77 | 109.64 | 112.97 | -2.94% | -31.88% (Fri 2025-04-04) | Wed 2025-04-30 | recovered |
| 39 | Wed 2025-11-05 | 40 | 61 | 140.42 | 146.66 | -4.26% | -18.39% (Fri 2025-11-21) | Mon 2026-01-05 | recovered |
| 40 | Tue 2026-01-06 | 7 | 9 | 132.58 | 133.99 | -1.05% | -7.02% (Fri 2026-01-09) | Thu 2026-01-15 | recovered |
| 41 | Fri 2026-02-20 | 8 | 12 | 132.79 | 133.64 | -0.63% | -6.91% (Tue 2026-03-03) | Wed 2026-03-04 | recovered |
| 42 | Tue 2026-03-24 | 10 | 15 | 130.80 | 135.26 | -3.30% | -13.96% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 43 | Thu 2026-05-07 | 5 | 7 | 141.75 | 144.99 | -2.24% | -6.09% (Mon 2026-05-11) | Thu 2026-05-14 | recovered |
| 44 | Fri 2026-05-15 | 4 | 6 | 141.97 | 146.18 | -2.88% | -4.08% (Wed 2026-05-20) | Thu 2026-05-21 | recovered |
| 45 | Wed 2026-10-14 | 20 | 28 | 195.42 | 198.97 | -1.78% | -17.64% (Thu 2026-11-05) | Wed 2026-11-11 | recovered |
| 46 | Thu 2026-11-19 | 7 | 11 | 189.59 | 192.65 | -1.59% | -13.99% (Wed 2026-11-25) | — | **ONGOING** |

## ANET — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AVGO — 20-month SMA ledger

Sealed month-end history: 2009-09-01 → 2026-11-30 (207 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-10-31 | 2 | 61 | 22.35 | 24.09 | -7.22% | -7.22% (Wed 2018-10-31) | Mon 2018-12-31 | recovered |
| 2 | Fri 2020-02-28 | 3 | 91 | 27.26 | 27.28 | -0.07% | -13.34% (Tue 2020-03-31) | Fri 2020-05-29 | recovered |
| 3 | Wed 2022-08-31 | 3 | 91 | 49.91 | 52.33 | -4.62% | -15.10% (Fri 2022-09-30) | Wed 2022-11-30 | recovered |

## AVGO — 50-month SMA ledger

Sealed month-end history: 2009-09-01 → 2026-11-30 (207 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## AVGO — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-01-10 | 5 | 8 | 26.28 | 26.71 | -1.58% | -1.58% (Wed 2018-01-10) | Thu 2018-01-18 | recovered |
| 2 | Fri 2018-01-19 | 34 | 49 | 26.64 | 26.70 | -0.23% | -12.96% (Mon 2018-02-05) | Fri 2018-03-09 | recovered |
| 3 | Mon 2018-03-19 | 18 | 25 | 24.50 | 25.22 | -2.88% | -8.01% (Mon 2018-04-02) | Fri 2018-04-13 | recovered |
| 4 | Thu 2018-04-19 | 15 | 21 | 24.29 | 24.57 | -1.16% | -7.32% (Thu 2018-05-03) | Thu 2018-05-10 | recovered |
| 5 | Wed 2018-05-16 | 5 | 7 | 24.05 | 24.12 | -0.31% | -2.03% (Fri 2018-05-18) | Wed 2018-05-23 | recovered |
| 6 | Thu 2018-06-28 | 5 | 8 | 24.49 | 24.66 | -0.69% | -3.05% (Tue 2018-07-03) | Fri 2018-07-06 | recovered |
| 7 | Wed 2018-07-11 | 39 | 56 | 24.34 | 24.85 | -2.04% | -18.22% (Fri 2018-07-13) | Wed 2018-09-05 | recovered |
| 8 | Thu 2018-10-18 | 14 | 20 | 22.80 | 22.91 | -0.46% | -8.31% (Mon 2018-10-29) | Wed 2018-11-07 | recovered |
| 9 | Mon 2018-11-19 | 4 | 7 | 22.91 | 23.44 | -2.26% | -2.82% (Tue 2018-11-20) | Mon 2018-11-26 | recovered |
| 10 | Thu 2019-05-16 | 30 | 43 | 29.73 | 30.14 | -1.35% | -15.70% (Fri 2019-05-31) | Fri 2019-06-28 | recovered |
| 11 | Wed 2019-07-03 | 6 | 9 | 28.49 | 28.55 | -0.21% | -3.22% (Mon 2019-07-08) | Fri 2019-07-12 | recovered |
| 12 | Fri 2019-08-02 | 7 | 11 | 27.85 | 27.97 | -0.42% | -4.87% (Tue 2019-08-06) | Tue 2019-08-13 | recovered |
| 13 | Wed 2019-08-14 | 5 | 7 | 27.16 | 28.23 | -3.81% | -4.86% (Thu 2019-08-15) | Wed 2019-08-21 | recovered |
| 14 | Fri 2019-08-23 | 4 | 6 | 27.21 | 28.25 | -3.68% | -3.68% (Fri 2019-08-23) | Thu 2019-08-29 | recovered |
| 15 | Tue 2019-09-24 | 13 | 17 | 28.23 | 28.51 | -0.98% | -4.62% (Wed 2019-10-02) | Fri 2019-10-11 | recovered |
| 16 | Tue 2020-01-07 | 11 | 16 | 31.26 | 31.29 | -0.07% | -4.63% (Fri 2020-01-10) | Thu 2020-01-23 | recovered |
| 17 | Thu 2020-02-20 | 37 | 54 | 30.92 | 31.51 | -1.86% | -42.33% (Wed 2020-03-18) | Tue 2020-04-14 | recovered |
| 18 | Tue 2020-10-27 | 6 | 8 | 35.96 | 35.99 | -0.08% | -3.63% (Wed 2020-10-28) | Wed 2020-11-04 | recovered |
| 19 | Thu 2021-03-04 | 7 | 11 | 44.36 | 45.80 | -3.14% | -8.06% (Mon 2021-03-08) | Mon 2021-03-15 | recovered |
| 20 | Mon 2021-04-19 | 5 | 7 | 46.20 | 47.11 | -1.93% | -3.23% (Thu 2021-04-22) | Mon 2021-04-26 | recovered |
| 21 | Tue 2021-04-27 | 22 | 30 | 46.63 | 46.97 | -0.71% | -8.70% (Wed 2021-05-12) | Thu 2021-05-27 | recovered |
| 22 | Wed 2021-09-29 | 6 | 8 | 48.95 | 48.95 | -0.01% | -2.81% (Mon 2021-10-04) | Thu 2021-10-07 | recovered |
| 23 | Thu 2022-01-13 | 13 | 20 | 59.72 | 60.05 | -0.55% | -11.35% (Fri 2022-01-21) | Wed 2022-02-02 | recovered |
| 24 | Thu 2022-02-03 | 4 | 6 | 58.09 | 60.21 | -3.53% | -3.53% (Thu 2022-02-03) | Wed 2022-02-09 | recovered |
| 25 | Thu 2022-02-10 | 18 | 27 | 59.14 | 60.62 | -2.44% | -6.85% (Wed 2022-02-23) | Wed 2022-03-09 | recovered |
| 26 | Fri 2022-04-08 | 6 | 11 | 58.70 | 59.61 | -1.52% | -3.70% (Thu 2022-04-14) | Tue 2022-04-19 | recovered |
| 27 | Thu 2022-04-21 | 9 | 13 | 59.27 | 59.62 | -0.58% | -6.61% (Fri 2022-04-29) | Wed 2022-05-04 | recovered |
| 28 | Thu 2022-05-05 | 8 | 12 | 58.00 | 59.44 | -2.43% | -5.22% (Mon 2022-05-09) | Tue 2022-05-17 | recovered |
| 29 | Wed 2022-05-18 | 47 | 70 | 57.06 | 59.40 | -3.95% | -13.10% (Fri 2022-07-01) | Wed 2022-07-27 | recovered |
| 30 | Mon 2022-08-29 | 8 | 11 | 51.42 | 51.78 | -0.69% | -4.97% (Thu 2022-09-01) | Fri 2022-09-09 | recovered |
| 31 | Tue 2022-09-13 | 39 | 55 | 50.37 | 51.99 | -3.12% | -15.09% (Tue 2022-10-11) | Mon 2022-11-07 | recovered |
| 32 | Wed 2023-08-09 | 10 | 14 | 85.07 | 86.31 | -1.44% | -4.89% (Fri 2023-08-18) | Wed 2023-08-23 | recovered |
| 33 | Fri 2023-09-01 | 25 | 38 | 87.25 | 87.29 | -0.04% | -7.23% (Thu 2023-09-21) | Mon 2023-10-09 | recovered |
| 34 | Wed 2023-10-25 | 6 | 8 | 84.96 | 85.55 | -0.68% | -3.34% (Thu 2023-10-26) | Thu 2023-11-02 | recovered |
| 35 | Wed 2024-04-17 | 7 | 9 | 128.26 | 130.52 | -1.73% | -7.68% (Fri 2024-04-19) | Fri 2024-04-26 | recovered |
| 36 | Tue 2024-04-30 | 4 | 6 | 130.03 | 130.81 | -0.60% | -5.35% (Thu 2024-05-02) | Mon 2024-05-06 | recovered |
| 37 | Wed 2024-07-24 | 5 | 7 | 151.34 | 154.80 | -2.23% | -7.74% (Tue 2024-07-30) | Wed 2024-07-31 | recovered |
| 38 | Thu 2024-08-01 | 10 | 14 | 147.02 | 156.10 | -5.81% | -12.78% (Wed 2024-08-07) | Thu 2024-08-15 | recovered |
| 39 | Tue 2024-09-03 | 6 | 8 | 152.79 | 159.19 | -4.02% | -13.58% (Fri 2024-09-06) | Wed 2024-09-11 | recovered |
| 40 | Thu 2024-11-14 | 15 | 22 | 170.38 | 172.29 | -1.11% | -8.09% (Wed 2024-11-27) | Fri 2024-12-06 | recovered |
| 41 | Fri 2025-02-21 | 44 | 63 | 218.66 | 225.45 | -3.01% | -27.51% (Fri 2025-04-04) | Fri 2025-04-25 | recovered |
| 42 | Thu 2025-11-13 | 4 | 6 | 339.98 | 348.93 | -2.57% | -2.57% (Thu 2025-11-13) | Wed 2025-11-19 | recovered |
| 43 | Fri 2025-12-12 | 57 | 87 | 359.93 | 361.99 | -0.57% | -12.70% (Wed 2026-02-04) | Mon 2026-03-09 | recovered |
| 44 | Fri 2026-03-13 | 16 | 25 | 322.16 | 333.06 | -3.27% | -10.09% (Mon 2026-03-30) | Tue 2026-04-07 | recovered |
| 45 | Fri 2026-06-05 | 40 | 60 | 385.73 | 398.41 | -3.18% | -11.96% (Thu 2026-07-02) | Tue 2026-08-04 | recovered |
| 46 | Tue 2026-08-18 | 34 | 49 | 380.00 | 389.82 | -2.52% | -11.20% (Tue 2026-09-15) | Tue 2026-10-06 | recovered |
| 47 | Thu 2026-10-08 | 25 | 35 | 360.14 | 372.39 | -3.29% | -16.57% (Thu 2026-11-05) | Thu 2026-11-12 | recovered |
| 48 | Fri 2026-11-20 | 6 | 10 | 304.41 | 342.71 | -11.18% | -11.79% (Tue 2026-11-24) | — | **ONGOING** |

## AVGO — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## CRWD — 20-month SMA ledger

Sealed month-end history: 2019-06-28 → 2026-11-30 (90 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-04-29 | 15 | 458 | 49.69 | 52.60 | -5.54% | -47.39% (Fri 2022-12-30) | Mon 2023-07-31 | recovered |
| 2 | Fri 2026-02-27 | 2 | 62 | 93.00 | 100.34 | -7.32% | -7.32% (Fri 2026-02-27) | Thu 2026-04-30 | recovered |

## CRWD — 50-month SMA ledger

Sealed month-end history: 2019-06-28 → 2026-11-30 (90 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## CRWD — 50-day SMA (daily bars)

Sealed daily history: 2019-06-12 → 2026-11-30 (1878 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2019-09-06 | 50 | 70 | 19.00 | 20.82 | -8.78% | -35.96% (Fri 2019-10-18) | Fri 2019-11-15 | recovered |
| 2 | Tue 2019-11-19 | 4 | 6 | 14.00 | 14.14 | -0.99% | -3.91% (Thu 2019-11-21) | Mon 2019-11-25 | recovered |
| 3 | Thu 2019-12-05 | 20 | 32 | 13.24 | 13.48 | -1.81% | -11.08% (Tue 2019-12-10) | Mon 2020-01-06 | recovered |
| 4 | Tue 2020-03-03 | 15 | 21 | 14.12 | 14.60 | -3.31% | -42.87% (Mon 2020-03-16) | Tue 2020-03-24 | recovered |
| 5 | Fri 2020-08-07 | 6 | 10 | 25.44 | 25.84 | -1.54% | -6.31% (Mon 2020-08-10) | Mon 2020-08-17 | recovered |
| 6 | Wed 2020-10-28 | 5 | 7 | 32.89 | 33.35 | -1.36% | -7.58% (Fri 2020-10-30) | Wed 2020-11-04 | recovered |
| 7 | Wed 2021-03-03 | 28 | 41 | 52.66 | 55.15 | -4.52% | -17.89% (Mon 2021-03-08) | Tue 2021-04-13 | recovered |
| 8 | Tue 2021-05-04 | 11 | 15 | 49.45 | 50.48 | -2.05% | -7.25% (Thu 2021-05-13) | Wed 2021-05-19 | recovered |
| 9 | Wed 2021-08-11 | 9 | 13 | 59.97 | 62.16 | -3.52% | -7.10% (Tue 2021-08-17) | Tue 2021-08-24 | recovered |
| 10 | Mon 2021-09-27 | 12 | 16 | 63.34 | 64.74 | -2.16% | -7.33% (Wed 2021-09-29) | Wed 2021-10-13 | recovered |
| 11 | Thu 2021-11-18 | 60 | 89 | 66.18 | 66.46 | -0.42% | -24.36% (Mon 2021-12-06) | Tue 2022-02-15 | recovered |
| 12 | Wed 2022-02-16 | 7 | 12 | 45.82 | 47.15 | -2.81% | -12.80% (Wed 2022-02-23) | Mon 2022-02-28 | recovered |
| 13 | Fri 2022-03-04 | 4 | 6 | 44.76 | 45.89 | -2.47% | -13.71% (Tue 2022-03-08) | Thu 2022-03-10 | recovered |
| 14 | Fri 2022-04-29 | 38 | 56 | 49.69 | 50.89 | -2.36% | -32.24% (Wed 2022-05-11) | Fri 2022-06-24 | recovered |
| 15 | Wed 2022-08-31 | 6 | 9 | 45.65 | 46.50 | -1.83% | -7.90% (Tue 2022-09-06) | Fri 2022-09-09 | recovered |
| 16 | Tue 2022-09-13 | 98 | 142 | 46.17 | 46.67 | -1.06% | -25.37% (Thu 2023-01-05) | Thu 2023-02-02 | recovered |
| 17 | Tue 2023-04-25 | 9 | 13 | 30.54 | 31.82 | -4.04% | -8.68% (Tue 2023-05-02) | Mon 2023-05-08 | recovered |
| 18 | Fri 2023-08-04 | 6 | 10 | 37.62 | 37.80 | -0.47% | -3.67% (Wed 2023-08-09) | Mon 2023-08-14 | recovered |
| 19 | Tue 2023-08-15 | 4 | 6 | 37.41 | 37.60 | -0.52% | -3.83% (Thu 2023-08-17) | Mon 2023-08-21 | recovered |
| 20 | Thu 2023-08-24 | 5 | 7 | 36.36 | 37.52 | -3.09% | -3.78% (Mon 2023-08-28) | Thu 2023-08-31 | recovered |
| 21 | Thu 2024-04-04 | 22 | 32 | 77.30 | 79.22 | -2.43% | -11.05% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 22 | Thu 2024-05-30 | 4 | 6 | 78.98 | 79.51 | -0.67% | -3.58% (Tue 2024-06-04) | Wed 2024-06-05 | recovered |
| 23 | Wed 2024-07-17 | 45 | 64 | 88.73 | 89.45 | -0.80% | -36.10% (Fri 2024-08-02) | Thu 2024-09-19 | recovered |
| 24 | Wed 2025-03-05 | 29 | 41 | 91.36 | 96.62 | -5.44% | -19.73% (Mon 2025-03-10) | Tue 2025-04-15 | recovered |
| 25 | Wed 2025-04-16 | 4 | 7 | 94.96 | 95.02 | -0.06% | -4.07% (Mon 2025-04-21) | Wed 2025-04-23 | recovered |
| 26 | Tue 2025-07-22 | 40 | 57 | 117.81 | 118.21 | -0.34% | -11.48% (Thu 2025-08-21) | Wed 2025-09-17 | recovered |
| 27 | Fri 2025-12-12 | 57 | 87 | 126.19 | 129.24 | -2.36% | -22.45% (Mon 2026-02-23) | Mon 2026-03-09 | recovered |
| 28 | Fri 2026-03-20 | 11 | 18 | 102.25 | 106.42 | -3.92% | -11.62% (Fri 2026-03-27) | Tue 2026-04-07 | recovered |
| 29 | Thu 2026-04-09 | 4 | 6 | 98.67 | 102.33 | -3.57% | -6.99% (Fri 2026-04-10) | Wed 2026-04-15 | recovered |
| 30 | Thu 2026-08-20 | 5 | 7 | 190.34 | 192.54 | -1.14% | -4.34% (Tue 2026-08-25) | Thu 2026-08-27 | recovered |
| 31 | Wed 2026-11-04 | 18 | 26 | 241.00 | 243.44 | -1.00% | -15.23% (Mon 2026-11-23) | — | **ONGOING** |

## CRWD — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2019-06-14 → 2026-11-30 (391 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2023-06-23 | 10 | 70 | 35.91 | 38.40 | -6.49% | -6.63% (Fri 2023-07-07) | Fri 2023-09-01 | recovered |

## CSCO — 20-month SMA ledger

Sealed month-end history: 1990-03-01 → 2026-11-30 (441 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Thu 2019-10-31 | 16 | 484 | 47.51 | 48.17 | -1.38% | -23.27% (Fri 2020-10-30) | Fri 2021-02-26 | recovered |
| 2 | Fri 2022-04-29 | 11 | 336 | 48.98 | 51.01 | -3.98% | -22.36% (Fri 2022-09-30) | Fri 2023-03-31 | recovered |
| 3 | Fri 2023-04-28 | 2 | 63 | 47.25 | 50.10 | -5.69% | -5.69% (Fri 2023-04-28) | Fri 2023-06-30 | recovered |
| 4 | Tue 2024-04-30 | 4 | 122 | 46.98 | 49.52 | -5.13% | -6.71% (Fri 2024-05-31) | Fri 2024-08-30 | recovered |

## CSCO — 50-month SMA ledger

Sealed month-end history: 1990-03-01 → 2026-11-30 (441 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2020-09-30 | 2 | 61 | 39.39 | 41.81 | -5.78% | -14.31% (Fri 2020-10-30) | Mon 2020-11-30 | recovered |
| 2 | Tue 2022-05-31 | 6 | 183 | 45.05 | 48.61 | -7.32% | -17.73% (Fri 2022-09-30) | Wed 2022-11-30 | recovered |
| 3 | Tue 2024-04-30 | 4 | 122 | 46.98 | 49.08 | -4.27% | -5.53% (Fri 2024-05-31) | Fri 2024-08-30 | recovered |

## CSCO — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2018-03-27 | 11 | 16 | 42.68 | 42.91 | -0.54% | -5.10% (Fri 2018-04-06) | Thu 2018-04-12 | recovered |
| 2 | Thu 2018-05-17 | 10 | 15 | 43.46 | 43.97 | -1.15% | -2.19% (Thu 2018-05-31) | Fri 2018-06-01 | recovered |
| 3 | Tue 2018-06-19 | 26 | 37 | 43.82 | 44.12 | -0.67% | -4.49% (Fri 2018-07-13) | Thu 2018-07-26 | recovered |
| 4 | Fri 2018-07-27 | 6 | 10 | 42.57 | 43.13 | -1.30% | -2.77% (Wed 2018-08-01) | Mon 2018-08-06 | recovered |
| 5 | Wed 2018-10-10 | 20 | 28 | 45.63 | 46.48 | -1.83% | -6.39% (Mon 2018-10-29) | Wed 2018-11-07 | recovered |
| 6 | Fri 2018-11-16 | 7 | 12 | 46.35 | 46.64 | -0.62% | -4.45% (Tue 2018-11-20) | Wed 2018-11-28 | recovered |
| 7 | Fri 2018-12-14 | 23 | 35 | 45.82 | 46.16 | -0.75% | -11.78% (Mon 2018-12-24) | Fri 2019-01-18 | recovered |
| 8 | Tue 2019-05-07 | 7 | 9 | 53.45 | 54.14 | -1.27% | -5.42% (Mon 2019-05-13) | Thu 2019-05-16 | recovered |
| 9 | Thu 2019-05-23 | 9 | 14 | 54.19 | 54.76 | -1.04% | -5.40% (Mon 2019-06-03) | Thu 2019-06-06 | recovered |
| 10 | Wed 2019-07-31 | 69 | 98 | 55.40 | 55.96 | -1.00% | -16.71% (Thu 2019-08-15) | Wed 2019-11-06 | recovered |
| 11 | Thu 2019-11-14 | 22 | 33 | 44.91 | 47.95 | -6.33% | -6.74% (Thu 2019-12-05) | Tue 2019-12-17 | recovered |
| 12 | Fri 2020-02-14 | 40 | 60 | 46.97 | 47.28 | -0.65% | -27.22% (Thu 2020-03-12) | Tue 2020-04-14 | recovered |
| 13 | Thu 2020-08-13 | 63 | 90 | 42.72 | 46.43 | -7.99% | -12.87% (Thu 2020-09-24) | Wed 2020-11-11 | recovered |
| 14 | Mon 2021-09-27 | 26 | 36 | 56.22 | 56.75 | -0.93% | -5.03% (Wed 2021-10-06) | Tue 2021-11-02 | recovered |
| 15 | Thu 2021-11-18 | 6 | 11 | 53.63 | 56.07 | -4.35% | -4.87% (Fri 2021-11-19) | Mon 2021-11-29 | recovered |
| 16 | Wed 2022-01-19 | 48 | 69 | 58.90 | 58.91 | -0.01% | -9.54% (Mon 2022-02-14) | Tue 2022-03-29 | recovered |
| 17 | Tue 2022-04-05 | 73 | 107 | 54.92 | 55.37 | -0.81% | -20.40% (Thu 2022-05-19) | Thu 2022-07-21 | recovered |
| 18 | Tue 2022-09-13 | 29 | 41 | 44.11 | 45.08 | -2.15% | -10.88% (Wed 2022-10-12) | Mon 2022-10-24 | recovered |
| 19 | Wed 2023-01-18 | 5 | 7 | 46.90 | 47.60 | -1.47% | -2.48% (Thu 2023-01-19) | Wed 2023-01-25 | recovered |
| 20 | Mon 2023-02-06 | 7 | 9 | 47.57 | 48.24 | -1.39% | -2.99% (Thu 2023-02-09) | Wed 2023-02-15 | recovered |
| 21 | Wed 2023-04-19 | 22 | 30 | 48.04 | 49.65 | -3.25% | -7.22% (Thu 2023-05-04) | Fri 2023-05-19 | recovered |
| 22 | Thu 2023-09-21 | 68 | 98 | 53.34 | 54.38 | -1.91% | -10.53% (Fri 2023-11-17) | Thu 2023-12-28 | recovered |
| 23 | Thu 2024-02-15 | 16 | 25 | 49.06 | 50.19 | -2.26% | -4.15% (Wed 2024-02-28) | Mon 2024-03-11 | recovered |
| 24 | Thu 2024-03-14 | 5 | 7 | 49.79 | 49.95 | -0.32% | -1.98% (Fri 2024-03-15) | Thu 2024-03-21 | recovered |
| 25 | Fri 2024-03-22 | 4 | 6 | 49.78 | 49.85 | -0.15% | -0.55% (Tue 2024-03-26) | Thu 2024-03-28 | recovered |
| 26 | Tue 2024-04-02 | 5 | 7 | 49.36 | 49.75 | -0.78% | -3.04% (Thu 2024-04-04) | Tue 2024-04-09 | recovered |
| 27 | Fri 2024-04-12 | 22 | 32 | 48.49 | 49.29 | -1.62% | -4.12% (Thu 2024-05-02) | Tue 2024-05-14 | recovered |
| 28 | Thu 2024-05-16 | 24 | 36 | 48.34 | 48.70 | -0.73% | -4.52% (Wed 2024-05-29) | Fri 2024-06-21 | recovered |
| 29 | Fri 2024-07-05 | 5 | 7 | 46.65 | 47.05 | -0.86% | -2.47% (Tue 2024-07-09) | Fri 2024-07-12 | recovered |
| 30 | Fri 2024-08-02 | 9 | 13 | 46.66 | 46.83 | -0.36% | -4.35% (Mon 2024-08-05) | Thu 2024-08-15 | recovered |
| 31 | Tue 2025-03-11 | 40 | 57 | 60.67 | 61.61 | -1.52% | -13.63% (Tue 2025-04-08) | Wed 2025-05-07 | recovered |
| 32 | Fri 2025-08-15 | 7 | 11 | 66.20 | 67.88 | -2.48% | -2.48% (Fri 2025-08-15) | Tue 2025-08-26 | recovered |
| 33 | Tue 2025-09-02 | 12 | 16 | 67.80 | 68.43 | -0.92% | -2.52% (Fri 2025-09-12) | Thu 2025-09-18 | recovered |
| 34 | Mon 2025-09-22 | 6 | 8 | 67.75 | 68.12 | -0.54% | -1.30% (Fri 2025-09-26) | Tue 2025-09-30 | recovered |
| 35 | Mon 2026-01-05 | 14 | 21 | 75.58 | 75.85 | -0.35% | -3.91% (Tue 2026-01-20) | Mon 2026-01-26 | recovered |
| 36 | Mon 2026-03-30 | 4 | 7 | 77.04 | 78.98 | -2.46% | -2.46% (Mon 2026-03-30) | Mon 2026-04-06 | recovered |
| 37 | Wed 2026-07-15 | 14 | 20 | 111.77 | 115.26 | -3.03% | -5.14% (Thu 2026-07-16) | Tue 2026-08-04 | recovered |
| 38 | Thu 2026-08-13 | 35 | 50 | 113.47 | 117.72 | -3.61% | -5.84% (Thu 2026-08-20) | Fri 2026-10-02 | recovered |
| 39 | Thu 2026-10-15 | 7 | 11 | 109.85 | 111.89 | -1.83% | -4.96% (Thu 2026-10-22) | Mon 2026-10-26 | recovered |
| 40 | Thu 2026-10-29 | 22 | 32 | 108.59 | 110.10 | -1.37% | -14.69% (Fri 2026-11-20) | — | **ONGOING** |

## CSCO — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-05-20 | 28 | 196 | 42.94 | 49.14 | -12.62% | -18.31% (Fri 2022-09-30) | Fri 2022-12-02 | recovered |
| 2 | Fri 2022-12-09 | 10 | 70 | 48.46 | 48.99 | -1.07% | -4.30% (Fri 2023-01-20) | Fri 2023-02-17 | recovered |
| 3 | Fri 2024-04-05 | 20 | 140 | 48.55 | 49.60 | -2.11% | -8.94% (Fri 2024-08-09) | Fri 2024-08-23 | recovered |

## DELL — 20-month SMA ledger

Sealed month-end history: 2016-09-01 → 2026-11-30 (123 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2019-11-29 | 7 | 214 | 24.58 | 26.61 | -7.65% | -24.52% (Tue 2020-03-31) | Tue 2020-06-30 | recovered |
| 2 | Thu 2022-06-30 | 12 | 365 | 46.21 | 48.29 | -4.31% | -29.85% (Fri 2022-09-30) | Fri 2023-06-30 | recovered |
| 3 | Mon 2025-03-31 | 2 | 60 | 91.15 | 102.50 | -11.07% | -12.00% (Wed 2025-04-30) | Fri 2025-05-30 | recovered |

## DELL — 50-month SMA ledger

Sealed month-end history: 2016-09-01 → 2026-11-30 (123 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## DELL — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-01-29 | 27 | 38 | 20.99 | 23.09 | -9.10% | -18.26% (Thu 2018-02-08) | Thu 2018-03-08 | recovered |
| 2 | Wed 2018-03-21 | 16 | 23 | 21.33 | 21.45 | -0.59% | -4.18% (Wed 2018-03-28) | Fri 2018-04-13 | recovered |
| 3 | Fri 2018-04-20 | 14 | 20 | 20.39 | 20.60 | -1.01% | -4.45% (Wed 2018-05-02) | Thu 2018-05-10 | recovered |
| 4 | Mon 2018-10-08 | 22 | 30 | 26.82 | 26.83 | -0.06% | -8.91% (Mon 2018-10-29) | Wed 2018-11-07 | recovered |
| 5 | Mon 2018-12-24 | 28 | 43 | 22.59 | 27.82 | -18.78% | -19.96% (Mon 2019-01-14) | Tue 2019-02-05 | recovered |
| 6 | Fri 2019-05-31 | 41 | 60 | 30.18 | 32.63 | -7.51% | -19.86% (Mon 2019-06-17) | Tue 2019-07-30 | recovered |
| 7 | Fri 2019-08-02 | 23 | 34 | 26.56 | 28.09 | -5.43% | -13.25% (Wed 2019-08-28) | Thu 2019-09-05 | recovered |
| 8 | Fri 2019-09-27 | 12 | 18 | 25.82 | 26.34 | -1.96% | -4.75% (Tue 2019-10-08) | Tue 2019-10-15 | recovered |
| 9 | Wed 2019-10-16 | 6 | 8 | 25.62 | 25.72 | -0.39% | -1.66% (Fri 2019-10-18) | Thu 2019-10-24 | recovered |
| 10 | Wed 2019-11-27 | 19 | 29 | 25.50 | 26.56 | -3.98% | -9.06% (Tue 2019-12-03) | Thu 2019-12-26 | recovered |
| 11 | Fri 2020-01-03 | 9 | 13 | 25.63 | 26.18 | -2.11% | -3.87% (Fri 2020-01-10) | Thu 2020-01-16 | recovered |
| 12 | Fri 2020-01-17 | 11 | 18 | 25.51 | 25.95 | -1.68% | -5.02% (Mon 2020-01-27) | Tue 2020-02-04 | recovered |
| 13 | Mon 2020-02-24 | 45 | 64 | 24.49 | 25.64 | -4.49% | -38.07% (Wed 2020-03-18) | Tue 2020-04-28 | recovered |
| 14 | Mon 2020-10-26 | 15 | 21 | 32.81 | 33.54 | -2.16% | -9.10% (Fri 2020-10-30) | Mon 2020-11-16 | recovered |
| 15 | Tue 2021-06-22 | 5 | 7 | 50.56 | 50.63 | -0.13% | -1.07% (Thu 2021-06-24) | Tue 2021-06-29 | recovered |
| 16 | Wed 2021-06-30 | 6 | 9 | 50.52 | 50.72 | -0.39% | -1.56% (Tue 2021-07-06) | Fri 2021-07-09 | recovered |
| 17 | Mon 2021-07-12 | 22 | 30 | 49.23 | 50.60 | -2.71% | -7.22% (Fri 2021-07-16) | Wed 2021-08-11 | recovered |
| 18 | Tue 2021-08-31 | 8 | 13 | 49.40 | 49.63 | -0.48% | -2.80% (Wed 2021-09-08) | Mon 2021-09-13 | recovered |
| 19 | Thu 2021-12-16 | 6 | 11 | 54.99 | 55.92 | -1.66% | -4.17% (Mon 2021-12-20) | Mon 2021-12-27 | recovered |
| 20 | Fri 2022-01-21 | 7 | 11 | 55.57 | 56.99 | -2.49% | -2.80% (Wed 2022-01-26) | Tue 2022-02-01 | recovered |
| 21 | Tue 2022-02-22 | 67 | 94 | 57.13 | 57.65 | -0.90% | -17.20% (Fri 2022-05-20) | Fri 2022-05-27 | recovered |
| 22 | Thu 2022-06-30 | 28 | 41 | 46.21 | 47.11 | -1.90% | -9.80% (Wed 2022-07-06) | Wed 2022-08-10 | recovered |
| 23 | Fri 2022-08-26 | 44 | 63 | 41.43 | 45.62 | -9.18% | -18.58% (Thu 2022-09-29) | Fri 2022-10-28 | recovered |
| 24 | Thu 2022-12-15 | 11 | 19 | 39.38 | 39.75 | -0.92% | -4.16% (Wed 2022-12-28) | Tue 2023-01-03 | recovered |
| 25 | Wed 2023-01-11 | 15 | 22 | 40.77 | 41.25 | -1.16% | -4.71% (Thu 2023-01-19) | Thu 2023-02-02 | recovered |
| 26 | Tue 2023-02-28 | 23 | 31 | 40.64 | 40.91 | -0.67% | -10.40% (Mon 2023-03-13) | Fri 2023-03-31 | recovered |
| 27 | Mon 2023-12-04 | 6 | 8 | 69.32 | 69.84 | -0.74% | -3.10% (Wed 2023-12-06) | Tue 2023-12-12 | recovered |
| 28 | Fri 2024-06-07 | 4 | 6 | 129.97 | 132.32 | -1.77% | -1.77% (Fri 2024-06-07) | Thu 2024-06-13 | recovered |
| 29 | Fri 2024-07-12 | 45 | 66 | 139.57 | 140.77 | -0.85% | -33.64% (Wed 2024-08-07) | Mon 2024-09-16 | recovered |
| 30 | Mon 2024-12-02 | 50 | 74 | 125.84 | 127.45 | -1.26% | -16.39% (Tue 2025-01-28) | Fri 2025-02-14 | recovered |
| 31 | Thu 2025-02-27 | 45 | 64 | 107.83 | 112.88 | -4.48% | -29.46% (Fri 2025-04-04) | Fri 2025-05-02 | recovered |
| 32 | Fri 2025-08-29 | 12 | 19 | 122.15 | 129.02 | -5.32% | -6.27% (Tue 2025-09-02) | Wed 2025-09-17 | recovered |
| 33 | Mon 2025-11-10 | 62 | 92 | 142.69 | 142.92 | -0.16% | -18.30% (Thu 2025-11-20) | Tue 2026-02-10 | recovered |
| 34 | Wed 2026-02-11 | 9 | 14 | 124.16 | 124.79 | -0.51% | -9.31% (Thu 2026-02-12) | Wed 2026-02-25 | recovered |
| 35 | Wed 2026-10-14 | 33 | 47 | 507.93 | 512.76 | -0.94% | -40.98% (Fri 2026-11-20) | — | **ONGOING** |

## DELL — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## IBM — 20-month SMA ledger

Sealed month-end history: 1962-01-01 → 2026-11-30 (341 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-28 | 17 | 518 | 148.98 | 151.30 | -1.54% | -22.84% (Wed 2018-10-31) | Wed 2019-07-31 | recovered |
| 2 | Thu 2019-10-31 | 3 | 92 | 127.85 | 131.79 | -2.99% | -2.99% (Thu 2019-10-31) | Fri 2020-01-31 | recovered |
| 3 | Fri 2020-02-28 | 13 | 397 | 124.43 | 130.02 | -4.30% | -17.40% (Tue 2020-03-31) | Wed 2021-03-31 | recovered |
| 4 | Fri 2021-10-29 | 2 | 63 | 119.60 | 122.37 | -2.26% | -4.74% (Tue 2021-11-30) | Fri 2021-12-31 | recovered |
| 5 | Wed 2022-08-31 | 2 | 61 | 128.45 | 129.89 | -1.11% | -8.71% (Fri 2022-09-30) | Mon 2022-10-31 | recovered |
| 6 | Tue 2023-02-28 | 4 | 122 | 129.30 | 132.03 | -2.07% | -3.84% (Fri 2023-04-28) | Fri 2023-06-30 | recovered |
| 7 | Fri 2026-02-27 | 3 | 91 | 240.21 | 252.98 | -5.05% | -10.10% (Thu 2026-04-30) | Fri 2026-05-29 | recovered |
| 8 | Fri 2026-07-31 | 5 | 122 | 223.65 | 264.31 | -15.38% | -16.45% (Wed 2026-09-30) | — | **ONGOING** |

## IBM — 50-month SMA ledger

Sealed month-end history: 1962-01-01 → 2026-11-30 (341 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-28 | 38 | 1157 | 148.98 | 152.09 | -2.05% | -30.21% (Mon 2018-12-31) | Fri 2021-04-30 | recovered |
| 2 | Fri 2021-10-29 | 2 | 63 | 119.60 | 129.74 | -7.82% | -9.44% (Tue 2021-11-30) | Fri 2021-12-31 | recovered |

## IBM — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2018-02-05 | 14 | 21 | 145.82 | 151.22 | -3.57% | -6.71% (Thu 2018-02-08) | Mon 2018-02-26 | recovered |
| 2 | Tue 2018-02-27 | 8 | 10 | 149.67 | 151.18 | -1.00% | -2.77% (Thu 2018-03-01) | Fri 2018-03-09 | recovered |
| 3 | Mon 2018-03-19 | 16 | 23 | 150.43 | 152.09 | -1.09% | -5.93% (Fri 2018-03-23) | Wed 2018-04-11 | recovered |
| 4 | Wed 2018-04-18 | 38 | 55 | 142.25 | 148.06 | -3.93% | -7.27% (Thu 2018-05-03) | Tue 2018-06-12 | recovered |
| 5 | Wed 2018-06-13 | 17 | 26 | 139.91 | 140.29 | -0.27% | -4.54% (Wed 2018-06-27) | Mon 2018-07-09 | recovered |
| 6 | Tue 2018-10-09 | 61 | 91 | 140.76 | 140.91 | -0.10% | -19.53% (Tue 2018-10-30) | Tue 2019-01-08 | recovered |
| 7 | Tue 2019-05-07 | 30 | 43 | 131.59 | 134.03 | -1.82% | -8.30% (Fri 2019-05-31) | Wed 2019-06-19 | recovered |
| 8 | Wed 2019-08-07 | 20 | 29 | 132.99 | 134.14 | -0.85% | -7.96% (Fri 2019-08-23) | Thu 2019-09-05 | recovered |
| 9 | Thu 2019-10-17 | 45 | 64 | 128.36 | 132.88 | -3.40% | -4.48% (Mon 2019-10-21) | Fri 2019-12-20 | recovered |
| 10 | Wed 2020-02-26 | 41 | 58 | 133.60 | 135.19 | -1.18% | -29.64% (Mon 2020-03-23) | Fri 2020-04-24 | recovered |
| 11 | Fri 2020-06-19 | 17 | 26 | 117.08 | 117.58 | -0.42% | -5.41% (Thu 2020-07-09) | Wed 2020-07-15 | recovered |
| 12 | Fri 2020-09-04 | 7 | 12 | 116.92 | 118.10 | -0.99% | -2.50% (Thu 2020-09-10) | Wed 2020-09-16 | recovered |
| 13 | Fri 2020-09-18 | 13 | 19 | 117.36 | 118.76 | -1.18% | -4.88% (Thu 2020-09-24) | Wed 2020-10-07 | recovered |
| 14 | Tue 2020-10-20 | 24 | 34 | 112.21 | 118.03 | -4.93% | -12.53% (Wed 2020-10-28) | Mon 2020-11-23 | recovered |
| 15 | Fri 2021-01-22 | 30 | 45 | 113.39 | 118.63 | -4.41% | -4.45% (Mon 2021-01-25) | Mon 2021-03-08 | recovered |
| 16 | Fri 2021-07-02 | 21 | 32 | 133.86 | 138.97 | -3.68% | -4.59% (Mon 2021-07-19) | Tue 2021-08-03 | recovered |
| 17 | Mon 2021-08-09 | 38 | 53 | 135.04 | 137.58 | -1.85% | -4.98% (Tue 2021-09-21) | Fri 2021-10-01 | recovered |
| 18 | Thu 2021-10-21 | 39 | 56 | 122.69 | 133.34 | -7.99% | -9.42% (Wed 2021-10-27) | Thu 2021-12-16 | recovered |
| 19 | Mon 2022-02-14 | 28 | 39 | 130.15 | 131.38 | -0.93% | -7.89% (Tue 2022-03-01) | Fri 2022-03-25 | recovered |
| 20 | Thu 2022-04-07 | 7 | 12 | 128.55 | 129.12 | -0.44% | -2.12% (Tue 2022-04-12) | Tue 2022-04-19 | recovered |
| 21 | Tue 2022-07-19 | 20 | 28 | 130.88 | 137.26 | -4.64% | -7.15% (Thu 2022-07-21) | Tue 2022-08-16 | recovered |
| 22 | Tue 2022-08-23 | 41 | 58 | 134.74 | 135.44 | -0.51% | -8.53% (Mon 2022-10-10) | Thu 2022-10-20 | recovered |
| 23 | Wed 2022-12-28 | 6 | 9 | 140.02 | 141.56 | -1.09% | -1.31% (Thu 2023-01-05) | Fri 2023-01-06 | recovered |
| 24 | Wed 2023-01-18 | 52 | 75 | 140.41 | 144.28 | -2.69% | -8.98% (Wed 2023-03-15) | Mon 2023-04-03 | recovered |
| 25 | Tue 2023-04-11 | 28 | 38 | 130.42 | 130.56 | -0.10% | -4.63% (Tue 2023-05-09) | Fri 2023-05-19 | recovered |
| 26 | Tue 2023-09-26 | 22 | 30 | 143.24 | 144.10 | -0.60% | -4.99% (Mon 2023-10-23) | Thu 2023-10-26 | recovered |
| 27 | Wed 2024-04-10 | 49 | 71 | 186.04 | 188.62 | -1.37% | -11.75% (Wed 2024-05-01) | Thu 2024-06-20 | recovered |
| 28 | Fri 2024-10-25 | 19 | 27 | 214.67 | 215.41 | -0.34% | -6.31% (Fri 2024-11-15) | Thu 2024-11-21 | recovered |
| 29 | Fri 2025-01-10 | 4 | 6 | 219.75 | 220.63 | -0.40% | -1.53% (Mon 2025-01-13) | Thu 2025-01-16 | recovered |
| 30 | Wed 2025-04-02 | 21 | 30 | 249.98 | 250.35 | -0.15% | -11.85% (Tue 2025-04-08) | Fri 2025-05-02 | recovered |
| 31 | Thu 2025-07-24 | 37 | 54 | 260.51 | 276.85 | -5.90% | -14.35% (Tue 2025-08-12) | Tue 2025-09-16 | recovered |
| 32 | Tue 2025-12-30 | 7 | 10 | 302.05 | 303.59 | -0.51% | -4.12% (Fri 2026-01-02) | Fri 2026-01-09 | recovered |
| 33 | Tue 2026-01-20 | 7 | 9 | 291.35 | 303.56 | -4.02% | -4.02% (Tue 2026-01-20) | Thu 2026-01-29 | recovered |
| 34 | Tue 2026-02-03 | 51 | 73 | 294.31 | 302.59 | -2.73% | -23.99% (Mon 2026-02-23) | Fri 2026-04-17 | recovered |
| 35 | Thu 2026-04-23 | 20 | 28 | 231.08 | 246.92 | -6.41% | -10.92% (Wed 2026-05-13) | Thu 2026-05-21 | recovered |
| 36 | Tue 2026-07-14 | 40 | 57 | 217.07 | 262.62 | -17.34% | -21.01% (Wed 2026-07-22) | Wed 2026-09-09 | recovered |
| 37 | Thu 2026-09-24 | 15 | 21 | 227.06 | 230.53 | -1.51% | -4.94% (Wed 2026-10-07) | Thu 2026-10-15 | recovered |
| 38 | Tue 2026-11-17 | 6 | 8 | 231.09 | 238.15 | -2.97% | -5.82% (Thu 2026-11-19) | Wed 2026-11-25 | recovered |

## IBM — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2021-10-22 | 9 | 62 | 122.26 | 129.27 | -5.43% | -9.79% (Fri 2021-11-26) | Thu 2021-12-23 | recovered |

## LRCX — 20-month SMA ledger

Sealed month-end history: 1984-05-01 → 2026-11-30 (251 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2018-09-28 | 6 | 182 | 15.17 | 17.21 | -11.85% | -21.85% (Mon 2018-12-31) | Fri 2019-03-29 | recovered |
| 2 | Thu 2022-03-31 | 12 | 365 | 53.76 | 54.83 | -1.94% | -35.01% (Fri 2022-09-30) | Fri 2023-03-31 | recovered |
| 3 | Thu 2024-10-31 | 3 | 92 | 74.35 | 76.89 | -3.30% | -8.48% (Tue 2024-12-31) | Fri 2025-01-31 | recovered |
| 4 | Fri 2025-02-28 | 4 | 122 | 76.74 | 80.51 | -4.69% | -11.11% (Wed 2025-04-30) | Mon 2025-06-30 | recovered |

## LRCX — 50-month SMA ledger

Sealed month-end history: 1984-05-01 → 2026-11-30 (251 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## LRCX — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-01-10 | 4 | 7 | 19.17 | 19.72 | -2.80% | -4.03% (Fri 2018-01-12) | Wed 2018-01-17 | recovered |
| 2 | Tue 2018-01-30 | 14 | 21 | 19.11 | 19.54 | -2.21% | -14.72% (Thu 2018-02-08) | Tue 2018-02-20 | recovered |
| 3 | Thu 2018-04-19 | 15 | 21 | 19.04 | 20.00 | -4.80% | -8.42% (Mon 2018-04-30) | Thu 2018-05-10 | recovered |
| 4 | Thu 2018-06-07 | 35 | 50 | 18.88 | 19.78 | -4.56% | -11.88% (Tue 2018-07-03) | Fri 2018-07-27 | recovered |
| 5 | Fri 2018-08-10 | 61 | 88 | 17.81 | 18.05 | -1.32% | -15.95% (Thu 2018-10-11) | Tue 2018-11-06 | recovered |
| 6 | Fri 2018-11-09 | 5 | 7 | 14.79 | 15.01 | -1.50% | -4.41% (Mon 2018-11-12) | Fri 2018-11-16 | recovered |
| 7 | Mon 2018-11-19 | 5 | 8 | 14.37 | 14.75 | -2.58% | -2.61% (Tue 2018-11-20) | Tue 2018-11-27 | recovered |
| 8 | Thu 2018-12-06 | 22 | 34 | 14.57 | 14.67 | -0.65% | -14.09% (Mon 2018-12-24) | Wed 2019-01-09 | recovered |
| 9 | Mon 2019-05-20 | 29 | 42 | 18.37 | 19.05 | -3.61% | -9.80% (Mon 2019-06-03) | Mon 2019-07-01 | recovered |
| 10 | Tue 2019-07-02 | 7 | 10 | 18.72 | 18.90 | -0.97% | -3.57% (Mon 2019-07-08) | Fri 2019-07-12 | recovered |
| 11 | Mon 2020-02-24 | 38 | 53 | 30.05 | 30.49 | -1.46% | -36.18% (Fri 2020-03-20) | Fri 2020-04-17 | recovered |
| 12 | Thu 2020-04-30 | 6 | 8 | 25.53 | 26.05 | -1.99% | -9.11% (Fri 2020-05-01) | Fri 2020-05-08 | recovered |
| 13 | Thu 2020-09-03 | 23 | 34 | 34.15 | 35.24 | -3.08% | -16.40% (Fri 2020-09-11) | Wed 2020-10-07 | recovered |
| 14 | Wed 2021-03-10 | 4 | 6 | 51.87 | 53.67 | -3.36% | -3.36% (Wed 2021-03-10) | Tue 2021-03-16 | recovered |
| 15 | Mon 2021-05-10 | 4 | 4 | 58.65 | 59.63 | -1.65% | -6.41% (Wed 2021-05-12) | Fri 2021-05-14 | recovered |
| 16 | Fri 2021-06-18 | 4 | 6 | 61.27 | 62.82 | -2.47% | -2.47% (Fri 2021-06-18) | Thu 2021-06-24 | recovered |
| 17 | Tue 2021-07-06 | 4 | 6 | 62.19 | 62.73 | -0.87% | -3.19% (Thu 2021-07-08) | Mon 2021-07-12 | recovered |
| 18 | Tue 2021-07-13 | 6 | 8 | 62.47 | 62.52 | -0.09% | -5.83% (Fri 2021-07-16) | Wed 2021-07-21 | recovered |
| 19 | Tue 2021-08-10 | 25 | 36 | 61.72 | 63.20 | -2.34% | -9.01% (Fri 2021-08-20) | Wed 2021-09-15 | recovered |
| 20 | Fri 2021-09-17 | 4 | 6 | 60.90 | 60.97 | -0.12% | -3.65% (Tue 2021-09-21) | Thu 2021-09-23 | recovered |
| 21 | Tue 2021-09-28 | 26 | 36 | 58.60 | 60.84 | -3.68% | -8.78% (Mon 2021-10-04) | Wed 2021-11-03 | recovered |
| 22 | Wed 2022-01-19 | 48 | 69 | 64.27 | 67.47 | -4.73% | -21.32% (Mon 2022-03-14) | Tue 2022-03-29 | recovered |
| 23 | Wed 2022-03-30 | 33 | 48 | 54.86 | 55.87 | -1.81% | -14.96% (Thu 2022-04-14) | Tue 2022-05-17 | recovered |
| 24 | Wed 2022-05-18 | 6 | 8 | 47.75 | 49.63 | -3.80% | -4.86% (Tue 2022-05-24) | Thu 2022-05-26 | recovered |
| 25 | Fri 2022-06-10 | 26 | 40 | 47.44 | 48.78 | -2.75% | -17.17% (Tue 2022-07-05) | Wed 2022-07-20 | recovered |
| 26 | Fri 2022-08-26 | 44 | 63 | 45.33 | 45.82 | -1.07% | -26.22% (Fri 2022-10-14) | Fri 2022-10-28 | recovered |
| 27 | Thu 2022-12-22 | 9 | 15 | 40.91 | 42.65 | -4.09% | -6.66% (Wed 2022-12-28) | Fri 2023-01-06 | recovered |
| 28 | Wed 2023-04-12 | 6 | 8 | 49.71 | 50.29 | -1.15% | -1.79% (Wed 2023-04-19) | Thu 2023-04-20 | recovered |
| 29 | Mon 2023-09-11 | 23 | 31 | 66.37 | 66.47 | -0.16% | -8.72% (Tue 2023-09-26) | Thu 2023-10-12 | recovered |
| 30 | Fri 2023-10-13 | 16 | 24 | 64.51 | 65.40 | -1.36% | -9.40% (Wed 2023-10-25) | Mon 2023-11-06 | recovered |
| 31 | Wed 2024-04-17 | 20 | 28 | 91.23 | 94.15 | -3.10% | -7.95% (Mon 2024-04-22) | Wed 2024-05-15 | recovered |
| 32 | Wed 2024-07-17 | 50 | 71 | 96.77 | 100.17 | -3.40% | -23.88% (Wed 2024-08-07) | Thu 2024-09-26 | recovered |
| 33 | Tue 2024-10-15 | 17 | 23 | 76.36 | 80.36 | -4.98% | -9.10% (Fri 2024-10-18) | Thu 2024-11-07 | recovered |
| 34 | Mon 2024-11-11 | 14 | 21 | 76.17 | 77.54 | -1.76% | -9.48% (Fri 2024-11-15) | Mon 2024-12-02 | recovered |
| 35 | Wed 2024-12-18 | 10 | 16 | 75.20 | 75.73 | -0.70% | -5.68% (Thu 2024-12-19) | Fri 2025-01-03 | recovered |
| 36 | Thu 2025-02-27 | 4 | 6 | 76.17 | 78.69 | -3.20% | -3.66% (Mon 2025-03-03) | Wed 2025-03-05 | recovered |
| 37 | Mon 2025-03-10 | 38 | 53 | 73.81 | 78.95 | -6.52% | -24.44% (Fri 2025-04-04) | Fri 2025-05-02 | recovered |
| 38 | Thu 2026-03-05 | 8 | 12 | 214.68 | 218.48 | -1.74% | -8.97% (Fri 2026-03-06) | Tue 2026-03-17 | recovered |
| 39 | Thu 2026-03-26 | 8 | 13 | 211.62 | 227.40 | -6.94% | -11.96% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 40 | Thu 2026-07-16 | 22 | 32 | 320.96 | 335.50 | -4.33% | -25.15% (Wed 2026-07-29) | Mon 2026-08-17 | recovered |
| 41 | Tue 2026-08-18 | 24 | 35 | 327.92 | 338.11 | -3.01% | -13.14% (Wed 2026-09-16) | Tue 2026-09-22 | recovered |
| 42 | Mon 2026-10-12 | 35 | 49 | 309.56 | 311.02 | -0.47% | -35.41% (Thu 2026-11-05) | — | **ONGOING** |

## LRCX — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## MSFT — 20-month SMA ledger

Sealed month-end history: 1986-03-01 → 2026-11-30 (244 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2022-08-31 | 7 | 212 | 261.47 | 280.33 | -6.73% | -17.20% (Mon 2022-10-31) | Fri 2023-03-31 | recovered |
| 2 | Mon 2025-03-31 | 2 | 60 | 375.39 | 396.22 | -5.26% | -5.26% (Mon 2025-03-31) | Fri 2025-05-30 | recovered |
| 3 | Fri 2026-01-30 | 4 | 119 | 430.29 | 449.32 | -4.24% | -16.67% (Tue 2026-03-31) | Fri 2026-05-29 | recovered |

## MSFT — 50-month SMA ledger

Sealed month-end history: 1986-03-01 → 2026-11-30 (244 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## MSFT — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2018-03-27 | 5 | 8 | 89.47 | 92.16 | -2.92% | -3.97% (Mon 2018-04-02) | Wed 2018-04-04 | recovered |
| 2 | Wed 2018-10-10 | 4 | 6 | 106.16 | 110.65 | -4.06% | -4.28% (Thu 2018-10-11) | Tue 2018-10-16 | recovered |
| 3 | Wed 2018-10-17 | 15 | 21 | 110.71 | 110.77 | -0.05% | -7.48% (Wed 2018-10-24) | Wed 2018-11-07 | recovered |
| 4 | Fri 2018-11-09 | 12 | 19 | 109.57 | 110.34 | -0.70% | -7.33% (Tue 2018-11-20) | Wed 2018-11-28 | recovered |
| 5 | Fri 2018-12-14 | 21 | 33 | 106.03 | 107.89 | -1.72% | -11.84% (Mon 2018-12-24) | Wed 2019-01-16 | recovered |
| 6 | Fri 2019-08-23 | 4 | 6 | 133.39 | 136.78 | -2.48% | -2.48% (Fri 2019-08-23) | Thu 2019-08-29 | recovered |
| 7 | Thu 2020-03-05 | 22 | 32 | 166.27 | 169.23 | -1.75% | -19.52% (Mon 2020-03-16) | Mon 2020-04-06 | recovered |
| 8 | Tue 2020-09-08 | 17 | 23 | 202.66 | 211.05 | -3.97% | -4.91% (Fri 2020-09-18) | Thu 2020-10-01 | recovered |
| 9 | Fri 2020-10-02 | 5 | 7 | 206.19 | 210.50 | -2.05% | -2.29% (Tue 2020-10-06) | Fri 2020-10-09 | recovered |
| 10 | Wed 2020-10-28 | 5 | 7 | 202.68 | 212.62 | -4.67% | -4.67% (Wed 2020-10-28) | Wed 2020-11-04 | recovered |
| 11 | Mon 2021-05-17 | 5 | 7 | 245.18 | 246.04 | -0.35% | -1.39% (Wed 2021-05-19) | Mon 2021-05-24 | recovered |
| 12 | Tue 2021-09-28 | 7 | 9 | 283.52 | 294.26 | -3.65% | -4.23% (Thu 2021-09-30) | Thu 2021-10-07 | recovered |
| 13 | Tue 2022-01-04 | 51 | 73 | 329.01 | 332.72 | -1.12% | -11.66% (Tue 2022-01-25) | Fri 2022-03-18 | recovered |
| 14 | Fri 2022-04-08 | 59 | 89 | 296.97 | 298.61 | -0.55% | -12.01% (Mon 2022-06-13) | Wed 2022-07-06 | recovered |
| 15 | Tue 2022-07-12 | 6 | 8 | 253.67 | 263.42 | -3.70% | -3.88% (Wed 2022-07-13) | Wed 2022-07-20 | recovered |
| 16 | Fri 2022-08-26 | 53 | 76 | 268.09 | 269.44 | -0.50% | -13.65% (Tue 2022-10-11) | Thu 2022-11-10 | recovered |
| 17 | Thu 2022-12-22 | 4 | 7 | 238.19 | 240.56 | -0.98% | -2.58% (Wed 2022-12-28) | Thu 2022-12-29 | recovered |
| 18 | Fri 2022-12-30 | 14 | 24 | 239.82 | 240.87 | -0.44% | -7.44% (Thu 2023-01-05) | Mon 2023-01-23 | recovered |
| 19 | Wed 2023-08-02 | 23 | 34 | 327.50 | 335.89 | -2.50% | -5.48% (Fri 2023-08-18) | Tue 2023-09-05 | recovered |
| 20 | Fri 2023-09-15 | 15 | 21 | 330.22 | 332.27 | -0.62% | -5.33% (Tue 2023-09-26) | Fri 2023-10-06 | recovered |
| 21 | Mon 2024-04-15 | 15 | 21 | 413.64 | 415.19 | -0.37% | -5.92% (Tue 2024-04-30) | Mon 2024-05-06 | recovered |
| 22 | Wed 2024-07-24 | 35 | 50 | 428.90 | 438.80 | -2.26% | -9.75% (Mon 2024-08-05) | Thu 2024-09-12 | recovered |
| 23 | Wed 2024-10-02 | 8 | 12 | 417.13 | 418.77 | -0.39% | -2.06% (Mon 2024-10-07) | Mon 2024-10-14 | recovered |
| 24 | Wed 2024-10-16 | 4 | 6 | 416.12 | 418.77 | -0.63% | -0.63% (Wed 2024-10-16) | Tue 2024-10-22 | recovered |
| 25 | Thu 2024-10-31 | 5 | 7 | 406.35 | 420.79 | -3.43% | -3.43% (Thu 2024-10-31) | Thu 2024-11-07 | recovered |
| 26 | Fri 2024-11-15 | 7 | 11 | 415.00 | 422.34 | -1.74% | -2.21% (Thu 2024-11-21) | Tue 2024-11-26 | recovered |
| 27 | Mon 2024-12-30 | 12 | 18 | 424.83 | 428.48 | -0.85% | -2.80% (Tue 2025-01-14) | Fri 2025-01-17 | recovered |
| 28 | Thu 2025-01-30 | 59 | 85 | 414.99 | 431.35 | -3.79% | -10.57% (Tue 2025-04-08) | Fri 2025-04-25 | recovered |
| 29 | Fri 2025-08-29 | 10 | 17 | 506.69 | 508.36 | -0.33% | -2.89% (Fri 2025-09-05) | Mon 2025-09-15 | recovered |
| 30 | Tue 2025-09-23 | 4 | 6 | 509.23 | 511.99 | -0.54% | -0.99% (Thu 2025-09-25) | Mon 2025-09-29 | recovered |
| 31 | Wed 2025-11-05 | 55 | 83 | 507.16 | 514.33 | -1.39% | -8.00% (Wed 2026-01-21) | Tue 2026-01-27 | recovered |
| 32 | Thu 2026-01-29 | 51 | 75 | 433.50 | 477.66 | -9.25% | -16.30% (Thu 2026-02-05) | Tue 2026-04-14 | recovered |
| 33 | Tue 2026-06-09 | 27 | 41 | 403.41 | 410.20 | -1.65% | -14.31% (Thu 2026-06-25) | Mon 2026-07-20 | recovered |
| 34 | Tue 2026-07-21 | 7 | 9 | 397.75 | 400.82 | -0.77% | -4.53% (Thu 2026-07-23) | Thu 2026-07-30 | recovered |
| 35 | Mon 2026-11-16 | 10 | 14 | 517.99 | 519.36 | -0.26% | -6.79% (Fri 2026-11-20) | — | **ONGOING** |

## MSFT — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## MU — 20-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-10-31 | 9 | 273 | 37.72 | 41.67 | -9.48% | -26.07% (Fri 2019-05-31) | Wed 2019-07-31 | recovered |
| 2 | Fri 2022-04-29 | 13 | 397 | 68.19 | 76.77 | -11.18% | -34.00% (Fri 2022-09-30) | Wed 2023-05-31 | recovered |
| 3 | Tue 2024-12-31 | 6 | 181 | 84.16 | 91.21 | -7.73% | -19.01% (Wed 2025-04-30) | Mon 2025-06-30 | recovered |

## MU — 50-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2022-08-31 | 5 | 153 | 56.53 | 58.95 | -4.11% | -15.89% (Fri 2022-12-30) | Tue 2023-01-31 | recovered |

## MU — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2018-01-09 | 5 | 8 | 42.97 | 44.16 | -2.70% | -3.19% (Thu 2018-01-11) | Wed 2018-01-17 | recovered |
| 2 | Thu 2018-01-18 | 13 | 19 | 43.99 | 44.18 | -0.43% | -9.38% (Mon 2018-02-05) | Tue 2018-02-06 | recovered |
| 3 | Wed 2018-02-07 | 5 | 7 | 42.01 | 43.22 | -2.80% | -7.10% (Thu 2018-02-08) | Wed 2018-02-14 | recovered |
| 4 | Fri 2018-04-20 | 14 | 20 | 50.62 | 51.21 | -1.15% | -11.72% (Wed 2018-05-02) | Thu 2018-05-10 | recovered |
| 5 | Mon 2018-06-25 | 10 | 15 | 53.16 | 54.84 | -3.06% | -6.44% (Tue 2018-07-03) | Tue 2018-07-10 | recovered |
| 6 | Thu 2018-07-19 | 120 | 175 | 56.22 | 56.76 | -0.95% | -22.43% (Mon 2018-10-29) | Thu 2019-01-10 | recovered |
| 7 | Mon 2019-01-14 | 4 | 4 | 34.67 | 35.86 | -3.32% | -5.82% (Wed 2019-01-16) | Fri 2019-01-18 | recovered |
| 8 | Tue 2019-05-07 | 36 | 51 | 40.26 | 41.38 | -2.71% | -18.60% (Tue 2019-05-28) | Thu 2019-06-27 | recovered |
| 9 | Fri 2019-09-27 | 12 | 18 | 43.21 | 46.08 | -6.23% | -8.40% (Wed 2019-10-02) | Tue 2019-10-15 | recovered |
| 10 | Wed 2019-10-16 | 6 | 8 | 45.16 | 45.59 | -0.94% | -4.84% (Fri 2019-10-18) | Thu 2019-10-24 | recovered |
| 11 | Mon 2019-11-11 | 4 | 4 | 46.26 | 46.93 | -1.42% | -1.42% (Mon 2019-11-11) | Fri 2019-11-15 | recovered |
| 12 | Tue 2019-11-19 | 4 | 6 | 46.58 | 46.80 | -0.47% | -2.43% (Wed 2019-11-20) | Mon 2019-11-25 | recovered |
| 13 | Mon 2020-02-24 | 46 | 65 | 55.01 | 55.98 | -1.74% | -36.75% (Mon 2020-03-16) | Wed 2020-04-29 | recovered |
| 14 | Thu 2020-08-06 | 26 | 39 | 48.70 | 50.17 | -2.93% | -13.45% (Fri 2020-08-21) | Mon 2020-09-14 | recovered |
| 15 | Wed 2021-04-28 | 42 | 61 | 86.03 | 89.38 | -3.74% | -12.90% (Wed 2021-05-12) | Mon 2021-06-28 | recovered |
| 16 | Thu 2021-07-01 | 22 | 33 | 80.11 | 82.18 | -2.52% | -7.23% (Mon 2021-07-19) | Tue 2021-08-03 | recovered |
| 17 | Tue 2021-08-10 | 33 | 48 | 75.91 | 79.36 | -4.35% | -10.96% (Thu 2021-08-12) | Mon 2021-09-27 | recovered |
| 18 | Tue 2021-09-28 | 27 | 37 | 73.10 | 74.49 | -1.87% | -9.04% (Wed 2021-10-13) | Thu 2021-11-04 | recovered |
| 19 | Thu 2022-01-20 | 14 | 20 | 85.07 | 86.82 | -2.02% | -9.93% (Thu 2022-01-27) | Wed 2022-02-09 | recovered |
| 20 | Thu 2022-03-03 | 52 | 75 | 89.18 | 89.57 | -0.43% | -20.37% (Mon 2022-03-14) | Tue 2022-05-17 | recovered |
| 21 | Wed 2022-05-18 | 7 | 9 | 71.05 | 73.37 | -3.17% | -8.63% (Tue 2022-05-24) | Fri 2022-05-27 | recovered |
| 22 | Fri 2022-06-03 | 39 | 59 | 69.94 | 72.09 | -2.98% | -20.75% (Thu 2022-06-16) | Mon 2022-08-01 | recovered |
| 23 | Fri 2022-08-26 | 39 | 56 | 57.63 | 59.97 | -3.90% | -16.53% (Mon 2022-09-26) | Fri 2022-10-21 | recovered |
| 24 | Fri 2022-12-02 | 23 | 35 | 54.68 | 55.09 | -0.74% | -11.02% (Wed 2022-12-28) | Fri 2023-01-06 | recovered |
| 25 | Thu 2023-03-02 | 13 | 19 | 56.43 | 57.42 | -1.72% | -7.36% (Mon 2023-03-13) | Tue 2023-03-21 | recovered |
| 26 | Thu 2023-06-29 | 18 | 27 | 64.33 | 65.02 | -1.05% | -7.00% (Fri 2023-07-07) | Wed 2023-07-26 | recovered |
| 27 | Tue 2023-08-15 | 10 | 14 | 65.33 | 66.28 | -1.44% | -3.92% (Tue 2023-08-22) | Tue 2023-08-29 | recovered |
| 28 | Thu 2023-10-19 | 9 | 13 | 67.53 | 68.00 | -0.69% | -5.25% (Thu 2023-10-26) | Wed 2023-11-01 | recovered |
| 29 | Tue 2024-02-13 | 6 | 9 | 81.53 | 83.23 | -2.04% | -4.92% (Fri 2024-02-16) | Thu 2024-02-22 | recovered |
| 30 | Mon 2024-07-15 | 52 | 73 | 130.87 | 130.98 | -0.08% | -30.81% (Wed 2024-08-07) | Thu 2024-09-26 | recovered |
| 31 | Wed 2024-11-13 | 6 | 8 | 99.92 | 100.93 | -1.00% | -4.92% (Fri 2024-11-15) | Thu 2024-11-21 | recovered |
| 32 | Tue 2024-11-26 | 13 | 20 | 101.80 | 103.07 | -1.23% | -5.35% (Tue 2024-12-10) | Mon 2024-12-16 | recovered |
| 33 | Wed 2024-12-18 | 12 | 20 | 103.90 | 103.92 | -0.02% | -16.52% (Tue 2024-12-31) | Tue 2025-01-07 | recovered |
| 34 | Wed 2025-01-08 | 4 | 7 | 99.41 | 99.64 | -0.23% | -4.21% (Mon 2025-01-13) | Wed 2025-01-15 | recovered |
| 35 | Mon 2025-01-27 | 14 | 18 | 91.11 | 98.64 | -7.63% | -10.25% (Tue 2025-01-28) | Fri 2025-02-14 | recovered |
| 36 | Thu 2025-02-27 | 9 | 13 | 91.82 | 96.33 | -4.68% | -8.63% (Mon 2025-03-10) | Wed 2025-03-12 | recovered |
| 37 | Tue 2025-03-25 | 31 | 44 | 94.18 | 96.54 | -2.45% | -30.78% (Fri 2025-04-04) | Thu 2025-05-08 | recovered |
| 38 | Thu 2025-07-31 | 6 | 8 | 109.14 | 113.17 | -3.56% | -7.44% (Fri 2025-08-01) | Fri 2025-08-08 | recovered |
| 39 | Wed 2025-08-20 | 6 | 8 | 117.21 | 118.18 | -0.82% | -2.05% (Thu 2025-08-21) | Thu 2025-08-28 | recovered |
| 40 | Tue 2026-03-24 | 10 | 15 | 395.53 | 403.16 | -1.89% | -20.43% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 41 | Wed 2026-07-15 | 4 | 6 | 904.28 | 923.98 | -2.13% | -9.08% (Fri 2026-07-17) | Tue 2026-07-21 | recovered |
| 42 | Fri 2026-07-24 | 15 | 21 | 920.95 | 955.39 | -3.60% | -22.90% (Wed 2026-07-29) | Fri 2026-08-14 | recovered |
| 43 | Mon 2026-08-24 | 5 | 7 | 910.43 | 962.88 | -5.45% | -5.45% (Mon 2026-08-24) | Mon 2026-08-31 | recovered |
| 44 | Tue 2026-10-13 | 11 | 15 | 953.19 | 981.98 | -2.93% | -12.97% (Thu 2026-10-22) | Wed 2026-10-28 | recovered |
| 45 | Thu 2026-10-29 | 22 | 32 | 934.27 | 980.50 | -4.72% | -34.83% (Fri 2026-11-20) | — | **ONGOING** |

## MU — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-08-26 | 11 | 77 | 57.63 | 59.81 | -3.64% | -16.74% (Fri 2022-09-30) | Fri 2022-11-11 | recovered |
| 2 | Fri 2022-11-18 | 10 | 70 | 58.58 | 60.96 | -3.90% | -18.52% (Fri 2022-12-30) | Fri 2023-01-27 | recovered |
| 3 | Fri 2023-02-10 | 11 | 77 | 59.82 | 61.90 | -3.36% | -11.70% (Fri 2023-03-10) | Fri 2023-04-28 | recovered |

## NVDA — 20-month SMA ledger

Sealed month-end history: 1999-02-01 → 2026-11-30 (334 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2018-11-30 | 11 | 335 | 4.09 | 5.15 | -20.65% | -35.64% (Mon 2018-12-31) | Thu 2019-10-31 | recovered |
| 2 | Fri 2022-04-29 | 10 | 305 | 18.55 | 19.44 | -4.59% | -39.68% (Fri 2022-09-30) | Tue 2023-02-28 | recovered |

## NVDA — 50-month SMA ledger

Sealed month-end history: 1999-02-01 → 2026-11-30 (334 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## NVDA — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2018-03-27 | 14 | 21 | 5.64 | 5.96 | -5.44% | -9.82% (Fri 2018-04-06) | Tue 2018-04-17 | recovered |
| 2 | Thu 2018-04-19 | 11 | 15 | 5.73 | 5.91 | -3.12% | -8.23% (Wed 2018-04-25) | Fri 2018-05-04 | recovered |
| 3 | Mon 2018-06-25 | 10 | 15 | 5.98 | 6.18 | -3.21% | -4.65% (Wed 2018-06-27) | Tue 2018-07-10 | recovered |
| 4 | Wed 2018-07-18 | 5 | 7 | 6.29 | 6.30 | -0.16% | -1.19% (Tue 2018-07-24) | Wed 2018-07-25 | recovered |
| 5 | Mon 2018-07-30 | 5 | 7 | 6.10 | 6.30 | -3.08% | -3.08% (Mon 2018-07-30) | Mon 2018-08-06 | recovered |
| 6 | Mon 2018-10-08 | 70 | 102 | 6.64 | 6.67 | -0.33% | -39.12% (Mon 2018-11-19) | Fri 2019-01-18 | recovered |
| 7 | Mon 2019-01-28 | 5 | 7 | 3.45 | 3.75 | -7.95% | -11.42% (Tue 2019-01-29) | Mon 2019-02-04 | recovered |
| 8 | Tue 2019-05-07 | 36 | 51 | 4.33 | 4.41 | -1.75% | -22.62% (Mon 2019-06-03) | Thu 2019-06-27 | recovered |
| 9 | Fri 2019-08-09 | 6 | 10 | 3.85 | 3.96 | -2.66% | -6.70% (Thu 2019-08-15) | Mon 2019-08-19 | recovered |
| 10 | Wed 2020-03-11 | 11 | 15 | 6.16 | 6.44 | -4.29% | -23.41% (Mon 2020-03-16) | Thu 2020-03-26 | recovered |
| 11 | Wed 2020-10-28 | 5 | 7 | 12.63 | 13.11 | -3.66% | -4.56% (Fri 2020-10-30) | Wed 2020-11-04 | recovered |
| 12 | Fri 2020-11-20 | 5 | 10 | 13.09 | 13.30 | -1.63% | -2.64% (Tue 2020-11-24) | Mon 2020-11-30 | recovered |
| 13 | Tue 2020-12-08 | 18 | 28 | 13.35 | 13.47 | -0.89% | -3.96% (Wed 2020-12-09) | Tue 2021-01-05 | recovered |
| 14 | Wed 2021-01-27 | 4 | 6 | 12.92 | 13.27 | -2.66% | -2.66% (Wed 2021-01-27) | Tue 2021-02-02 | recovered |
| 15 | Tue 2021-03-02 | 22 | 30 | 13.41 | 13.65 | -1.75% | -14.54% (Mon 2021-03-08) | Thu 2021-04-01 | recovered |
| 16 | Tue 2021-09-28 | 12 | 16 | 20.70 | 20.99 | -1.38% | -6.39% (Mon 2021-10-04) | Thu 2021-10-14 | recovered |
| 17 | Tue 2022-01-04 | 50 | 72 | 29.29 | 29.58 | -0.97% | -24.05% (Thu 2022-01-27) | Thu 2022-03-17 | recovered |
| 18 | Wed 2022-04-06 | 70 | 104 | 24.41 | 24.72 | -1.27% | -28.27% (Thu 2022-05-12) | Tue 2022-07-19 | recovered |
| 19 | Fri 2022-08-26 | 44 | 63 | 16.26 | 17.00 | -4.36% | -24.47% (Mon 2022-09-26) | Fri 2022-10-28 | recovered |
| 20 | Tue 2022-12-27 | 8 | 13 | 14.12 | 15.17 | -6.93% | -7.75% (Wed 2022-12-28) | Mon 2023-01-09 | recovered |
| 21 | Fri 2023-09-15 | 15 | 21 | 43.90 | 45.40 | -3.31% | -9.65% (Thu 2023-09-21) | Fri 2023-10-06 | recovered |
| 22 | Tue 2023-10-17 | 13 | 17 | 43.94 | 44.90 | -2.14% | -9.90% (Thu 2023-10-26) | Fri 2023-11-03 | recovered |
| 23 | Fri 2024-04-19 | 5 | 7 | 76.20 | 84.05 | -9.34% | -9.34% (Fri 2024-04-19) | Fri 2024-04-26 | recovered |
| 24 | Wed 2024-07-24 | 16 | 22 | 114.25 | 117.98 | -3.16% | -17.82% (Wed 2024-08-07) | Thu 2024-08-15 | recovered |
| 25 | Thu 2024-08-29 | 9 | 14 | 117.59 | 120.30 | -2.25% | -13.30% (Fri 2024-09-06) | Thu 2024-09-12 | recovered |
| 26 | Thu 2024-12-12 | 8 | 12 | 137.34 | 139.32 | -1.42% | -7.70% (Wed 2024-12-18) | Tue 2024-12-24 | recovered |
| 27 | Fri 2024-12-27 | 4 | 7 | 137.01 | 139.95 | -2.10% | -4.00% (Tue 2024-12-31) | Fri 2025-01-03 | recovered |
| 28 | Fri 2025-01-10 | 6 | 11 | 135.91 | 139.87 | -2.83% | -5.59% (Tue 2025-01-14) | Tue 2025-01-21 | recovered |
| 29 | Mon 2025-01-27 | 13 | 17 | 118.42 | 139.00 | -14.81% | -14.81% (Mon 2025-01-27) | Thu 2025-02-13 | recovered |
| 30 | Fri 2025-02-21 | 49 | 70 | 134.43 | 134.56 | -0.10% | -22.25% (Fri 2025-04-04) | Fri 2025-05-02 | recovered |
| 31 | Tue 2025-09-02 | 6 | 8 | 170.78 | 171.06 | -0.16% | -3.08% (Fri 2025-09-05) | Wed 2025-09-10 | recovered |
| 32 | Thu 2025-11-20 | 22 | 33 | 180.64 | 186.44 | -3.11% | -8.19% (Wed 2025-12-17) | Tue 2025-12-23 | recovered |
| 33 | Thu 2026-02-26 | 9 | 13 | 184.89 | 185.60 | -0.38% | -4.54% (Fri 2026-02-27) | Wed 2026-03-11 | recovered |
| 34 | Thu 2026-03-12 | 19 | 28 | 183.14 | 185.61 | -1.33% | -9.77% (Mon 2026-03-30) | Thu 2026-04-09 | recovered |
| 35 | Mon 2026-06-22 | 13 | 18 | 208.65 | 209.81 | -0.55% | -8.36% (Fri 2026-06-26) | Fri 2026-07-10 | recovered |
| 36 | Thu 2026-07-16 | 4 | 6 | 207.40 | 209.79 | -1.14% | -3.38% (Fri 2026-07-17) | Wed 2026-07-22 | recovered |
| 37 | Thu 2026-07-23 | 7 | 11 | 208.76 | 209.46 | -0.34% | -8.26% (Wed 2026-07-29) | Mon 2026-08-03 | recovered |
| 38 | Wed 2026-10-14 | 33 | 47 | 221.30 | 223.21 | -0.86% | -39.36% (Fri 2026-11-20) | — | **ONGOING** |

## NVDA — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## ORCL — 20-month SMA ledger

Sealed month-end history: 1986-03-01 → 2026-11-30 (244 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2020-02-28 | 2 | 62 | 49.46 | 51.92 | -4.74% | -6.98% (Tue 2020-03-31) | Thu 2020-04-30 | recovered |
| 2 | Fri 2022-04-29 | 7 | 215 | 73.40 | 75.81 | -3.18% | -22.33% (Fri 2022-09-30) | Wed 2022-11-30 | recovered |
| 3 | Fri 2026-01-30 | 4 | 119 | 164.58 | 184.88 | -10.98% | -21.44% (Fri 2026-02-27) | Fri 2026-05-29 | recovered |
| 4 | Tue 2026-06-30 | 6 | 153 | 146.55 | 188.19 | -22.12% | -38.54% (Mon 2026-11-30) | — | **ONGOING** |

## ORCL — 50-month SMA ledger

Sealed month-end history: 1986-03-01 → 2026-11-30 (244 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2026-09-30 | 3 | 61 | 137.30 | 143.11 | -4.06% | -23.95% (Mon 2026-11-30) | — | **ONGOING** |

## ORCL — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-07 | 5 | 7 | 48.87 | 49.25 | -0.76% | -4.81% (Thu 2018-02-08) | Wed 2018-02-14 | recovered |
| 2 | Tue 2018-03-20 | 43 | 62 | 47.05 | 50.43 | -6.69% | -10.85% (Fri 2018-03-23) | Mon 2018-05-21 | recovered |
| 3 | Thu 2018-06-14 | 16 | 25 | 45.90 | 46.48 | -1.25% | -7.89% (Wed 2018-06-20) | Mon 2018-07-09 | recovered |
| 4 | Tue 2018-10-09 | 19 | 27 | 48.87 | 49.11 | -0.48% | -4.70% (Thu 2018-10-11) | Mon 2018-11-05 | recovered |
| 5 | Tue 2018-11-20 | 8 | 13 | 48.33 | 49.20 | -1.76% | -3.42% (Tue 2018-11-27) | Mon 2018-12-03 | recovered |
| 6 | Tue 2018-12-04 | 22 | 35 | 48.75 | 48.97 | -0.44% | -10.94% (Mon 2018-12-24) | Tue 2019-01-08 | recovered |
| 7 | Thu 2019-05-23 | 11 | 18 | 53.08 | 54.10 | -1.89% | -6.75% (Mon 2019-06-03) | Mon 2019-06-10 | recovered |
| 8 | Fri 2019-06-14 | 4 | 6 | 53.28 | 53.82 | -1.01% | -2.02% (Wed 2019-06-19) | Thu 2019-06-20 | recovered |
| 9 | Fri 2019-08-02 | 27 | 40 | 55.84 | 55.89 | -0.09% | -8.14% (Fri 2019-08-23) | Wed 2019-09-11 | recovered |
| 10 | Thu 2019-09-12 | 12 | 18 | 53.89 | 55.51 | -2.92% | -4.45% (Wed 2019-09-18) | Mon 2019-09-30 | recovered |
| 11 | Tue 2019-12-03 | 5 | 7 | 54.59 | 55.28 | -1.25% | -1.61% (Wed 2019-12-04) | Tue 2019-12-10 | recovered |
| 12 | Fri 2019-12-13 | 22 | 34 | 54.51 | 55.51 | -1.79% | -4.70% (Tue 2019-12-17) | Thu 2020-01-16 | recovered |
| 13 | Fri 2020-01-24 | 8 | 12 | 54.07 | 54.89 | -1.49% | -3.87% (Mon 2020-01-27) | Wed 2020-02-05 | recovered |
| 14 | Mon 2020-02-24 | 30 | 42 | 52.65 | 54.27 | -2.99% | -24.63% (Thu 2020-03-12) | Mon 2020-04-06 | recovered |
| 15 | Mon 2020-08-10 | 6 | 8 | 54.94 | 55.01 | -0.12% | -1.99% (Mon 2020-08-17) | Tue 2020-08-18 | recovered |
| 16 | Mon 2020-10-26 | 25 | 36 | 57.49 | 58.67 | -2.01% | -5.36% (Wed 2020-10-28) | Tue 2020-12-01 | recovered |
| 17 | Tue 2021-02-16 | 4 | 6 | 62.14 | 62.38 | -0.39% | -2.21% (Fri 2021-02-19) | Mon 2021-02-22 | recovered |
| 18 | Wed 2021-06-16 | 11 | 15 | 77.08 | 78.64 | -1.99% | -3.18% (Fri 2021-06-18) | Thu 2021-07-01 | recovered |
| 19 | Tue 2021-09-14 | 7 | 9 | 86.39 | 88.59 | -2.48% | -2.84% (Mon 2021-09-20) | Thu 2021-09-23 | recovered |
| 20 | Fri 2021-11-26 | 10 | 14 | 92.33 | 93.53 | -1.28% | -5.95% (Fri 2021-12-03) | Fri 2021-12-10 | recovered |
| 21 | Mon 2021-12-20 | 60 | 87 | 91.64 | 94.96 | -3.49% | -15.23% (Wed 2022-02-23) | Thu 2022-03-17 | recovered |
| 22 | Fri 2022-04-22 | 49 | 74 | 76.21 | 79.15 | -3.71% | -13.70% (Mon 2022-06-13) | Tue 2022-07-05 | recovered |
| 23 | Wed 2022-09-14 | 27 | 37 | 72.12 | 75.15 | -4.04% | -17.15% (Fri 2022-09-30) | Fri 2022-10-21 | recovered |
| 24 | Thu 2023-03-09 | 9 | 13 | 86.87 | 87.25 | -0.43% | -5.15% (Wed 2023-03-15) | Wed 2023-03-22 | recovered |
| 25 | Tue 2023-08-08 | 5 | 7 | 115.23 | 115.49 | -0.23% | -2.51% (Fri 2023-08-11) | Tue 2023-08-15 | recovered |
| 26 | Wed 2023-08-16 | 5 | 7 | 115.34 | 116.56 | -1.05% | -1.57% (Thu 2023-08-17) | Wed 2023-08-23 | recovered |
| 27 | Tue 2023-09-12 | 41 | 57 | 109.61 | 117.33 | -6.58% | -10.38% (Thu 2023-10-26) | Wed 2023-11-08 | recovered |
| 28 | Tue 2023-12-12 | 25 | 38 | 100.81 | 110.22 | -8.54% | -8.86% (Thu 2023-12-14) | Fri 2024-01-19 | recovered |
| 29 | Wed 2024-04-17 | 19 | 27 | 118.67 | 119.20 | -0.44% | -4.64% (Tue 2024-04-30) | Tue 2024-05-14 | recovered |
| 30 | Thu 2024-05-30 | 4 | 6 | 117.09 | 120.97 | -3.21% | -3.21% (Thu 2024-05-30) | Wed 2024-06-05 | recovered |
| 31 | Fri 2024-08-02 | 11 | 17 | 133.28 | 135.54 | -1.66% | -7.25% (Wed 2024-08-07) | Mon 2024-08-19 | recovered |
| 32 | Tue 2024-12-10 | 27 | 43 | 177.74 | 179.64 | -1.06% | -13.17% (Mon 2025-01-13) | Wed 2025-01-22 | recovered |
| 33 | Mon 2025-01-27 | 9 | 11 | 158.28 | 175.67 | -9.90% | -9.90% (Mon 2025-01-27) | Fri 2025-02-07 | recovered |
| 34 | Thu 2025-02-27 | 45 | 64 | 164.76 | 169.27 | -2.66% | -21.42% (Tue 2025-04-08) | Fri 2025-05-02 | recovered |
| 35 | Fri 2025-08-29 | 6 | 11 | 226.13 | 237.20 | -4.67% | -6.34% (Thu 2025-09-04) | Tue 2025-09-09 | recovered |
| 36 | Wed 2025-10-29 | 112 | 166 | 275.30 | 277.07 | -0.64% | -28.29% (Thu 2026-02-05) | Mon 2026-04-13 | recovered |
| 37 | Wed 2026-06-17 | 39 | 57 | 183.53 | 187.57 | -2.16% | -32.97% (Fri 2026-07-24) | Thu 2026-08-13 | recovered |
| 38 | Fri 2026-08-14 | 5 | 7 | 150.52 | 152.37 | -1.21% | -4.27% (Tue 2026-08-18) | Fri 2026-08-21 | recovered |
| 39 | Thu 2026-09-24 | 8 | 12 | 139.54 | 141.99 | -1.72% | -6.86% (Mon 2026-09-28) | Tue 2026-10-06 | recovered |
| 40 | Wed 2026-10-07 | 15 | 21 | 143.56 | 145.11 | -1.07% | -12.51% (Thu 2026-10-22) | Wed 2026-10-28 | recovered |
| 41 | Thu 2026-10-29 | 22 | 32 | 139.56 | 142.03 | -1.74% | -23.42% (Fri 2026-11-20) | — | **ONGOING** |

## ORCL — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2026-09-18 | 12 | 73 | 147.61 | 149.98 | -1.58% | -33.42% (Fri 2026-11-20) | — | **ONGOING** |

## PLTR — 20-month SMA ledger

Sealed month-end history: 2020-09-30 → 2026-11-30 (75 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2026-06-30 | 2 | 62 | 116.67 | 133.38 | -12.53% | -12.53% (Tue 2026-06-30) | Mon 2026-08-31 | recovered |

## PLTR — 50-month SMA ledger

Sealed month-end history: 2020-09-30 → 2026-11-30 (75 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## PLTR — 50-day SMA (daily bars)

Sealed daily history: 2020-09-30 → 2026-11-30 (1549 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 2021-02-22 | 67 | 94 | 28.00 | 28.87 | -3.00% | -22.58% (Wed 2021-03-24) | Thu 2021-05-27 | recovered |
| 2 | Mon 2021-07-12 | 23 | 31 | 22.95 | 23.14 | -0.82% | -7.84% (Fri 2021-07-30) | Thu 2021-08-12 | recovered |
| 3 | Wed 2021-09-29 | 18 | 26 | 24.52 | 24.81 | -1.15% | -6.98% (Mon 2021-10-04) | Mon 2021-10-25 | recovered |
| 4 | Tue 2021-11-09 | 91 | 133 | 24.25 | 25.59 | -5.23% | -32.69% (Tue 2022-02-22) | Tue 2022-03-22 | recovered |
| 5 | Thu 2022-04-21 | 43 | 63 | 12.33 | 12.49 | -1.32% | -43.35% (Wed 2022-05-11) | Thu 2022-06-23 | recovered |
| 6 | Wed 2022-08-17 | 43 | 62 | 9.43 | 9.52 | -0.93% | -22.14% (Tue 2022-09-06) | Tue 2022-10-18 | recovered |
| 7 | Fri 2022-11-04 | 5 | 7 | 7.93 | 7.97 | -0.52% | -11.92% (Wed 2022-11-09) | Fri 2022-11-11 | recovered |
| 8 | Thu 2022-11-17 | 43 | 67 | 7.62 | 7.99 | -4.65% | -20.45% (Tue 2022-12-27) | Mon 2023-01-23 | recovered |
| 9 | Thu 2023-04-20 | 13 | 19 | 8.15 | 8.27 | -1.46% | -8.85% (Thu 2023-05-04) | Tue 2023-05-09 | recovered |
| 10 | Wed 2023-08-09 | 15 | 21 | 15.25 | 16.16 | -5.63% | -12.69% (Thu 2023-08-17) | Wed 2023-08-30 | recovered |
| 11 | Thu 2023-08-31 | 20 | 29 | 14.98 | 16.07 | -6.77% | -12.87% (Thu 2023-09-21) | Fri 2023-09-29 | recovered |
| 12 | Wed 2023-10-25 | 6 | 8 | 15.59 | 15.65 | -0.38% | -6.26% (Mon 2023-10-30) | Thu 2023-11-02 | recovered |
| 13 | Wed 2023-12-06 | 6 | 8 | 17.13 | 17.72 | -3.36% | -3.36% (Wed 2023-12-06) | Thu 2023-12-14 | recovered |
| 14 | Mon 2023-12-18 | 33 | 50 | 17.84 | 18.06 | -1.23% | -11.32% (Fri 2024-01-05) | Tue 2024-02-06 | recovered |
| 15 | Mon 2024-04-08 | 20 | 28 | 23.00 | 23.08 | -0.36% | -13.98% (Fri 2024-04-19) | Mon 2024-05-06 | recovered |
| 16 | Tue 2024-05-07 | 19 | 28 | 21.40 | 23.37 | -8.42% | -11.03% (Fri 2024-05-10) | Tue 2024-06-04 | recovered |
| 17 | Thu 2025-02-27 | 4 | 6 | 84.77 | 86.10 | -1.54% | -3.48% (Mon 2025-03-03) | Wed 2025-03-05 | recovered |
| 18 | Thu 2025-03-06 | 11 | 15 | 80.46 | 87.12 | -7.65% | -12.33% (Mon 2025-03-10) | Fri 2025-03-21 | recovered |
| 19 | Thu 2025-03-27 | 13 | 19 | 90.09 | 90.63 | -0.59% | -19.44% (Fri 2025-04-04) | Tue 2025-04-15 | recovered |
| 20 | Wed 2025-09-03 | 4 | 6 | 154.90 | 156.22 | -0.84% | -2.28% (Fri 2025-09-05) | Tue 2025-09-09 | recovered |
| 21 | Thu 2025-11-13 | 15 | 22 | 172.14 | 180.05 | -4.40% | -14.14% (Fri 2025-11-21) | Fri 2025-12-05 | recovered |
| 22 | Tue 2025-12-30 | 5 | 8 | 180.84 | 181.29 | -0.25% | -7.23% (Fri 2026-01-02) | Wed 2026-01-07 | recovered |
| 23 | Thu 2026-01-08 | 46 | 68 | 176.86 | 180.59 | -2.06% | -25.05% (Thu 2026-02-05) | Tue 2026-03-17 | recovered |
| 24 | Thu 2026-03-26 | 5 | 7 | 147.56 | 149.68 | -1.41% | -7.17% (Mon 2026-03-30) | Thu 2026-04-02 | recovered |
| 25 | Wed 2026-04-08 | 7 | 9 | 140.76 | 145.62 | -3.34% | -11.28% (Fri 2026-04-10) | Fri 2026-04-17 | recovered |
| 26 | Thu 2026-04-23 | 7 | 11 | 141.57 | 144.20 | -1.83% | -4.80% (Wed 2026-04-29) | Mon 2026-05-04 | recovered |
| 27 | Tue 2026-05-05 | 16 | 23 | 135.91 | 145.51 | -6.59% | -10.41% (Wed 2026-05-13) | Thu 2026-05-28 | recovered |
| 28 | Fri 2026-06-05 | 20 | 32 | 135.53 | 140.90 | -3.81% | -21.72% (Thu 2026-06-25) | Tue 2026-07-07 | recovered |
| 29 | Wed 2026-07-08 | 4 | 6 | 132.22 | 133.82 | -1.20% | -4.85% (Fri 2026-07-10) | Tue 2026-07-14 | recovered |
| 30 | Wed 2026-07-22 | 9 | 13 | 124.57 | 132.15 | -5.73% | -6.64% (Thu 2026-07-30) | Tue 2026-08-04 | recovered |
| 31 | Fri 2026-10-30 | 21 | 31 | 184.11 | 186.90 | -1.50% | -21.70% (Fri 2026-11-20) | — | **ONGOING** |

## PLTR — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2020-10-02 → 2026-11-30 (323 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SKHY — 20-month SMA ledger

Sealed month-end history: 2026-07-31 → 2026-11-30 (5 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SKHY — 50-month SMA ledger

Sealed month-end history: 2026-07-31 → 2026-11-30 (5 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|

## SKHY — 50-day SMA (daily bars)

Sealed daily history: 2026-07-10 → 2026-11-30 (100 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2026-10-09 | 36 | 52 | 169.03 | 170.39 | -0.80% | -34.04% (Fri 2026-11-20) | — | **ONGOING** |

## SKHY — 200-week SMA (weekly bars)

Skipped: sealed weekly history 22 weeks < 201 (200w SMA undefined).

## TSM — 20-month SMA ledger

Sealed month-end history: 1997-11-01 → 2026-11-30 (349 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-10-31 | 5 | 149 | 38.10 | 39.07 | -2.49% | -6.57% (Mon 2018-12-31) | Fri 2019-03-29 | recovered |
| 2 | Fri 2019-05-31 | 2 | 61 | 38.35 | 40.45 | -5.20% | -5.20% (Fri 2019-05-31) | Wed 2019-07-31 | recovered |
| 3 | Mon 2022-02-28 | 15 | 457 | 107.01 | 108.86 | -1.70% | -40.73% (Mon 2022-10-31) | Wed 2023-05-31 | recovered |
| 4 | Fri 2023-09-29 | 2 | 62 | 86.90 | 88.85 | -2.19% | -2.19% (Fri 2023-09-29) | Thu 2023-11-30 | recovered |

## TSM — 50-month SMA ledger

Sealed month-end history: 1997-11-01 → 2026-11-30 (349 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-09-30 | 2 | 61 | 68.56 | 76.83 | -10.77% | -20.26% (Mon 2022-10-31) | Wed 2022-11-30 | recovered |
| 2 | Fri 2023-09-29 | 2 | 62 | 86.90 | 88.30 | -1.58% | -3.21% (Tue 2023-10-31) | Thu 2023-11-30 | recovered |

## TSM — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tue 2018-03-27 | 5 | 8 | 43.29 | 43.95 | -1.50% | -3.25% (Mon 2018-04-02) | Wed 2018-04-04 | recovered |
| 2 | Thu 2018-04-05 | 5 | 7 | 43.32 | 43.80 | -1.09% | -3.02% (Fri 2018-04-06) | Thu 2018-04-12 | recovered |
| 3 | Fri 2018-04-13 | 66 | 96 | 42.65 | 43.54 | -2.05% | -11.46% (Wed 2018-04-25) | Wed 2018-07-18 | recovered |
| 4 | Thu 2018-10-04 | 72 | 106 | 42.43 | 42.66 | -0.53% | -13.33% (Wed 2018-10-24) | Fri 2019-01-18 | recovered |
| 5 | Thu 2019-05-16 | 31 | 46 | 41.53 | 41.99 | -1.09% | -10.28% (Tue 2019-05-28) | Mon 2019-07-01 | recovered |
| 6 | Wed 2019-07-03 | 4 | 7 | 40.33 | 40.59 | -0.64% | -2.62% (Mon 2019-07-08) | Wed 2019-07-10 | recovered |
| 7 | Tue 2020-02-18 | 41 | 58 | 56.18 | 57.67 | -2.59% | -20.98% (Thu 2020-03-19) | Thu 2020-04-16 | recovered |
| 8 | Wed 2021-03-03 | 21 | 29 | 122.89 | 123.76 | -0.70% | -13.23% (Wed 2021-03-24) | Thu 2021-04-01 | recovered |
| 9 | Tue 2021-04-06 | 14 | 20 | 122.44 | 124.11 | -1.35% | -6.36% (Tue 2021-04-20) | Mon 2021-04-26 | recovered |
| 10 | Wed 2021-04-28 | 22 | 30 | 119.66 | 120.70 | -0.87% | -7.91% (Wed 2021-05-12) | Fri 2021-05-28 | recovered |
| 11 | Fri 2021-06-18 | 4 | 6 | 115.79 | 116.56 | -0.66% | -1.93% (Mon 2021-06-21) | Thu 2021-06-24 | recovered |
| 12 | Thu 2021-07-22 | 8 | 12 | 116.56 | 116.85 | -0.24% | -3.10% (Tue 2021-07-27) | Tue 2021-08-03 | recovered |
| 13 | Tue 2021-08-10 | 11 | 15 | 116.36 | 117.95 | -1.35% | -7.69% (Fri 2021-08-20) | Wed 2021-08-25 | recovered |
| 14 | Fri 2021-09-17 | 22 | 32 | 117.75 | 117.83 | -0.07% | -6.55% (Mon 2021-10-04) | Tue 2021-10-19 | recovered |
| 15 | Fri 2021-10-22 | 4 | 6 | 114.23 | 115.46 | -1.07% | -1.55% (Mon 2021-10-25) | Thu 2021-10-28 | recovered |
| 16 | Fri 2021-10-29 | 4 | 6 | 113.70 | 115.65 | -1.68% | -1.68% (Fri 2021-10-29) | Thu 2021-11-04 | recovered |
| 17 | Thu 2021-12-16 | 4 | 6 | 116.57 | 117.19 | -0.53% | -2.09% (Mon 2021-12-20) | Wed 2021-12-22 | recovered |
| 18 | Thu 2022-02-17 | 105 | 154 | 119.76 | 123.48 | -3.01% | -18.44% (Mon 2022-03-07) | Thu 2022-07-21 | recovered |
| 19 | Fri 2022-08-26 | 53 | 76 | 84.74 | 85.36 | -0.73% | -21.27% (Tue 2022-10-11) | Thu 2022-11-10 | recovered |
| 20 | Wed 2023-03-15 | 4 | 6 | 86.70 | 89.29 | -2.90% | -2.90% (Wed 2023-03-15) | Tue 2023-03-21 | recovered |
| 21 | Wed 2023-04-05 | 29 | 42 | 90.20 | 91.42 | -1.34% | -8.20% (Tue 2023-04-25) | Wed 2023-05-17 | recovered |
| 22 | Mon 2023-07-31 | 51 | 72 | 99.15 | 100.60 | -1.44% | -9.84% (Tue 2023-09-26) | Wed 2023-10-11 | recovered |
| 23 | Wed 2023-10-25 | 6 | 8 | 87.64 | 90.20 | -2.84% | -4.45% (Fri 2023-10-27) | Thu 2023-11-02 | recovered |
| 24 | Thu 2024-04-18 | 6 | 8 | 132.27 | 136.52 | -3.11% | -6.50% (Fri 2024-04-19) | Fri 2024-04-26 | recovered |
| 25 | Wed 2024-07-24 | 14 | 20 | 159.80 | 167.94 | -4.85% | -12.29% (Mon 2024-08-05) | Tue 2024-08-13 | recovered |
| 26 | Mon 2024-08-26 | 4 | 4 | 169.07 | 170.98 | -1.12% | -1.12% (Mon 2024-08-26) | Fri 2024-08-30 | recovered |
| 27 | Tue 2024-09-03 | 6 | 8 | 160.49 | 170.23 | -5.72% | -7.54% (Fri 2024-09-06) | Wed 2024-09-11 | recovered |
| 28 | Mon 2024-11-25 | 4 | 7 | 185.08 | 188.26 | -1.69% | -4.06% (Wed 2024-11-27) | Mon 2024-12-02 | recovered |
| 29 | Thu 2025-02-13 | 53 | 77 | 201.83 | 204.72 | -1.41% | -23.31% (Tue 2025-04-08) | Thu 2025-05-01 | recovered |
| 30 | Fri 2025-08-29 | 4 | 7 | 230.87 | 234.37 | -1.49% | -2.71% (Tue 2025-09-02) | Fri 2025-09-05 | recovered |
| 31 | Thu 2025-11-13 | 9 | 13 | 282.20 | 284.60 | -0.84% | -4.42% (Fri 2025-11-21) | Wed 2025-11-26 | recovered |
| 32 | Fri 2025-12-12 | 6 | 10 | 292.04 | 293.61 | -0.54% | -5.43% (Wed 2025-12-17) | Mon 2025-12-22 | recovered |
| 33 | Thu 2026-03-12 | 18 | 27 | 336.71 | 344.53 | -2.27% | -9.01% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 34 | Mon 2026-07-13 | 22 | 30 | 421.58 | 424.51 | -0.69% | -11.83% (Wed 2026-07-29) | Wed 2026-08-12 | recovered |
| 35 | Tue 2026-08-18 | 7 | 9 | 413.41 | 424.85 | -2.69% | -3.34% (Mon 2026-08-24) | Thu 2026-08-27 | recovered |
| 36 | Fri 2026-08-28 | 5 | 7 | 417.52 | 423.43 | -1.40% | -1.76% (Tue 2026-09-01) | Fri 2026-09-04 | recovered |
| 37 | Wed 2026-10-14 | 9 | 13 | 430.00 | 434.31 | -0.99% | -5.07% (Thu 2026-10-22) | Tue 2026-10-27 | recovered |
| 38 | Thu 2026-10-29 | 22 | 32 | 431.81 | 435.12 | -0.76% | -24.50% (Fri 2026-11-20) | — | **ONGOING** |

## TSM — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-09-16 | 9 | 63 | 77.89 | 80.03 | -2.67% | -23.39% (Fri 2022-10-28) | Fri 2022-11-18 | recovered |
| 2 | Fri 2023-09-08 | 9 | 63 | 89.64 | 91.68 | -2.22% | -7.37% (Fri 2023-10-27) | Fri 2023-11-10 | recovered |

## TXN — 20-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2022-04-29 | 7 | 215 | 170.25 | 177.38 | -4.02% | -14.42% (Thu 2022-06-30) | Wed 2022-11-30 | recovered |
| 2 | Fri 2022-12-30 | 3 | 91 | 165.22 | 178.15 | -7.26% | -7.26% (Fri 2022-12-30) | Fri 2023-03-31 | recovered |
| 3 | Fri 2023-04-28 | 2 | 63 | 167.20 | 175.06 | -4.49% | -4.49% (Fri 2023-04-28) | Fri 2023-06-30 | recovered |
| 4 | Thu 2023-08-31 | 4 | 120 | 168.06 | 172.13 | -2.37% | -16.32% (Tue 2023-10-31) | Fri 2023-12-29 | recovered |
| 5 | Mon 2025-03-31 | 2 | 60 | 179.70 | 181.83 | -1.17% | -11.78% (Wed 2025-04-30) | Fri 2025-05-30 | recovered |
| 6 | Tue 2025-09-30 | 4 | 122 | 183.73 | 190.10 | -3.35% | -14.93% (Fri 2025-10-31) | Fri 2026-01-30 | recovered |

## TXN — 50-month SMA ledger

Sealed month-end history: 1984-12-01 → 2026-11-30 (249 completed months). Judged on completed months only (live month excluded).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2023-09-29 | 3 | 91 | 159.01 | 160.63 | -1.01% | -11.79% (Tue 2023-10-31) | Fri 2023-12-29 | recovered |
| 2 | Fri 2025-10-31 | 3 | 91 | 161.46 | 179.02 | -9.81% | -9.81% (Fri 2025-10-31) | Fri 2026-01-30 | recovered |

## TXN — 50-day SMA (daily bars)

Sealed daily history: 2016-11-28 → 2026-11-30 (2515 bars). Daily tier from 2018-01-01 (simulation scope; the committed daily ledger uses the 2024-01-01 cutoff).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wed 2018-02-07 | 12 | 19 | 101.98 | 105.92 | -3.72% | -7.78% (Thu 2018-02-08) | Mon 2018-02-26 | recovered |
| 2 | Wed 2018-03-21 | 18 | 27 | 108.64 | 108.87 | -0.21% | -6.65% (Fri 2018-03-23) | Tue 2018-04-17 | recovered |
| 3 | Thu 2018-04-19 | 13 | 19 | 101.29 | 105.15 | -3.67% | -6.68% (Mon 2018-04-23) | Tue 2018-05-08 | recovered |
| 4 | Fri 2018-07-27 | 7 | 11 | 112.60 | 113.13 | -0.47% | -1.97% (Mon 2018-07-30) | Tue 2018-08-07 | recovered |
| 5 | Fri 2018-08-10 | 10 | 14 | 110.09 | 113.48 | -2.99% | -3.22% (Mon 2018-08-20) | Fri 2018-08-24 | recovered |
| 6 | Wed 2018-09-05 | 61 | 86 | 111.13 | 112.49 | -1.21% | -14.58% (Mon 2018-10-29) | Fri 2018-11-30 | recovered |
| 7 | Tue 2018-12-04 | 23 | 36 | 96.11 | 98.83 | -2.75% | -8.26% (Mon 2018-12-24) | Wed 2019-01-09 | recovered |
| 8 | Mon 2019-05-13 | 19 | 28 | 107.11 | 111.85 | -4.23% | -7.73% (Tue 2019-05-28) | Mon 2019-06-10 | recovered |
| 9 | Wed 2019-06-12 | 6 | 8 | 110.34 | 111.90 | -1.40% | -4.44% (Mon 2019-06-17) | Thu 2019-06-20 | recovered |
| 10 | Wed 2019-10-23 | 34 | 49 | 118.95 | 126.63 | -6.06% | -6.75% (Wed 2019-10-30) | Wed 2019-12-11 | recovered |
| 11 | Fri 2020-02-21 | 39 | 56 | 128.52 | 128.80 | -0.21% | -24.51% (Mon 2020-03-16) | Fri 2020-04-17 | recovered |
| 12 | Thu 2021-03-04 | 5 | 7 | 163.25 | 170.56 | -4.29% | -5.01% (Mon 2021-03-08) | Thu 2021-03-11 | recovered |
| 13 | Fri 2021-04-30 | 4 | 6 | 180.51 | 181.81 | -0.72% | -1.66% (Mon 2021-05-03) | Thu 2021-05-06 | recovered |
| 14 | Wed 2021-05-12 | 6 | 8 | 176.60 | 182.90 | -3.44% | -3.44% (Wed 2021-05-12) | Thu 2021-05-20 | recovered |
| 15 | Tue 2021-08-17 | 8 | 10 | 186.32 | 189.04 | -1.44% | -2.74% (Wed 2021-08-18) | Fri 2021-08-27 | recovered |
| 16 | Wed 2021-10-27 | 7 | 9 | 187.10 | 192.81 | -2.96% | -2.96% (Wed 2021-10-27) | Fri 2021-11-05 | recovered |
| 17 | Mon 2021-11-08 | 8 | 10 | 192.36 | 193.25 | -0.46% | -3.18% (Wed 2021-11-10) | Thu 2021-11-18 | recovered |
| 18 | Thu 2021-12-16 | 32 | 48 | 188.24 | 192.63 | -2.28% | -8.38% (Thu 2022-01-20) | Wed 2022-02-02 | recovered |
| 19 | Thu 2022-02-03 | 28 | 41 | 175.59 | 186.87 | -6.03% | -11.56% (Mon 2022-02-14) | Wed 2022-03-16 | recovered |
| 20 | Fri 2022-04-22 | 4 | 6 | 173.31 | 174.30 | -0.57% | -3.44% (Tue 2022-04-26) | Thu 2022-04-28 | recovered |
| 21 | Thu 2022-05-05 | 16 | 22 | 170.28 | 175.40 | -2.92% | -5.98% (Wed 2022-05-11) | Fri 2022-05-27 | recovered |
| 22 | Fri 2022-06-03 | 30 | 46 | 172.33 | 174.60 | -1.30% | -11.46% (Fri 2022-06-17) | Tue 2022-07-19 | recovered |
| 23 | Tue 2022-08-30 | 7 | 10 | 166.74 | 167.14 | -0.24% | -2.93% (Tue 2022-09-06) | Fri 2022-09-09 | recovered |
| 24 | Tue 2022-09-13 | 35 | 49 | 162.65 | 169.49 | -4.04% | -11.51% (Fri 2022-10-14) | Tue 2022-11-01 | recovered |
| 25 | Thu 2022-12-22 | 9 | 15 | 164.70 | 168.10 | -2.02% | -4.52% (Wed 2022-12-28) | Fri 2023-01-06 | recovered |
| 26 | Tue 2023-02-21 | 7 | 9 | 170.76 | 173.82 | -1.76% | -2.50% (Fri 2023-02-24) | Thu 2023-03-02 | recovered |
| 27 | Mon 2023-04-24 | 24 | 32 | 175.90 | 176.58 | -0.38% | -7.52% (Thu 2023-05-11) | Fri 2023-05-26 | recovered |
| 28 | Wed 2023-08-02 | 76 | 107 | 172.44 | 176.26 | -2.17% | -11.82% (Mon 2023-10-30) | Fri 2023-11-17 | recovered |
| 29 | Tue 2024-01-30 | 16 | 23 | 162.05 | 163.17 | -0.69% | -4.59% (Tue 2024-02-13) | Thu 2024-02-22 | recovered |
| 30 | Fri 2024-02-23 | 4 | 6 | 163.69 | 165.08 | -0.84% | -1.28% (Wed 2024-02-28) | Thu 2024-02-29 | recovered |
| 31 | Fri 2024-04-12 | 8 | 12 | 166.33 | 167.30 | -0.58% | -4.87% (Fri 2024-04-19) | Wed 2024-04-24 | recovered |
| 32 | Thu 2024-08-01 | 8 | 12 | 193.33 | 198.17 | -2.44% | -8.26% (Mon 2024-08-05) | Tue 2024-08-13 | recovered |
| 33 | Tue 2024-10-15 | 7 | 9 | 199.84 | 202.19 | -1.16% | -4.43% (Tue 2024-10-22) | Thu 2024-10-24 | recovered |
| 34 | Tue 2024-11-19 | 37 | 57 | 201.07 | 204.54 | -1.70% | -8.19% (Thu 2024-12-19) | Wed 2025-01-15 | recovered |
| 35 | Fri 2025-01-24 | 17 | 26 | 185.52 | 194.95 | -4.84% | -6.79% (Tue 2025-01-28) | Wed 2025-02-19 | recovered |
| 36 | Mon 2025-03-10 | 43 | 60 | 186.49 | 189.77 | -1.73% | -20.07% (Tue 2025-04-08) | Fri 2025-05-09 | recovered |
| 37 | Wed 2025-07-23 | 20 | 28 | 186.25 | 199.91 | -6.83% | -9.41% (Fri 2025-08-01) | Wed 2025-08-20 | recovered |
| 38 | Tue 2025-09-02 | 64 | 91 | 199.81 | 201.54 | -0.86% | -12.72% (Wed 2025-10-29) | Tue 2025-12-02 | recovered |
| 39 | Thu 2026-03-05 | 23 | 34 | 197.98 | 202.38 | -2.18% | -9.37% (Mon 2026-03-30) | Wed 2026-04-08 | recovered |
| 40 | Thu 2026-07-16 | 48 | 69 | 291.22 | 301.27 | -3.34% | -10.52% (Mon 2026-08-24) | Wed 2026-09-23 | recovered |
| 41 | Tue 2026-11-24 | 4 | 6 | 258.44 | 286.84 | -9.90% | -9.90% (Tue 2026-11-24) | — | **ONGOING** |

## TXN — 200-week SMA (weekly bars)

Week-ends derived from sealed daily (last trading day per ISO week): 2016-12-02 → 2026-11-30 (523 weeks).

| # | Slid below | Bars | Span (d) | Close | SMA | Gap | Deepest | Recovered | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fri 2023-09-15 | 13 | 91 | 162.62 | 163.39 | -0.47% | -12.88% (Fri 2023-10-27) | Fri 2023-12-15 | recovered |

## Grand totals (2018-01-01 → date, after de-noise)

| Tier | Verified episodes | Ongoing |
|---|---|---|
| 20-month SMA (monthly bars) | 82 | 2 |
| 50-month SMA (monthly bars) | 18 | 1 |
| 50-day SMA (daily bars) | 1036 | 23 |
| 200-week SMA (weekly bars) | 14 | 1 |

Reconciliation with the committed ledgers (exact, row by row): 20m: stocks 59 + ETF 23 = 82 = this simulation's 20m total — exact. 50m stocks: 14 = 14 — exact. 50m ETFs: ledger 5 vs simulation 4 — the single divergence is RSP Tue 2020-03-31 (gap −13.04%): the engine computes on raw Yahoo monthly bars stamped at month START (2020-03-01 → 2020-05-01 = 61 days ≥ 60, verified), while this simulation uses the sealed real close dates (2020-03-31 → 2020-05-29 = 59 days < 60, noise). This is a date-stamp convention divergence, not a data error; it is flagged for human review. 200w: ledger 21 vs simulation 14 — exact: the sealed daily begins 2016-11-28, so the simulation's 200-week SMA is defined only from Fri 2020-09-25 (the verifier's availability boundary); the 7 ledger rows before it (XLP 1, RSP 1, XLI 1, CSCO 1, IBM 3) are outside the simulation's sealed reach and are counted-not-judged there. Every row the simulation CAN reach reconciles: CSCO 3+1, IBM 1+3, MU 3, TSM 2, XLV/AMD/CRWD/ORCL/TXN 1 each.

