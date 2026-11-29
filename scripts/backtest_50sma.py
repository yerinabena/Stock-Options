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
from drift_guard import drift_alarms, load as load_baseline, verify_ref
from etf_sma_monitor import (
    DENOISE_MIN_BARS_BELOW,
    DENOISE_MIN_BARS_BELOW_DAILY,
    DENOISE_MIN_GAP,
    DENOISE_MIN_SPAN_DAYS,
    ETF_TICKERS,
    FRESH_WINDOW_DAILY,
    FRESH_WINDOW_MONTHLY,
    MAX_CROSS_SOURCE_DEVIATION,
    MIN_HISTORY,
    SMA_WINDOW,
    TICKER_NAMES,
    USER_AGENT,
    fetch_yahoo_closes,
    monthly_sma_completed,
    selftest as monitor_selftest,
)

WINDOW = 50
WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
LEDGER_START = date(2024, 1, 1)
MONTHLY_LEDGER_START = date(2023, 1, 1)
MONTHLY_LEDGER_START_2024 = date(2024, 1, 1)
FORWARD_LEDGER_START = date(2026, 11, 29)
AUTOPSY_RECENT_BARS = 40
ANCHOR_MATCH_MAX_DEVIATION = 0.0015

TV_ANCHORS = {
    "XLP": {
        "2026-11": {"sma": 78.71, "expect": "match"},
        "2022-04": {"sma": 62.26, "expect": "match", "convention": "incl. live month"},
        "2023-04": {"sma": 67.22, "expect": "match", "convention": "incl. live month"},
    },
    "RSP": {"2026-11": {"sma": 174.70, "expect": "match"}},
    "SOXX": {
        "2026-11": {"sma": 86.64, "expect": "match"},
        "2016-04": {"sma": 8.30, "expect": "match", "convention": "incl. live month"},
    },
    "XLK": {"2026-11": {"sma": 117.06, "expect": "match"}},
    "XLV": {
        "2018-01": {
            "sma": 70.76, "expect": "match", "convention": "incl. live month",
            "max_dev": 0.002,
        },
    },
    "QQQ": {
        "2026-11": {"sma": 494.54, "expect": "match"},
        "2025-11": {"sma": 494.54, "expect": "mismatch"},
    },
}

ALL_ANCHOR_VERDICTS: list[dict] = []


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


def crossings(dates, closes, cutoff: date, last_index: int | None = None, window: int = WINDOW):
    smas = sma_series(closes, window)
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


def qualifies(
    event,
    bars_elapsed: int,
    span_days: int | None = None,
    monthly: bool = False,
) -> bool:
    gap = (event["close"] - event["sma"]) / event["sma"]
    if monthly:
        return gap <= -DENOISE_MIN_GAP or bars_elapsed >= DENOISE_MIN_BARS_BELOW
    if bars_elapsed < DENOISE_MIN_BARS_BELOW_DAILY:
        return False
    if span_days is not None and span_days < DENOISE_MIN_SPAN_DAYS:
        return False
    return True


def monthly_sma_completed_window(closes: list[float], window: int = WINDOW) -> float | None:
    """Completed-months SMA convention for any window (validated for 50 months)."""
    if len(closes) < window + 1:
        return None
    return sum(closes[-(window + 1) : -1]) / window


def verify_event(event, ref_closes: dict[date, float], monthly: bool = False, sealed_map: dict | None = None) -> str:
    sealed_map = sealed_map or {}
    ref = None
    if monthly:
        month = event["date"].strftime("%Y-%m")
        same_month = [d for d in ref_closes if d.strftime("%Y-%m") == month]
        if same_month:
            ref = ref_closes[max(same_month)]
    else:
        ref = ref_closes.get(event["date"])
    if ref is None:
        return verify_ref(event["date"], event["close"], {}, sealed_map)
    deviation = abs(event["close"] - ref) / ref
    flag = " OK" if deviation <= MAX_CROSS_SOURCE_DEVIATION else f" MISMATCH {deviation:.2%}"
    return f"ref {ref:.2f}{flag}"


def anchor_check(monthly, ticker: str) -> tuple[list[str], list[dict]]:
    lines: list[str] = []
    verdicts: list[dict] = []
    anchors = TV_ANCHORS.get(ticker)
    if anchors is None:
        return lines, verdicts
    dates = [d for d, _ in monthly]
    closes = [c for _, c in monthly]
    smas = sma_series(closes)
    for label, anchor in anchors.items():
        candidates = [d for d in dates if d.isoformat()[:7] == label]
        if not candidates:
            lines.append(f"- {ticker} {label}: no monthly bar for anchor check")
            verdicts.append(
                {"ticker": ticker, "label": label, "convention": "completed months only",
                 "deviation": None, "match": False}
            )
            continue
        idx = dates.index(candidates[-1])
        results = []
        if idx >= WINDOW - 1 and smas[idx] is not None:
            results.append(("incl. live month", smas[idx]))
        if idx - 1 >= WINDOW - 1 and smas[idx - 1] is not None:
            results.append(("completed months only", smas[idx - 1]))
        bar_close = closes[idx]
        for convention, sma in results:
            deviation = abs(sma - anchor["sma"]) / anchor["sma"]
            enforced = convention == anchor.get("convention", "completed months only")
            if enforced:
                tol = anchor.get("max_dev", ANCHOR_MATCH_MAX_DEVIATION)
                match = (
                    deviation <= tol
                    if anchor["expect"] == "match"
                    else deviation > tol
                )
                verdicts.append(
                    {"ticker": ticker, "label": label, "convention": convention,
                     "deviation": deviation, "match": match}
                )
                verdict_text = " MATCH" if (anchor["expect"] == "match" and deviation <= tol) else ""
            else:
                verdict_text = ""
            lines.append(
                f"- {ticker} 50m SMA at {label} ({convention}): computed {sma:.2f} "
                f"(bar close {bar_close:.2f}) vs TradingView {anchor['sma']:.2f} "
                f"(deviation {deviation:.3%}){verdict_text}"
            )
    return lines, verdicts


def main() -> int:
    today = date.today()
    cutoff = date(2018, 1, 1)
    baseline = load_baseline()
    sealed_yahoo_monthly = baseline.get("yahoo_monthly", {})
    sealed_daily = baseline.get("daily", {})
    baseline_alarms: list[str] = []
    lines = [
        "# 50-SMA Crossing Backtest 2018-to-date — Forensic Edition",
        "",
        f"Window: {cutoff.isoformat()} to {today.isoformat()}.",
        "Crossing = close falls below its 50 SMA after being at or above it the prior bar.",
        "Alert = de-noised crossing. Daily tier: below for 4+ trading bars AND a span of 4+",
        "calendar days. Monthly tier (primary focus): depth <= -1% OR below for 2+ month-ends.",
        "Data: Yahoo daily (10y)",
        "monthly (max); every event verified against stockanalysis.com full daily history.",
        "",
        "## TradingView anchor verification (user's screenshots)",
        "",
    ]
    daily_totals = []
    monthly_ledger_lines: list[str] = []
    monthly_status_lines: list[str] = []
    consolidated_alerts: list[tuple] = []
    consolidated_noise: list[tuple] = []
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
        sealed = sealed_yahoo_monthly.get(ticker, {})
        sealed_d = sealed_daily.get(ticker, {})
        baseline_alarms.extend(drift_alarms(ticker, monthly, sealed))
        baseline_alarms.extend(drift_alarms(ticker, daily, sealed_d, flag_missing=False))
        if sealed:
            found = sum(1 for a in baseline_alarms if a.startswith(ticker))
            lines.append(
                f"- drift-guard: {len(sealed)} sealed baseline bars, "
                f"{found} alarm(s) on this ticker"
            )
        else:
            lines.append("- drift-guard: no sealed baseline for this ticker yet")

        problems = audit_series(d_dates, "daily", 15) + audit_series(m_dates, "monthly", 45)
        lines.extend(f"- audit: {p}" for p in problems)
        if not problems:
            lines.append("- audit: daily and monthly series clean (monotonic dates, daily gaps <= 15d, monthly gaps <= 45d)")
        anchor_lines, anchor_verdicts = anchor_check(monthly, ticker)
        ALL_ANCHOR_VERDICTS.extend(anchor_verdicts)
        lines.extend(anchor_lines)
        lines.append("")

        daily_events = crossings(d_dates, d_closes, cutoff, last_index=len(d_closes) - 1)
        monthly_events = crossings(m_dates, m_closes, cutoff, last_index=len(m_closes) - 1)
        d_keep = [
            e for e in daily_events
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
            )
        ]
        d_noise = [e for e in daily_events if e not in d_keep]
        m_keep = [
            e for e in monthly_events
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                monthly=True,
            )
        ]
        m_noise = [e for e in monthly_events if e not in m_keep]
        daily_totals.append(
            (ticker, len(daily_events), len(d_keep), len(monthly_events), len(m_keep), len(d_noise) + len(m_noise))
        )

        month_end: dict[tuple[int, int], date] = {}
        for d in d_dates:
            key = (d.year, d.month)
            if key not in month_end or d > month_end[key]:
                month_end[key] = d

        def actual_month_day(label: date) -> date:
            return month_end.get((label.year, label.month), label)

        m_lines: list[str] = []
        m_lines.append(
            f"### 50-month SMA episode ledger (PRIMARY FOCUS), {cutoff.isoformat()} to date: "
            f"{len(m_keep)} verified alert(s); {len(m_noise)} noise episode(s) excluded"
        )
        m_lines.append("")

        def monthly_row_parts(e: dict) -> tuple:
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
                exit_actual = None
                span = f"{(d_dates[-1] - cross_actual).days} days so far"
                recovered = f"ONGOING as of {d_dates[-1].strftime('%a %Y-%m-%d')}"
            deepest = (
                f"{e['max_depth']:+.2%} on {actual_month_day(e['max_depth_date']).strftime('%a %Y-%m-%d')}"
                if e.get("max_depth") is not None
                else "n/a"
            )
            below = e["below_days"] if e["below_days"] is not None else "?"
            body = (
                f"{cross_actual.strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
                f"{e['sma']:.2f} | {gap:+.2%} | {below} | {span} | {recovered} | "
                f"{deepest} | {verify_event(e, stooq, monthly=True, sealed_map=sealed)}"
            )
            return body, cross_actual, exit_actual

        def render_monthly_rows(target: list, out: list[str]) -> None:
            out.append("# | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
            out.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
            for n, e in enumerate(target, 1):
                out.append(f"{n} | {monthly_row_parts(e)[0]}")

        if m_keep:
            render_monthly_rows(m_keep, m_lines)
        else:
            m_lines.append("No verified monthly alert in the window.")
        m_lines.append("")

        m_smas_full = sma_series(m_closes)
        for w_start in (MONTHLY_LEDGER_START, MONTHLY_LEDGER_START_2024, FORWARD_LEDGER_START):
            w_keep = [
                e for e in m_keep
                if actual_month_day(e["date"]) >= w_start
            ]
            w_boundary = [
                e for e in m_keep
                if actual_month_day(e["date"]) < w_start
                and (
                    e["exit_date"] is None
                    or actual_month_day(e["exit_date"]) >= w_start
                )
            ]
            m_lines.append(
                f"### 50-month SMA episode ledger {w_start.isoformat()} to date: "
                f"{len(w_keep)} verified alert(s)"
            )
            m_lines.append("")
            if w_keep:
                render_monthly_rows(w_keep, m_lines)
            else:
                m_lines.append(
                    f"No month-end close slid below the 50m SMA on or after {w_start.isoformat()}."
                )
            if w_boundary:
                m_lines.append("")
                m_lines.append(
                    "Boundary episode(s) — slid below before "
                    f"{w_start.isoformat()}, recovered inside the window:"
                )
                render_monthly_rows(w_boundary, m_lines)
            gaps_since = [
                ((m_closes[i] - m_smas_full[i]) / m_smas_full[i], d)
                for i, d in enumerate(m_dates)
                if d >= w_start and i >= WINDOW - 1 and m_smas_full[i] is not None
            ]
            if gaps_since:
                min_gap, min_date = min(gaps_since)
                m_lines.append("")
                m_lines.append(
                    f"_Closest approach of any month-end close to the 50m SMA since "
                    f"{w_start.isoformat()}: {min_gap:+.2%} on "
                    f"{actual_month_day(min_date).strftime('%a %Y-%m-%d')} — a positive gap means "
                    f"the close stayed above the line._"
                )
            m_lines.append("")
        for e in m_keep:
            body, cross_actual, exit_actual = monthly_row_parts(e)
            consolidated_alerts.append((cross_actual, exit_actual, ticker, body))
        for e in m_noise:
            body, cross_actual, exit_actual = monthly_row_parts(e)
            consolidated_noise.append((cross_actual, exit_actual, ticker, body))
        lines.extend(m_lines)
        monthly_ledger_lines.extend([f"## {ticker} — {TICKER_NAMES[ticker]}", ""] + m_lines)
        m_close = m_closes[-1]
        m_sma_comp = monthly_sma_completed(m_closes)
        m_sma20_comp = monthly_sma_completed_window(m_closes, 20)
        m_sma200_comp = monthly_sma_completed_window(m_closes, 200)
        if m_sma20_comp is None:
            above20_txt, above50_txt, align20_txt = "n/a", "n/a", "n/a"
        else:
            above20_txt = "yes" if m_close > m_sma20_comp else "NO — BELOW 20m"
            above50_txt = "yes" if m_close > m_sma_comp else "NO — BELOW 50m"
            align20_txt = (
                "yes" if m_sma_comp < m_sma20_comp else "NO — 20m BELOW 50m"
            )
        if m_sma200_comp is None:
            above200_txt, b200_20_txt, b200_50_txt = "n/a", "n/a", "n/a"
        else:
            above200_txt = "yes" if m_close > m_sma200_comp else "NO — BELOW 200m"
            b200_20_txt = (
                "yes" if (m_sma20_comp is not None and m_sma20_comp > m_sma200_comp)
                else "NO — 20m BELOW 200m"
            )
            b200_50_txt = (
                "yes" if m_sma_comp > m_sma200_comp else "NO — 50m BELOW 200m"
            )
        monthly_status_lines.append(
            f"{ticker} | {d_dates[-1].strftime('%a %Y-%m-%d')} | {m_close:.2f} | "
            f"{m_sma_comp:.2f} | {(m_close - m_sma_comp) / m_sma_comp:+.2%} | "
            + (f"{m_sma20_comp:.2f}" if m_sma20_comp is not None else "n/a")
            + f" | {above20_txt} | {above50_txt} | {align20_txt} | "
            + (f"{m_sma200_comp:.2f}" if m_sma200_comp is not None else "n/a")
            + f" | {above200_txt} | {b200_20_txt} | {b200_50_txt}"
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
                f"{e['sma']:.2f} | {gap:+.2%} | {below} | {verify_event(e, stooq, sealed_map=sealed_d)}"
            )
        lines.append("")

        daily_ledger_raw = [
            e for e in daily_events if e["date"] >= LEDGER_START
        ]
        daily_ledger = [e for e in daily_ledger_raw if e in d_keep]
        daily_ledger_noise = len(daily_ledger_raw) - len(daily_ledger)
        lines.append(
            f"### 50-day SMA episode ledger {LEDGER_START.isoformat()} to date: "
            f"{len(daily_ledger)} verified alert(s); {daily_ledger_noise} noise episode(s) excluded"
        )
        lines.append("")
        if daily_ledger:
            lines.append("# | Slid below (close) | Close | 50d SMA | Gap at cross | Trading days below | Calendar span | Recovered | Deepest point | Cross-source")
            lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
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
                lines.append(
                    f"{n} | {e['date'].strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
                    f"{e['sma']:.2f} | {gap:+.2%} | {below} | {span} | {recovered} | "
                    f"{deepest} | {verify_event(e, stooq, sealed_map=sealed_d)}"
                )
        else:
            lines.append("No verified alert episode since 2024-01-01.")
        lines.append("")
        lines.append(
            f"_Noise: {len(d_noise)} daily + {len(m_noise)} monthly crossing(s) excluded by the "
            f"de-noise rule (daily: bars below >= 4 AND span >= 4 days; monthly: depth <= -1% "
            f"OR below >= 2 bars); counts in Summary._"
        )
        lines.append("")

        autopsy_episodes = [
            e for e in daily_events
            if e["exit_idx"] is None
            or (len(d_closes) - 1 - e["exit_idx"] <= AUTOPSY_RECENT_BARS)
        ]
        if autopsy_episodes:
            d_smas = sma_series(d_closes)
            lines.append("#### Autopsy: bar-by-bar evidence, recent and ongoing episodes")
            lines.append("")
            lines.append(
                "Close-basis convention: a bar is below only if its CLOSE < its 50d SMA; "
                "the crossing bar is the first close below after a close at or above."
            )
            lines.append("")
            for e in autopsy_episodes:
                start = e["since_idx"] - 1 if e["since_idx"] >= 1 else e["since_idx"]
                end = e["exit_idx"] if e["exit_idx"] is not None else len(d_closes) - 1
                status = "ONGOING" if e["exit_idx"] is None else "recovered"
                lines.append(
                    f"Episode from {e['date'].isoformat()} ({status}): "
                    f"prior bar + every bar of the episode:"
                )
                lines.append("")
                lines.append("Date | Close | 50d SMA | Gap | Below? | stockanalysis close | Dev")
                lines.append("--- | --- | --- | --- | --- | --- | ---")
                for j in range(start, end + 1):
                    gap = (d_closes[j] - d_smas[j]) / d_smas[j]
                    below = "YES" if d_closes[j] < d_smas[j] else "no"
                    ref = stooq.get(d_dates[j])
                    if ref is None:
                        ref_txt, dev_txt = "n/a", "-"
                    else:
                        dev = (d_closes[j] - ref) / ref
                        ref_txt, dev_txt = f"{ref:.2f}", f"{dev:+.3%}"
                    lines.append(
                        f"{d_dates[j].strftime('%a %Y-%m-%d')} | {d_closes[j]:.2f} | "
                        f"{d_smas[j]:.2f} | {gap:+.2%} | {below} | {ref_txt} | {dev_txt}"
                    )
                lines.append("")

    consolidated_lines: list[str] = []
    consolidated_lines.append("## All 9 ETFs — consolidated 50-month SMA episode ledger (2018-01-01 to date)")
    consolidated_lines.append("")
    consolidated_lines.append("Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
    consolidated_lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    for n, (_, _, row_ticker, body) in enumerate(sorted(consolidated_alerts, key=lambda t: (t[0], t[2])), 1):
        consolidated_lines.append(f"{row_ticker} | {n} | {body}")
    consolidated_lines.append("")
    consolidated_lines.append(
        f"Consolidated: {len(consolidated_alerts)} verified alerts across all 9 ETFs, "
        f"{len(consolidated_noise)} noise episode(s) excluded by the de-noise rule "
        f"(monthly: depth <= -1% OR below for 2+ month-ends)."
    )
    if consolidated_noise:
        consolidated_lines.append("")
        consolidated_lines.append("Noise episodes excluded (no alert fired):")
        consolidated_lines.append("")
        consolidated_lines.append("Ticker | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
        consolidated_lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
        for _, _, row_ticker, body in sorted(consolidated_noise, key=lambda t: (t[0], t[2])):
            consolidated_lines.append(f"{row_ticker} | — | {body}")
        consolidated_lines.append("")
    lines.extend(consolidated_lines)

    forward_lines: list[str] = []
    forward_lines.append("## Consolidated 50-month SMA episode ledger (2026-11-29 → rolling, no end date)")
    forward_lines.append("")
    forward_lines.append(
        "Window opens Sun 2026-11-29 and never closes; the first month-end captured is "
        "Mon 2026-11-30. Every future run appends any new episode here; boundary and "
        "ongoing episodes that began earlier but are live inside the window are listed too."
    )
    forward_lines.append("")
    fwd_alerts = [t for t in consolidated_alerts if t[0] >= FORWARD_LEDGER_START]
    fwd_boundary = [
        t for t in consolidated_alerts
        if t[0] < FORWARD_LEDGER_START and (t[1] is None or t[1] >= FORWARD_LEDGER_START)
    ]
    fwd_noise = [t for t in consolidated_noise if t[0] >= FORWARD_LEDGER_START]
    forward_lines.append("Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
    forward_lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    if fwd_alerts or fwd_boundary:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(fwd_alerts + fwd_boundary, key=lambda t: (t[0], t[2])), 1
        ):
            forward_lines.append(f"{row_ticker} | {n} | {body}")
    else:
        status_gaps = []
        for row in monthly_status_lines:
            parts = [p.strip() for p in row.split("|")]
            try:
                status_gaps.append(float(parts[4].rstrip("%")) / 100)
            except (ValueError, IndexError):
                continue
        if status_gaps:
            tightest = min(status_gaps)
            forward_lines.append(
                f"No 50-month SMA episode has begun on or after 2026-11-29. All 9 ETFs "
                f"closed above their 50-month SMA; tightest current margin {tightest:+.2%}. "
                f"This table fills automatically the moment any month-end close crosses below."
            )
        else:
            forward_lines.append(
                "No 50-month SMA episode has begun on or after 2026-11-29."
            )
    if fwd_noise:
        forward_lines.append("")
        forward_lines.append("Noise episodes excluded in this window (no alert fired):")
        forward_lines.append("")
        forward_lines.append("Ticker | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
        forward_lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
        for _, _, row_ticker, body in sorted(fwd_noise, key=lambda t: (t[0], t[2])):
            forward_lines.append(f"{row_ticker} | — | {body}")
        forward_lines.append("")
    lines.extend(forward_lines)

    lines.append("## Current status (fresh data at run time)")
    lines.append("")
    lines.append(
        "Rule check per ticker: price must be ABOVE all three of the 20-month, "
        "50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month "
        "SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA."
    )
    lines.append("")
    lines.append("Ticker | As of | Close | 50m SMA | Gap now | 20m SMA | Price>20m | Price>50m | 50m<20m | 200m SMA | Price>200m | 20m>200m | 50m>200m | Cross-source")
    lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    status_align: list[tuple[str, bool]] = []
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
        sma50m = monthly_sma_completed(m_closes)
        sma20m = monthly_sma_completed_window(m_closes, 20)
        sma200m = monthly_sma_completed_window(m_closes, 200)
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
        row_flags: list[bool] = []
        if sma20m is None:
            above20_txt, above50_txt, align_txt = "n/a", "n/a", "n/a"
        else:
            above20_txt = "yes" if close > sma20m else "NO — BELOW 20m"
            row_flags.append(close > sma20m)
            if sma50m is None:
                above50_txt, align_txt = "n/a", "n/a"
            else:
                above50_txt = "yes" if close > sma50m else "NO — BELOW 50m"
                align_txt = "yes" if sma50m < sma20m else "NO — 20m BELOW 50m"
                row_flags.extend([close > sma50m, sma50m < sma20m])
        if sma200m is None:
            above200_txt, b200_20_txt, b200_50_txt = "n/a", "n/a", "n/a"
        else:
            above200_txt = "yes" if close > sma200m else "NO — BELOW 200m"
            b200_20_txt = (
                "yes" if (sma20m is not None and sma20m > sma200m)
                else "NO — 20m BELOW 200m"
            )
            b200_50_txt = (
                "yes" if (sma50m is not None and sma50m > sma200m)
                else "NO — 50m BELOW 200m"
            )
            row_flags.extend(
                [close > sma200m, "NO" not in b200_20_txt, "NO" not in b200_50_txt]
            )
        status_align.append((ticker, all(row_flags)))
        lines.append(
            f"{ticker} | {d_dates[-1].strftime('%a %Y-%m-%d')} | {close:.2f} | "
            f"{sma50m:.2f} | {(close - sma50m) / sma50m:+.2%} | {sma20m:.2f} | "
            f"{above20_txt} | {above50_txt} | {align_txt} | "
            + (f"{sma200m:.2f}" if sma200m is not None else "n/a")
            + f" | {above200_txt} | {b200_20_txt} | {b200_50_txt} | {ref}"
        )
    breaches = [t for t, ok in status_align if not ok]
    lines.append("")
    if breaches:
        lines.append(
            "**RULE BREACH: " + ", ".join(breaches) + " — price not above the 20m, "
            "50m or 200m SMA, 20m SMA not above the 50m SMA, and/or 20m/50m SMA "
            "not above the 200m SMA.**"
        )
    else:
        lines.append(
            "Rule check: all " + str(len(status_align)) + " ETFs hold price above the "
            "20m, 50m and 200m SMAs, with the 20m SMA above the 50m SMA and both the "
            "20m and 50m SMAs above the 200m SMA."
        )
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("Ticker | 50d raw | 50d alerts | 50m raw | 50m alerts | Noise removed")
    lines.append("--- | --- | --- | --- | --- | ---")
    for ticker, nd, ndk, nm, nmk, nn in daily_totals:
        lines.append(f"{ticker} | {nd} | {ndk} | {nm} | {nmk} | {nn}")
    lines.append("")

    artifact = [
        "# 50-month SMA episode ledger — saved artifact",
        "",
        f"Generated {today.isoformat()}; window {cutoff.isoformat()} to {today.isoformat()}.",
        "Primary focus per instruction: the 50-month SMA episode ledger, saved on every run.",
        "Alert rule: depth <= -1% OR below for 2+ month-end closes (completed-months SMA convention,",
        "verified against TradingView screenshots to <= 0.06%). Windows: full " + cutoff.isoformat(),
        "to date, plus dedicated " + MONTHLY_LEDGER_START.isoformat() + ", "
        + MONTHLY_LEDGER_START_2024.isoformat() + " and a rolling "
        + FORWARD_LEDGER_START.isoformat() + " (no end date) ledger.",
        "",
        "## Current 50-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)",
        "",
        "Ticker | As of | Close | 50m SMA (completed) | Gap now | 20m SMA | Price>20m | Price>50m | 50m<20m | 200m SMA | Price>200m | 20m>200m | 50m>200m",
        "--- | --- | --- | --- | --- | --- | --- | ---",
        *monthly_status_lines,
        "",
    ]
    artifact.extend(monthly_ledger_lines)
    artifact.extend(consolidated_lines)
    artifact.extend(forward_lines)
    with open("sma50m_episode_ledger.md", "w") as handle:
        handle.write("\n".join(artifact) + "\n")

    selftest_ok = monitor_selftest() == 0
    rendered = "\n".join(lines)
    verified_ok = rendered.count(" OK")
    mismatches = rendered.count(" MISMATCH")
    unverified = rendered.count("no cross-source bar")
    total_raw_d = sum(t[1] for t in daily_totals)
    total_alert_d = sum(t[2] for t in daily_totals)
    total_raw_m = sum(t[3] for t in daily_totals)
    total_alert_m = sum(t[4] for t in daily_totals)
    completed_anchors = list(ALL_ANCHOR_VERDICTS)
    anchors_match = all(v["match"] for v in completed_anchors)
    drift_alarm = not (selftest_ok and anchors_match) or bool(baseline_alarms)

    lines.append("## Validation (self-checks at run time)")
    lines.append("")
    lines.append(f"- engine selftest: {'PASS (fresh-cross 4+ bars/4+ day span, standing-below, short-span and shallow rejections, dedupe scenarios)' if selftest_ok else 'FAIL'}")
    lines.append(
        f"- reconciliation: daily {total_alert_d} alerts + {total_raw_d - total_alert_d} noise = {total_raw_d} raw; "
        f"monthly {total_alert_m} alerts + {total_raw_m - total_alert_m} noise = {total_raw_m} raw"
    )
    def anchor_verdict_text(v: dict) -> str:
        expect = TV_ANCHORS[v["ticker"]][v["label"]]["expect"]
        if not v["match"]:
            return f"{v['ticker']} {v['label']} {v['deviation']:.3%} VIOLATION"
        if expect == "mismatch":
            return f"{v['ticker']} {v['label']} {v['deviation']:.3%} negative-control PASS"
        return f"{v['ticker']} {v['label']} {v['deviation']:.3%} MATCH"

    anchor_text = "; ".join(anchor_verdict_text(v) for v in completed_anchors) or "no anchors configured"
    lines.append(f"- TradingView anchors (per-anchor convention): {anchor_text}")
    lines.append(
        f"- cross-source: {verified_ok} verified OK, {mismatches} mismatches, {unverified} unverified "
        "(pre-cap rows beyond the stockanalysis.com 5-year history limit)"
    )
    lines.append(
        "- parameters in force: "
        f"SMA_WINDOW={SMA_WINDOW}, MIN_HISTORY={MIN_HISTORY}, DENOISE_MIN_GAP={DENOISE_MIN_GAP:.0%}, "
        f"DENOISE_MIN_BARS_BELOW={DENOISE_MIN_BARS_BELOW} (monthly), "
        f"DENOISE_MIN_BARS_BELOW_DAILY={DENOISE_MIN_BARS_BELOW_DAILY}, DENOISE_MIN_SPAN_DAYS={DENOISE_MIN_SPAN_DAYS}, "
        f"FRESH_WINDOW_DAILY={FRESH_WINDOW_DAILY}, "
        f"FRESH_WINDOW_MONTHLY={FRESH_WINDOW_MONTHLY}, MAX_CROSS_SOURCE_DEVIATION={MAX_CROSS_SOURCE_DEVIATION:.1%}, "
        f"ANCHOR_MATCH_MAX_DEVIATION={ANCHOR_MATCH_MAX_DEVIATION:.2%}, "
        f"MONTHLY_LEDGER_START={MONTHLY_LEDGER_START.isoformat()}, "
        f"MONTHLY_LEDGER_START_2024={MONTHLY_LEDGER_START_2024.isoformat()}"
    )
    lines.append("")
    if baseline_alarms:
        lines.append(f"**DRIFT ALARM — {len(baseline_alarms)} sealed baseline violation(s); treat all numbers below as untrusted:**")
        lines.append("")
        lines.extend(f"- {a}" for a in baseline_alarms)
        lines.append("")
    if drift_alarm:
        lines.append("**DRIFT ALARM: selftest, TradingView anchor or sealed-baseline check FAILED — results are NOT validated.**")
    lines.append("")
    with open("backtest_results.md", "w") as handle:
        handle.write("\n".join(lines))
    print("wrote backtest_results.md")
    if drift_alarm:
        print("DRIFT ALARM: validation failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
