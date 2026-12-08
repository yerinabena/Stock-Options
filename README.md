# ETF & Stocks SMA Monitor

Monitors 10 ETFs and 32 stocks daily. ETFs alert when the price crosses below
its 50-day or 50-month SMA. Stocks are additionally evaluated against the pass
rule (price ABOVE the 20m/50m/200m completed-month SMAs and the last 2
completed monthly bars green) and alert on fresh 20-month SMA crossings.

Stocks also run a standalone double-bottom engine (T1 trough above the 50m SMA
-> +10% bounce -> retest <= 1.03x T1 after 15+ trading days -> T2 >= 95% of T1
-> lower-low invalidation -> confirmation rally within 120 trading days) with a
live W4/W5 watch (F6 floor violation = STAND DOWN; break below T1 = EXIT),
plus a 200x2w secular-line state report (SMA-200 of 10-trading-day buckets,
~7.9 years).

**Monitored ETFs:** XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM, XLV, XLI
**Monitored stocks (32):** AAPL, ALAB, AMAT, AMD, ANET, AVGO, BSY, CDNS, CHYM, CRWD, CSCO, DDOG, DELL, ENTG, FTNT, GLW, IBM, IOT, LRCX, LSCC, MDB, MSFT, MU, NVDA, OKTA, ORCL, PANW, PLTR, SKHY, TSM, TWLO, TXN
**Alert recipient:** yerinabena@gmail.com

## Free hosting: GitHub Actions (recommended, $0, zero credentials)

`.github/workflows/etf-sma-monitor.yml` runs `scripts/etf_sma_monitor.py`
daily on GitHub's infrastructure — stdlib only, no paid APIs, no secrets to
configure. Delivery is via GitHub issues: the digest is commented on the
"ETF 50-SMA weekly monitor log" issue, and a fresh crossing or episode recovery
opens a dedicated `ALERT: …` issue. With repository notifications enabled (default for the
owner), every digest and alert arrives as an email from GitHub.

Setup: merge/land this on `main` and enable Actions. That is all.
- Verify any time with Run workflow → dry_run=true (log shows the digest).
- Optional Gmail delivery instead: add repo secrets `GMAIL_ADDRESS` and
  `GMAIL_APP_PASSWORD` (a Google app password); the script then emails the
  digest via SMTP and skips issue delivery.
- Schedule: daily 21:35 UTC (16:35 EST / 17:35 EDT — always after the US
  close). Monday–Thursday runs stay silent unless there is fresh news (a
  crossing, an episode recovery, or a double-bottom watch transition); Friday
  delivers the full ledger package — 12 reports including the double-bottom
  report and the 200x2w secular-line state — to the tracking issue, plus an
  email when the Gmail secrets are configured. Friday 20:15 UTC refreshes the
  committed ledgers.
- Note: GitHub disables scheduled workflows after ~60 days of repo
  inactivity; any commit or re-enabling in the Actions tab restores it.
- The same script runs anywhere: `python scripts/etf_sma_monitor.py`.

## Mistral Workflow alternative

- Runs weekly (Friday after the US close, America/New_York) as a scheduled execution on
  a managed Mistral deployment.
- Fetches daily and monthly OHLCV history per ticker from Yahoo Finance's chart API
  (`query1`/`query2`), computes the 50-period SMA on each timeframe itself.
- Signals:
  - **De-noised fresh crossing** — the below-SMA streak began within the last 8
    trading days (2 month-ends for the 50-month SMA) and the bar before the
    streak was at or above its SMA. Daily tier: the episode must have lasted 4+
    trading bars below AND span 4+ calendar days; shorter episodes are noise
    regardless of depth. Monthly tier (primary focus), also applied to weekly
    bars: deep (1%+ below) or persistent (2+ months below), AND a calendar span
    of 60+ days — episodes with a span under 60 days are noise and are excluded
    entirely (never rendered, never counted toward recovery anchors).
- The forensic backtest (`.github/workflows/sma-backtest.yml`) saves the
  **50-month SMA episode ledger** as its own artifact (`sma50m_episode_ledger.md`)
  on every run — the primary analysis going forward — alongside the full
  `backtest_results.md` with bar-by-bar autopsies of ongoing episodes.
- The weekly-timeframe ledger (`scripts/backtest_200w.py`) saves the
  **200-week SMA episode ledger — passing tickers only** (`sma200w_episode_ledger.md`)
  plus the full report (`backtest_200w_results.md`). Week-end closes are derived
  from genuine daily bars (1d/20y — Yahoo's range=max is a silent downsampler and
  is refused, fail-closed); weekly de-noise rule: depth <= -1% OR 2+ weekly bars
  below, AND a calendar span of 60+ days (shorter spans are noise, excluded
  entirely).
  - A standing condition never re-alerts; the weekly digest always shows the full
    status table.
- Data-quality guards (a failing check produces a flagged issue, never a signal):
  - History depth: at least 51 bars per timeframe.
  - Freshness: last daily bar within 5 days, last monthly bar within 45 days.
  - Date monotonicity per series.
  - Cross-source verification of the latest close against stockanalysis.com (same trading date); deviation > 0.5%
    disqualifies the evaluation.
- The Friday report email doubles as a dead-man's switch: no email means the monitor
  is not running.

## Drift guard (sealed baseline)

All ledgers and the weekly monitor are protected against silent data drift by a
sealed, append-only baseline (`data/baseline/month_end_closes.json`): every run
re-verifies every fetched bar against the sealed values, a change or coverage
loss is a fail-closed DRIFT ALARM (results flagged invalid, signals suppressed,
non-zero exit), and sealed values can only be changed by an explicit
`python scripts/seal_baseline.py --reseal`, which is recorded in an audit
trail. See `docs/drift-guard.md`.

## Layout

- `apps/worker/src/worker/workflows/etf_sma_monitor.py` — the workflow
- `apps/worker/tests/test_etf_sma_monitor.py` — logic and workflow tests
- `deploy/docker/Dockerfile.worker` — worker image for the managed deployment
- `scripts/sma_common.py` — canonical shared module (fetchers, SMA math, ticker
  universe, month-end series builder, rising check, pass rule); one copy, no drift
- `scripts/drift_guard.py` + `data/baseline/month_end_closes.json` — sealed anti-drift baseline
- `scripts/seal_baseline.py` — append-only seal step (CI runs it before backtests)
- `scripts/sma200x2w_report.py` — 200x2w (7.9y) secular-line state report (Friday tier)
- `scripts/selftest_gates.py` — offline gate selftests (pass rule, de-noise,
  drift guard negative tests); wired into both GitHub Actions workflows
- `docs/weekly-task-runbook.md` — Vibe scheduled task alternative when managed
  deployments are unavailable (paste-ready weekly prompt)

## Operations

- Deployment name: `etf-sma-monitor-worker`
- Test run: execute the `etf_sma_monitor` workflow with `{"dry_run": true}` to send a
  verification email.
- Schedule: weekly calendar, Friday 16:35 America/New_York, input `{}`.
