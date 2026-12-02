"""Seal the validated month-end closes into the drift-guard baseline.

Builds, for every monitored ticker (10 ETFs + 18 stocks), the two series the
ledgers are derived from and seals them append-only into
data/baseline/month_end_closes.json:

  month_end    — the authoritative month-end close series (daily-derived where
                 daily coverage exists, Yahoo monthly bars before that) used by
                 both 20-month ledgers and the joint-recovery anchor.
  yahoo_monthly — the raw Yahoo monthly bars used by the 50-month ETF ledger.

Default behaviour is append-only: existing sealed values are immutable; a
differing live value aborts with a DRIFT ALARM unless --reseal is passed
explicitly (every reseal is recorded in the snapshot metadata).
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from backtest_20sma import STOCKS, build_monthly_series
from backtest_50sma import fetch_stockanalysis_closes
from datetime import date, datetime, timedelta, timezone
from drift_guard import (
    collapse_month_map,
    collapse_month_pairs,
    completed_months,
    closed_period_bars,
    drift_alarms,
    load,
    new_bars,
    seal_series,
)
from etf_sma_monitor import ETF_TICKERS, fetch_yahoo_closes


def build(ticker: str) -> tuple[list, list, list, list[str]]:
    daily = fetch_yahoo_closes(ticker, "1d", "10y")
    monthly = fetch_yahoo_closes(ticker, "1mo", "max")
    series, autopsy = build_monthly_series(daily, monthly)
    daily_done = [(d, c) for d, c in daily if d < datetime.now(timezone.utc).date().replace(day=1)]
    return completed_months(series), monthly, daily_done, autopsy


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reseal", action="store_true", help="override immutable sealed values")
    args = parser.parse_args()

    all_tickers = list(ETF_TICKERS) + [s for s in STOCKS if s not in ETF_TICKERS]
    sealed = load()
    abort = False
    for ticker in all_tickers:
        try:
            series, monthly, daily_done, autopsy = build(ticker)
        except Exception as error:
            print(f"{ticker}: FETCH FAILED ({error}) — nothing sealed for it")
            abort = True
            continue
        refs, _ = fetch_stockanalysis_closes(ticker, datetime.now(timezone.utc).date() - timedelta(days=365 * 12))
        covered = sum(1 for d, _ in series if d in refs)
        daily_start = daily_done[0][0] if daily_done else None
        for kind, source, window_start in (
            ("month_end", series, daily_start),
            # Yahoo's monthly feed can carry a stale duplicate bar for a just-
            # completed month (e.g. a mid-month 2026-11-01 stamp next to the final
            # 2026-11-30 bar). Collapse to one bar per month (latest wins) so the
            # seal and the drift check only ever see the final bar for a month.
            ("yahoo_monthly", closed_period_bars(monthly), None),
            ("daily", daily_done, daily_start),
        ):
            sealed_map = sealed.get(kind, {}).get(ticker, {})
            if kind == "yahoo_monthly":
                sealed_map = collapse_month_map(sealed_map)
            stamp_notes: list[str] = []
            alarms = drift_alarms(
                ticker,
                source,
                sealed_map,
                window_start=window_start,
                by_month=(kind == "yahoo_monthly"),
                notes=stamp_notes,
            )
            for note in stamp_notes:
                print(f"STAMP NOTE (Yahoo reshuffle, not drift): {note}")
            if alarms:
                for alarm in alarms:
                    print(f"DRIFT ALARM: {alarm}")
                abort = True
            added = new_bars(source, sealed_map)
            notes = seal_series(kind, ticker, source, reseal=args.reseal)
            for note in notes:
                print(f"seal: {note}")
            print(
                f"{kind}/{ticker}: {len(source)} bars, {len(added)} new, "
                f"{covered}/{len(series)} cross-checked vs stockanalysis"
            )
        if autopsy:
            for line in autopsy:
                print(f"autopsy: {ticker}: {line}")
    if abort:
        print("DRIFT ALARMS ABOVE — investigate before trusting any ledger; new bars were appended, existing sealed values untouched")
        return 1
    print("seal complete (append-only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
