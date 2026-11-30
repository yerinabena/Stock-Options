# Drift guard — sealed baseline (permanent anti-drift mechanism)

## The drift channel (forensic finding)

The external cross-source (stockanalysis.com) silently shrank from multi-year
history to ~1 year of coverage. That left 261 ledger rows marked
"no cross-source bar" — verified once, unverifiable on later runs — so any
value mutation on the primary source (Yahoo) would have passed undetected.
That silent verification loss *was* the drift.

## The mechanism (fail-closed, append-only)

1. **Seal.** `scripts/seal_baseline.py` seals, for all 28 monitored tickers,
   the validated series into `data/baseline/month_end_closes.json`:
   - `month_end` — authoritative month-end closes (daily-derived where daily
     coverage exists, Yahoo monthly bars before that);
   - `yahoo_monthly` — the raw Yahoo monthly bars used by the 50-month ledger;
   - `daily` — the Yahoo 10y daily closes.
   Only **completed months** are sealed; the live (partial) month is excluded
   because its close changes daily. Drift checks in the seal step are
   window-aware (same convention as the backtests): sealed bars older than the
   start of the fetched window are not coverage-loss alarms, value changes
   still are.
2. **Verify every run.** Each backtest and the weekly monitor compare every
   fetched bar against the sealed baseline. A value change beyond 0.1% (and
   more than half a cent, to exclude float noise on tiny adjusted prices) or
   a missing sealed bar in a full-history series is a **DRIFT ALARM**: the
   report is flagged "results are NOT validated" and the run exits non-zero.
3. **Immutability.** Sealed values cannot be rewritten: the seal step is
   append-only and refuses to change an existing value unless `--reseal` is
   passed explicitly. Every reseal is recorded in the snapshot metadata
   (`meta.reseals`) — a legitimate split/dividend-adjustment event is therefore
   a visible, auditable decision, never a silent rewrite.
4. **Verification fallback.** Where the external cross-source has no bar, the
   sealed value is the verification reference, tagged `(sealed)`. No row ever
   silently loses its verification again.

## Wiring

- `scripts/etf_sma_monitor.py` (weekly alert): drift alarms are data-quality
  issues → signal suppressed (fail-closed). CI: `.github/workflows/etf-sma-monitor.yml`.
- `scripts/backtest_50sma.py`, `scripts/backtest_20sma.py`,
  `scripts/backtest_20sma_etf.py`: drift alarms flag the whole report invalid
  and exit non-zero; the CI workflow (`sma-backtest.yml`) seals new bars
  (append-only) before running the backtests and commits the updated baseline.
- `scripts/drift_guard.py --selftest`-style negative tests: tamper → alarm,
  missing → alarm, clean → no alarm, append-only refusal, reseal audit trail.

## Validated

- Two consecutive runs produce byte-identical reports (determinism).
- All previously unverified rows (70 in the stocks 20m ledger, 40 in the ETF
  20m ledger, 151 in the 50m ledger incl. daily tier) now carry
  `ref … OK (sealed)` — zero "no cross-source bar", zero mismatches.
- Example (the row the user flagged): IBM 2019-10-31 close 127.85 is now
  `ref 127.85 OK (sealed)` — sealed from the Yahoo daily series, immutable.
