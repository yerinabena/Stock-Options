"""5-year backtest: when did each ETF cross below its 50-day / 50-month SMA?

Fetches exact Yahoo daily (5y) and monthly (15y) bars, computes the SMA series,
and reports every downside crossing (close falls below the SMA after being at
or above it on the prior bar) plus how long the ETF stayed below.
Writes backtest_results.md.
"""

from __future__ import annotations

import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(__file__))
from etf_sma_monitor import ETF_TICKERS, TICKER_NAMES, fetch_yahoo_closes

WINDOW = 50


def sma_series(closes: list[float], window: int = WINDOW) -> list[float | None]:
    out: list[float | None] = [None] * len(closes)
    running = 0.0
    for i, close in enumerate(closes):
        running += close
        if i >= window:
            running -= closes[i - window]
        if i >= window - 1:
            out[i] = running / window
    return out


def crossings(dates, closes, cutoff: date):
    smas = sma_series(closes)
    events = []
    below_since = None
    for i in range(1, len(closes)):
        if smas[i] is None or smas[i - 1] is None:
            continue
        below_now = closes[i] < smas[i]
        below_prev = closes[i - 1] < smas[i - 1]
        if below_now and not below_prev:
            below_since = i
            events.append({"date": dates[i], "close": closes[i], "sma": smas[i], "below_days": None})
        elif not below_now and below_prev and events and events[-1]["below_days"] is None:
            events[-1]["below_days"] = i - below_since
    return [e for e in events if e["date"] >= cutoff]


def main() -> int:
    today = date.today()
    cutoff = today - timedelta(days=5 * 365)
    lines = [
        "# 5-Year 50-SMA Crossing Backtest",
        "",
        f"Window: {cutoff.isoformat()} to {today.isoformat()}. "
        "Crossing = close falls below its 50 SMA after being at or above it the prior bar "
        "(the monitor's fresh-crossing alert rule). Data: Yahoo daily (5y) and monthly (15y) bars.",
        "",
    ]
    daily_totals = []
    for ticker in ETF_TICKERS:
        lines.append(f"## {ticker} — {TICKER_NAMES[ticker]}")
        lines.append("")
        try:
            daily = fetch_yahoo_closes(ticker, "1d", "5y")
            monthly = fetch_yahoo_closes(ticker, "1mo", "15y")
        except Exception as error:
            lines.append(f"FETCH FAILED: {error}")
            lines.append("")
            continue
        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        m_dates = [d for d, _ in monthly]
        m_closes = [c for _, c in monthly]

        daily_events = crossings(d_dates, d_closes, cutoff)
        monthly_events = crossings(m_dates, m_closes, cutoff)
        daily_totals.append((ticker, len(daily_events), len(monthly_events)))

        lines.append(f"### 50-day SMA crossings: {len(daily_events)} events")
        lines.append("")
        lines.append("Date | Close | 50d SMA | Gap | Days below")
        lines.append("--- | --- | --- | --- | ---")
        for e in daily_events:
            gap = (e["close"] - e["sma"]) / e["sma"]
            below = e["below_days"] if e["below_days"] is not None else "ongoing"
            lines.append(
                f"{e['date'].isoformat()} | {e['close']:.2f} | {e['sma']:.2f} | {gap:+.2%} | {below}"
            )
        lines.append("")
        lines.append(f"### 50-month SMA crossings: {len(monthly_events)} events")
        lines.append("")
        if monthly_events:
            lines.append("Month-end date | Close | 50m SMA | Gap | Months below")
            lines.append("--- | --- | --- | --- | ---")
            for e in monthly_events:
                gap = (e["close"] - e["sma"]) / e["sma"]
                below = e["below_days"] if e["below_days"] is not None else "ongoing"
                lines.append(
                    f"{e['date'].isoformat()} | {e['close']:.2f} | {e['sma']:.2f} | {gap:+.2%} | {below}"
                )
        else:
            lines.append("None in the window.")
        lines.append("")

    lines.append("## Summary")
    lines.append("")
    lines.append("Ticker | 50d crossings (5y) | 50m crossings (5y)")
    lines.append("--- | --- | ---")
    for ticker, nd, nm in daily_totals:
        lines.append(f"{ticker} | {nd} | {nm}")
    lines.append("")
    with open("backtest_results.md", "w") as handle:
        handle.write("\n".join(lines))
    print("wrote backtest_results.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
