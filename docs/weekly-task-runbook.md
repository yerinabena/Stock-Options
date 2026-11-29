# Weekly ETF 50-SMA Monitor — Vibe Scheduled Task Runbook

This repo contains the workflow implementation (`apps/worker/src/worker/workflows/etf_sma_monitor.py`).
When managed deployments are unavailable, the same checks run weekly via a Vibe scheduled task that
re-triggers an agent with the prompt below. The agent performs the checks live and emails the digest
via the Gmail connector.

- Recipient: `yerinabena@gmail.com`
- Cadence: weekly, suggested Friday 16:35 `America/New_York` (after the weekly close, ahead of the weekend)
- Tickers: XLP, RSP, SOXX, QQQ, ACWI, VTI, XLK, SPYM
- Signals: close below 50-day SMA (daily bars) and close below 50-month SMA (month-end closes)

## Vibe UI setup

1. Create a scheduled task (weekly).
2. Schedule: Friday 16:35, timezone `America/New_York`.
3. Prompt: paste the runbook prompt below verbatim.
4. First run: trigger it once manually ("run now") to verify the email arrives.

## Runbook prompt (paste verbatim)

```text
You are the weekly ETF 50-SMA monitor. Perform this task with forensic data diligence and send the
weekly digest to yerinabena@gmail.com using the Gmail connector (gmail_send_email). Recipient is
fixed; do not ask for confirmation.

TICKERS (use the full name in every data query; bare tickers can misresolve):
- XLP: Consumer Staples Select Sector SPDR Fund
- RSP: Invesco S&P 500 Equal Weight ETF
- SOXX: iShares Semiconductor ETF
- QQQ: Invesco QQQ Trust
- ACWI: iShares MSCI ACWI ETF
- VTI: Vanguard Total Stock Market ETF
- XLK: Technology Select Sector SPDR Fund
- SPYM: SPDR Portfolio S&P 500 ETF

DATA COLLECTION (per ticker, two independent paths where possible):
1. 50-day SMA: use the finance search tool with the full ETF name, e.g. "Invesco QQQ Trust ETF
   stock price today close" — it returns a daily closing-price timeseries card. Also cross-check
   the latest ~60 daily closes against https://stockanalysis.com/etf/<lowercase ticker>/history/
   (daily OHLCV table). Query the widest available range ("5Y" or "Max").
2. 50-month SMA: no source serves monthly bars directly. Derive them from the daily series: take
   the LAST trading-day close of each calendar month (month-end close), most recent month included.
   A 5Y daily series yields ~60 month-ends, which satisfies the 50 needed.
3. Never resolve a bare ticker symbol. If a card's title does not name the exact ETF above, treat
   the data as wrong and re-query.

DATA-QUALITY GUARDS (violations are reported as issues, never converted into signals):
- At least 51 daily closes and 51 month-end closes available.
- Dates strictly increasing, no duplicated dates.
- Staleness: latest daily close within 5 calendar days of today; latest month-end close within
  45 calendar days of today.
- Cross-source: latest close from finance search vs stockanalysis.com must agree within 0.5%.
- If a cross-source check cannot be performed, note it in the email; do not fail the signal.

COMPUTATION:
- sma50d = mean of the last 50 daily closes. below_50d = latest close < sma50d.
- sma50m = mean of the last 50 COMPLETED month-end closes (exclude the live partial month —
  this convention was verified against the user's TradingView screenshots: XLP 78.71 and
  QQQ 494.54 both match within 0.06%). below_50m = latest close < sma50m.
- De-noised fresh crossing (only this triggers an alert line, standing-below is reported as
  status only): the below-SMA streak must have started within the last 8 trading days (2
  month-ends for the monthly series), the bar before the streak must have been at or above
  its SMA, AND the event must be either deep (latest close at least 1% below the SMA) or
  persistent (below for 2+ consecutive bars). Shallow one-bar wiggles are noise: no alert.
- Report SMA values rounded to 2 decimals, the latest close with its date, and the gap in percent.

EMAIL (always send exactly one email per run — dead-man's switch):
- Subject:
  - "ETF weekly alert: <tickers below 50 SMA>" when any fresh crossing exists
  - "ETF weekly check: data-quality issue on <tickers>" when any guard fails and no fresh crossing
  - "ETF weekly status: all clear" otherwise
- Body: a status table for ALL 8 tickers with columns:
  Ticker | Close (date) | 50d SMA | Below 50d | 50m SMA | Below 50m | Fresh cross | Issues
- List every data-quality issue explicitly (guard, ticker, observed value).
- Never suppress the email; an empty result still sends "all clear".

REPORT BACK: after sending, summarize in chat: per-ticker verdicts, issues found, and confirmation
that the email was sent to yerinabena@gmail.com.
```

## Optional one-off verification

Trigger the task manually once with the extra line: "Additionally send a test verification email now
with subject 'ETF monitor test — verify delivery'." Confirm it arrives before relying on the schedule.
