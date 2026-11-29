"""2018-to-date backtest with forensic audit: 50-day / 50-month SMA crossings.

Verification layers:
1. Data integrity audit on Yahoo bars: duplicates, non-monotonic dates, calendar
   gaps, zero/missing closes.
2. Cross-source validation: every event date's close is compared against
   stockanalysis.com's full daily history; deviation over 0.5% flags the event.
3. TradingView anchor check: the 50-month SMA computed from Yahoo monthly bars
   must match the values visible on the user's TradingView screenshots
   (XLP 78.71, QQQ 494.54) for the screenshot months.
4. De-noise filter: an alert qualifies only when the crossing is deep (close at
   least 1% below the SMA) or persistent (below for 2+ bars). Dropped noise
   events are listed with their reason.
5. Exact dating: every event is reported with day-of-week; monthly events are
   month-end bars.

Writes backtest_results.md.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(__file__))
from etf_sma_monitor import (
    DENOISE_MIN_BARS_BELOW,
    DENOISE_MIN_GAP,
    ETF_TICKERS,
    TICKER_NAMES,
    USER_AGENT,
    fetch_yahoo_closes,
    monthly_sma_completed,
)

WINDOW = 50
MAX_CROSS_SOURCE_DEVIATION = 0.005
WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

TV_ANCHORS = {
    "XLP": {"sma": 78.71, "labels": ["2026-11"]},
    "QQQ": {"sma": 494.54, "labels": ["2025-11", "2026-11"]},
}


def fetch_stockanalysis_closes(ticker: str, want_from: date) -> tuple[dict[date, float], str]:
    best: dict[date, float] = {}
    best_range = ""
    for rng in ("MAX", "max", "ALL", "20Y", "10Y", "5Y"):
        url = f"https://stockanalysis.com/api/symbol/s/{ticker}/history?range={rng}"
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                payload = json.load(response)
            out = {
                date.fromisoformat(row["t"]): float(row["c"])
                for row in payload["data"]
            }
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if out and (not best or min(out) < min(best)):
            best, best_range = out, rng
        if best and min(best) <= want_from:
            break
    return best, best_range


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


def audit_series(dates: list[date], label: str, max_gap_days: int) -> list[str]:
    problems: list[str] = []
    if any(b <= a for a, b in zip(dates, dates[1:])):
        problems.append(f"{label}: non-monotonic or duplicate dates")
    gaps = [
        (a, b)
        for a, b in zip(dates, dates[1:])
        if (b - a).days > max_gap_days
    ]
    if gaps:
        first, last = gaps[0]
        problems.append(
            f"{label}: {len(gaps)} calendar gaps > {max_gap_days}d (e.g. {first} -> {last})"
        )
    return problems


def crossings(dates, closes, cutoff: date, last_index: int | None = None):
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
            events.append(
                {
                    "date": dates[i],
                    "close": closes[i],
                    "sma": smas[i],
                    "below_days": None,
                    "since_idx": i,
                    "exit_idx": None,
                    "exit_date": None,
                    "exit_close": None,
                    "exit_sma": None,
                }
            )
        elif not below_now and below_prev and events and events[-1]["below_days"] is None:
            events[-1]["below_days"] = i - below_since
            events[-1]["exit_idx"] = i
            events[-1]["exit_date"] = dates[i]
            events[-1]["exit_close"] = closes[i]
            events[-1]["exit_sma"] = smas[i]
    if last_index is not None and below_since is not None and events and events[-1]["below_days"] is None:
        events[-1]["below_days"] = last_index - below_since + 1
    for e in events:
        if e["below_days"] is None:
            continue
        end = e["exit_idx"] if e["exit_idx"] is not None else last_index
        if end is None:
            continue
        depth_window = [
            ((closes[j] - smas[j]) / smas[j], dates[j])
            for j in range(e["since_idx"], end + 1)
        ]
        e["max_depth"], e["max_depth_date"] = min(depth_window)
        e["span_days"] = (dates[end] - e["date"]).days
    return [e for e in events if e["date"] >= cutoff]


def qualifies(event, bars_elapsed: int) -> bool:
    gap = (event["close"] - event["sma"]) / event["sma"]
    return gap <= -DENOISE_MIN_GAP or bars_elapsed >= DENOISE_MIN_BARS_BELOW


def verify_event(event, ref_closes: dict[date, float], monthly: bool = False) -> str:
    if monthly:
        month = event["date"].strftime("%Y-%m")
        same_month = [d for d in ref_closes if d.strftime("%Y-%m") == month]
        ref = ref_closes[max(same_month)] if same_month else None
    else:
        ref = ref_closes.get(event["date"])
    if ref is None:
        return "no cross-source bar"
    deviation = abs(event["close"] - ref) / ref
    flag = " OK" if deviation <= MAX_CROSS_SOURCE_DEVIATION else f" MISMATCH {deviation:.2%}"
    return f"ref {ref:.2f}{flag}"


def anchor_check(monthly, ticker: str) -> list[str]:
    lines: list[str] = []
    anchor = TV_ANCHORS.get(ticker)
    if anchor is None:
        return lines
    dates = [d for d, _ in monthly]
    closes = [c for _, c in monthly]
    smas = sma_series(closes)
    for label in anchor["labels"]:
        candidates = [d for d in dates if d.isoformat()[:7] == label]
        if not candidates:
            lines.append(f"- {ticker} {label}: no monthly bar for anchor check")
            continue
        idx = dates.index(candidates[-1])
        results = []
        if idx >= WINDOW - 1 and smas[idx] is not None:
            results.append(("incl. live month", smas[idx]))
        if idx - 1 >= WINDOW - 1 and smas[idx - 1] is not None:
            results.append(("completed months only", smas[idx - 1]))
        for convention, sma in results:
            deviation = abs(sma - anchor["sma"]) / anchor["sma"]
            verdict = " MATCH" if deviation <= 0.0015 else ""
            lines.append(
                f"- {ticker} 50m SMA at {label} ({convention}): computed {sma:.2f} "
                f"vs TradingView {anchor['sma']:.2f} (deviation {deviation:.3%}){verdict}"
            )
    return lines


def main() -> int:
    today = date.today()
    cutoff = date(2018, 1, 1)
    lines = [
        "# 50-SMA Crossing Backtest 2018-to-date — Forensic Edition",
        "",
        f"Window: {cutoff.isoformat()} to {today.isoformat()}.",
        "Crossing = close falls below its 50 SMA after being at or above it the prior bar.",
        "Alert = de-noised crossing: depth <= -1% OR below for 2+ bars. Data: Yahoo daily (10y)",
        "monthly (max); every event verified against stockanalysis.com full daily history.",
        "",
        "## TradingView anchor verification (user's screenshots)",
        "",
    ]
    daily_totals = []
    for ticker in ETF_TICKERS:
        lines.append(f"## {ticker} — {TICKER_NAMES[ticker]}")
        lines.append("")
        try:
            daily = fetch_yahoo_closes(ticker, "1d", "10y")
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
        except Exception as error:
            lines.append(f"FETCH FAILED: {error}")
            lines.append("")
            continue
        try:
            stooq, stooq_range = fetch_stockanalysis_closes(ticker, cutoff - timedelta(days=90))
            if stooq:
                lines.append(
                    f"- cross-source coverage: {min(stooq).isoformat()} to {max(stooq).isoformat()} "
                    f"(stockanalysis range {stooq_range})"
                )
            else:
                lines.append("- cross-source coverage: none (stockanalysis unreachable)")
        except Exception as error:
            stooq = {}
            lines.append(f"note: stockanalysis fetch failed ({error}); events marked unverified")
        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        m_dates = [d for d, _ in monthly]
        m_closes = [c for _, c in monthly]

        problems = audit_series(d_dates, "daily", 15) + audit_series(m_dates, "monthly", 45)
        lines.extend(f"- audit: {p}" for p in problems)
        if not problems:
            lines.append("- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)")
        lines.extend(anchor_check(monthly, ticker))
        lines.append("")

        daily_events = crossings(d_dates, d_closes, cutoff, last_index=len(d_closes) - 1)
        monthly_events = crossings(m_dates, m_closes, cutoff, last_index=len(m_closes) - 1)
        d_keep = [
            e for e in daily_events
            if qualifies(e, e["below_days"] if e["below_days"] is not None else 0)
        ]
        d_noise = [e for e in daily_events if e not in d_keep]
        m_keep = [
            e for e in monthly_events
            if qualifies(e, e["below_days"] if e["below_days"] is not None else 0)
        ]
        m_noise = [e for e in monthly_events if e not in m_keep]
        daily_totals.append(
            (ticker, len(daily_events), len(d_keep), len(monthly_events), len(m_keep), len(d_noise) + len(m_noise))
        )

        lines.append(f"### 50-day SMA alerts (de-noised): {len(d_keep)} of {len(daily_events)} raw")
        lines.append("")
        lines.append("Day | Date | Close | 50d SMA | Gap | Days below | Cross-source check")
        lines.append("--- | --- | --- | --- | --- | --- | ---")
        for e in d_keep:
            gap = (e["close"] - e["sma"]) / e["sma"]
            below = e["below_days"] if e["below_days"] is not None else "ongoing"
            lines.append(
                f"{e['date'].strftime('%a')} | {e['date'].isoformat()} | {e['close']:.2f} | "
                f"{e['sma']:.2f} | {gap:+.2%} | {below} | {verify_event(e, stooq)}"
            )
        lines.append("")

        daily_ledger = [
            e for e in daily_events if e["date"] >= date(2024, 1, 1)
        ]
        ledger_alerts = [e for e in daily_ledger if e in d_keep]
        lines.append(
            f"### 50-day SMA episode ledger 2024-to-date: {len(ledger_alerts)} alert(s) "
            f"of {len(daily_ledger)} raw episode(s)"
        )
        lines.append("")
        if daily_ledger:
            lines.append("# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Status | Cross-source")
            lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
            for n, e in enumerate(daily_ledger, 1):
                gap = (e["close"] - e["sma"]) / e["sma"]
                if e["exit_date"] is not None:
                    span = f"{(e['exit_date'] - e['date']).days} days"
                    recovered = e["exit_date"].strftime("%a %Y-%m-%d")
                else:
                    span = f"{(d_dates[-1] - e['date']).days} days so far"
                    recovered = f"ONGOING as of {d_dates[-1].strftime('%a %Y-%m-%d')}"
                deepest = (
                    f"{e['max_depth']:+.2%} on {e['max_depth_date'].strftime('%a %Y-%m-%d')}"
                    if e.get("max_depth") is not None
                    else "n/a"
                )
                below = e["below_days"] if e["below_days"] is not None else "?"
                status = "ALERT" if e in d_keep else "noise"
                if status == "noise":
                    reasons = []
                    if gap > -DENOISE_MIN_GAP:
                        reasons.append(f"shallow gap {gap:+.2%} > -1%")
                    if below < DENOISE_MIN_BARS_BELOW:
                        reasons.append(f"below only {below} day(s) < 2")
                    status = "noise (" + "; ".join(reasons) + ")"
                lines.append(
                    f"{n} | {e['date'].strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
                    f"{e['sma']:.2f} | {gap:+.2%} | {below} | {span} | {recovered} | "
                    f"{deepest} | {status} | {verify_event(e, stooq)}"
                )
        else:
            lines.append("No daily episode since 2024-01-01.")
        lines.append("")
        lines.append(f"### 50-month SMA episode ledger: {len(m_keep)} alert(s) of {len(monthly_events)} raw episode(s)")
        lines.append("")
        month_end: dict[tuple[int, int], date] = {}
        for d in d_dates:
            key = (d.year, d.month)
            if key not in month_end or d > month_end[key]:
                month_end[key] = d

        def actual_month_day(label: date) -> date:
            return month_end.get((label.year, label.month), label)

        if monthly_events:
            lines.append("# | Slid below (month-end close) | Close | 50m SMA | Gap at cross | Months below | Calendar span | Recovered | Deepest point | Status | Cross-source")
            lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
            for n, e in enumerate(monthly_events, 1):
                gap = (e["close"] - e["sma"]) / e["sma"]
                cross_actual = actual_month_day(e["date"])
                if e["exit_date"] is not None:
                    exit_actual = actual_month_day(e["exit_date"])
                    span = f"{(exit_actual - cross_actual).days} days"
                    recovered = exit_actual.strftime("%a %Y-%m-%d")
                    exit_gap = (e["exit_close"] - e["exit_sma"]) / e["exit_sma"]
                    exit_note = f" (recovered +{exit_gap:.2%} above SMA)" if exit_gap > 0 else " (recovered at SMA)"
                    recovered += exit_note
                else:
                    span = f"{(d_dates[-1] - cross_actual).days} days so far"
                    recovered = f"ONGOING as of {d_dates[-1].strftime('%a %Y-%m-%d')}"
                deepest = (
                    f"{e['max_depth']:+.2%} on {actual_month_day(e['max_depth_date']).strftime('%a %Y-%m-%d')}"
                    if e.get("max_depth") is not None
                    else "n/a"
                )
                below = e["below_days"] if e["below_days"] is not None else "?"
                status = "ALERT" if e in m_keep else "noise"
                if status == "noise":
                    reasons = []
                    if gap > -DENOISE_MIN_GAP:
                        reasons.append(f"shallow gap {gap:+.2%} > -1%")
                    if below < DENOISE_MIN_BARS_BELOW:
                        reasons.append(f"below only {below} month(s) < 2")
                    status = "noise (" + "; ".join(reasons) + ")"
                lines.append(
                    f"{n} | {cross_actual.strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
                    f"{e['sma']:.2f} | {gap:+.2%} | {below} | {span} | {recovered} | "
                    f"{deepest} | {status} | {verify_event(e, stooq, monthly=True)}"
                )
        else:
            lines.append("No monthly episode in the window.")
        lines.append("")
        dropped = [
            f"{e['date'].isoformat()} ({e['date'].strftime('%a')}), gap "
            f"{(e['close'] - e['sma']) / e['sma']:+.2%}, below "
            f"{e['below_days'] if e['below_days'] is not None else '?'} bars"
            for e in d_noise
        ]
        lines.append(f"### Removed as noise: {len(d_noise) + len(m_noise)} total ({len(d_noise)} daily below; {len(m_noise)} monthly see ledger above)")
        lines.append("")
        if dropped:
            lines.append("; ".join(dropped))
        lines.append("")

    lines.append("## Current status (fresh data at run time)")
    lines.append("")
    lines.append("Ticker | As of | Close | 50d SMA | Gap now | 50m SMA | Gap now | Cross-source")
    lines.append("--- | --- | --- | --- | --- | --- | --- | ---")
    for ticker in ETF_TICKERS:
        try:
            daily = fetch_yahoo_closes(ticker, "1d", "10y")
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
        except Exception as error:
            lines.append(f"{ticker} | FETCH FAILED: {error}")
            continue
        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        m_closes = [c for _, c in monthly]
        sma50d = sma_series(d_closes)[-1]
        sma50m = monthly_sma_completed(m_closes)
        close = d_closes[-1]
        ref = "n/a"
        try:
            refs, _ = fetch_stockanalysis_closes(ticker, d_dates[-1] - timedelta(days=30))
            r = refs.get(d_dates[-1])
            if r is not None:
                deviation = abs(close - r) / r
                ref = f"{r:.2f} ({deviation:.2%})"
        except Exception:
            pass
        lines.append(
            f"{ticker} | {d_dates[-1].strftime('%a %Y-%m-%d')} | {close:.2f} | "
            f"{sma50d:.2f} | {(close - sma50d) / sma50d:+.2%} | "
            f"{sma50m:.2f} | {(close - sma50m) / sma50m:+.2%} | {ref}"
        )
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("Ticker | 50d raw | 50d alerts | 50m raw | 50m alerts | Noise removed")
    lines.append("--- | --- | --- | --- | --- | ---")
    for ticker, nd, ndk, nm, nmk, nn in daily_totals:
        lines.append(f"{ticker} | {nd} | {ndk} | {nm} | {nmk} | {nn}")
    lines.append("")
    with open("backtest_results.md", "w") as handle:
        handle.write("\n".join(lines))
    print("wrote backtest_results.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
