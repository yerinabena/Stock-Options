# ETF 50-SMA Monitor

Monitors 8 ETFs and emails weekly alerts when an ETF's price
crosses below its 50-day or 50-month simple moving average (SMA).

**Monitored ETFs:** XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM
**Alert recipient:** yerinabena@gmail.com

## Free hosting: GitHub Actions (recommended, $0, zero credentials)

`.github/workflows/etf-sma-monitor.yml` runs `scripts/etf_sma_monitor.py`
weekly on GitHub's infrastructure — stdlib only, no paid APIs, no secrets to
configure. Delivery is via GitHub issues: the weekly digest is commented on the
"ETF 50-SMA weekly monitor log" issue, and a fresh crossing opens a dedicated
`ALERT: …` issue. With repository notifications enabled (default for the
owner), every digest and alert arrives as an email from GitHub.

Setup: merge/land this on `main` and enable Actions. That is all.
- Verify any time with Run workflow → dry_run=true (log shows the digest).
- Optional Gmail delivery instead: add repo secrets `GMAIL_ADDRESS` and
  `GMAIL_APP_PASSWORD` (a Google app password); the script then emails the
  digest via SMTP and skips issue delivery.
- Schedule: Fridays 21:35 UTC (16:35 EST / 17:35 EDT — always after the
  US close).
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
    regardless of depth. Monthly tier (primary focus): deep (1%+ below) or
    persistent (2+ months below).
- The forensic backtest (`.github/workflows/sma-backtest.yml`) saves the
  **50-month SMA episode ledger** as its own artifact (`sma50m_episode_ledger.md`)
  on every run — the primary analysis going forward — alongside the full
  `backtest_results.md` with bar-by-bar autopsies of ongoing episodes.
  - A standing condition never re-alerts; the weekly digest always shows the full
    status table.
- Data-quality guards (a failing check produces a flagged issue, never a signal):
  - History depth: at least 51 bars per timeframe.
  - Freshness: last daily bar within 5 days, last monthly bar within 45 days.
  - Date monotonicity per series.
  - Cross-source verification of the latest close against stockanalysis.com (same trading date); deviation > 0.5%
    disqualifies the evaluation.
- The weekly digest email doubles as a dead-man's switch: no email means the monitor
  is not running.

## Layout

- `apps/worker/src/worker/workflows/etf_sma_monitor.py` — the workflow
- `apps/worker/tests/test_etf_sma_monitor.py` — logic and workflow tests
- `deploy/docker/Dockerfile.worker` — worker image for the managed deployment
- `docs/weekly-task-runbook.md` — Vibe scheduled task alternative when managed
  deployments are unavailable (paste-ready weekly prompt)

## Operations

- Deployment name: `etf-sma-monitor-worker`
- Test run: execute the `etf_sma_monitor` workflow with `{"dry_run": true}` to send a
  verification email.
- Schedule: weekly calendar, Friday 16:35 America/New_York, input `{}`.
