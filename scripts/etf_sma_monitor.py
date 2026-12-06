"""Standalone weekly SMA monitor for 10 ETFs + 18 stocks. Stdlib only, GitHub Actions.

Fetches daily and monthly closes per ticker from Yahoo's chart API, cross-checks
the latest daily close against stockanalysis.com (same trading date), applies
data-quality guards, and emails a weekly digest via Gmail SMTP. Signals are fresh
crossings only: below the 50 SMA now, at or above it on the prior bar, and on
the daily tier the episode has lasted 4+ trading bars below over a 4+ calendar-
day span; the monthly tier requires depth <= -1% or 2+ months below. Guard
violations are reported as issues, never converted into signals. The 18 stocks
are additionally evaluated against the pass rule (price ABOVE the 20m/50m/200m
completed-month SMAs and the last 2 completed monthly bars green) and alert on
fresh 20-month SMA crossings.

Drift guard: the fetched monthly series is checked bar-by-bar against the
sealed baseline snapshot (data/baseline/month_end_closes.json, append-only,
maintained by scripts/seal_baseline.py). Any sealed bar that goes missing or
changes value beyond tolerance is a DRIFT ALARM and disqualifies the signal
(fail-closed) — sealed history can never silently mutate.

Recovery watch ("when it is over"): every run also recomputes the ledger
episodes (20m/50m monthly for all 28 tickers, 200w weekly) with the SAME
crossing/de-noise engine the ledgers use, and alerts when an ongoing episode
ENDS — the close is back at or above the SMA on the latest completed bar.
Ongoing (still-below) episodes are listed in every digest until they are
over. Each delivered recovery carries a RECOVERY-KEY line logged on the
tracking issue, so an episode's "over" alert fires exactly once.
"""

from __future__ import annotations

import json
import os
import smtplib
import ssl
import statistics
import sys
import urllib.request
from datetime import date, datetime, timezone
from email.message import EmailMessage

from drift_guard import drift_alarms, load as load_baseline, merged_with_seal
from sma_common import (
    SMA200_WEEK_WINDOW,
    build_weekly_series,
    completed_weeks,
    DENOISE_MIN_BARS_BELOW,
    DENOISE_MIN_BARS_BELOW_DAILY,
    DENOISE_MIN_GAP,
    DENOISE_MIN_SPAN_DAYS,
    ETF_TICKERS,
    FRESH_WINDOW_DAILY,
    FRESH_WINDOW_MONTHLY,
    MAX_CROSS_SOURCE_DEVIATION,
    MAX_DAILY_AGE_DAYS,
    MAX_MONTHLY_AGE_DAYS,
    MIN_HISTORY,
    SMA20_MONTH_WINDOW,
    SMA200_MONTH_WINDOW,
    SMA_WINDOW,
    STOCKS,
    STOCK_NAMES,
    TICKER_NAMES,
    USER_AGENT,
    build_monthly_series,
    fetch_stockanalysis_closes_1y,
    fetch_yahoo_closes,
    monthly_sma20_completed,
    monthly_sma_completed,
    monthly_sma_completed_window,
    rising_check,
    smtp_send_with_retry,
    rule_gate,
    sma,
    sma_series,
)

fetch_stockanalysis_closes = fetch_stockanalysis_closes_1y


def monthly_fresh_cross(
    closes: list[float],
    max_age: int = FRESH_WINDOW_MONTHLY,
    min_gap: float = DENOISE_MIN_GAP,
    min_bars: int = DENOISE_MIN_BARS_BELOW,
    window: int = SMA_WINDOW,
) -> bool:
    """De-noised monthly downside crossing under the completed-months SMA.

    Historical bars use the standard rolling SMA (each completed bar includes
    itself, as TradingView plots it); the live month is compared against the
    SMA of the `window` completed months. The crossing must have started within
    `max_age` months, the prior bar must have been at or above its SMA, and the
    event must be deep or persistent to count.
    """
    n = len(closes)
    if n < window + 1:
        return False
    smas: list[float | None] = [None] * n
    running = 0.0
    for i, close in enumerate(closes):
        running += close
        if i >= window:
            running -= closes[i - window]
        if i >= window - 1 and i < n - 1:
            smas[i] = running / window
    smas[n - 1] = statistics.fmean(closes[n - window - 1 : n - 1])
    streak = 0
    i = n - 1
    while i >= 0 and smas[i] is not None and closes[i] < smas[i]:
        streak += 1
        i -= 1
    if streak == 0 or streak > max_age:
        return False
    prev = n - streak - 1
    if prev < window - 1 or smas[prev] is None:
        return False
    if closes[prev] < smas[prev]:
        return False
    gap = (closes[-1] - smas[-1]) / smas[-1]
    return gap <= -min_gap or streak >= min_bars


def fresh_cross(
    closes: list[float],
    max_age: int,
    dates: list[date] | None = None,
    min_gap: float = DENOISE_MIN_GAP,
    min_bars: int = DENOISE_MIN_BARS_BELOW,
) -> bool:
    """True when a de-noised downside crossing still holds.

    A crossing qualifies when the below-SMA streak started within `max_age`
    bars and the bar before the streak was at or above its SMA. With `dates`
    (the daily tier) the episode must also have lasted at least
    DENOISE_MIN_BARS_BELOW_DAILY consecutive bars below AND span at least
    DENOISE_MIN_SPAN_DAYS calendar days; anything shorter is noise regardless
    of depth. Without `dates` (the monthly tier) the event qualifies when it
    is either deep (latest close at least `min_gap` below the SMA) or
    persistent (below for at least `min_bars` consecutive bars).
    """
    smas = sma_series(closes)
    n = len(closes)
    streak = 0
    i = n - 1
    while i >= 0 and smas[i] is not None and closes[i] < smas[i]:
        streak += 1
        i -= 1
    if streak == 0 or streak > max_age:
        return False
    prev = n - streak - 1
    if prev < SMA_WINDOW - 1 or smas[prev] is None:
        return False
    if closes[prev] < smas[prev]:
        return False
    if smas[-1] is None:
        return False
    if dates is not None:
        if streak < DENOISE_MIN_BARS_BELOW_DAILY:
            return False
        span_days = (dates[-1] - dates[n - streak]).days
        return span_days >= DENOISE_MIN_SPAN_DAYS
    gap = (closes[-1] - smas[-1]) / smas[-1]
    return gap <= -min_gap or streak >= min_bars


def evaluate_ticker(
    ticker: str,
    daily: list[tuple[date, float]],
    monthly: list[tuple[date, float]],
    today: date,
    ref_closes: dict[date, float] | None,
    drift_alarm_list: list[str] | None = None,
    sealed_monthly: dict | None = None,
) -> dict:
    issues: list[str] = []
    if drift_alarm_list:
        issues.extend(drift_alarm_list)

    if len(daily) < MIN_HISTORY:
        issues.append(f"daily history too short ({len(daily)} bars, need {MIN_HISTORY})")
    daily_dates = [d for d, _ in daily]
    if any(b <= a for a, b in zip(daily_dates, daily_dates[1:])):
        issues.append("daily dates not strictly increasing")
    if daily:
        daily_age = (today - daily[-1][0]).days
        if daily_age > MAX_DAILY_AGE_DAYS:
            issues.append(f"daily data stale ({daily_age} days old)")

    if len(monthly) < MIN_HISTORY:
        issues.append(f"monthly history too short ({len(monthly)} bars, need {MIN_HISTORY})")
    monthly_dates = [d for d, _ in monthly]
    if any(b <= a for a, b in zip(monthly_dates, monthly_dates[1:])):
        issues.append("monthly dates not strictly increasing")
    if monthly:
        monthly_age = (today - monthly[-1][0]).days
        if monthly_age > MAX_MONTHLY_AGE_DAYS:
            issues.append(f"monthly data stale ({monthly_age} days old)")

    close = daily[-1][1] if daily else float("nan")
    ref_close = ref_closes.get(daily[-1][0]) if (ref_closes and daily) else None
    if ref_closes is None:
        issues.append("cross-source check unavailable (stockanalysis)")
    elif daily and ref_close is None:
        issues.append(f"cross-source bar missing for {daily[-1][0].isoformat()}")
    elif ref_close is not None and abs(close - ref_close) / ref_close > MAX_CROSS_SOURCE_DEVIATION:
        issues.append(
            f"cross-source deviation {abs(close - ref_close) / ref_close:.2%} "
            f"exceeds {MAX_CROSS_SOURCE_DEVIATION:.2%}"
        )

    daily_closes = [c for _, c in daily]
    monthly_closes = [c for _, c in monthly]
    sma50d = sma(daily_closes[-SMA_WINDOW:]) if len(daily_closes) >= SMA_WINDOW else None
    sma50m = monthly_sma_completed(monthly_closes)
    sma20m = monthly_sma20_completed(monthly_closes)
    sma200m = monthly_sma_completed_window(monthly_closes, SMA200_MONTH_WINDOW)
    below_d = bool(sma50d is not None and close < sma50d)
    below_m = bool(sma50m is not None and close < sma50m)
    below_m20 = bool(sma20m is not None and close < sma20m)
    aligned = bool(sma50m is not None and sma20m is not None and sma50m < sma20m)
    m20_above_200 = bool(sma20m is not None and sma200m is not None and sma20m > sma200m)
    m50_above_200 = bool(sma50m is not None and sma200m is not None and sma50m > sma200m)
    below_200 = bool(sma200m is not None and close < sma200m)
    stacked = bool(
        aligned
        and (sma200m is None or (m20_above_200 and m50_above_200))
    )

    fresh_d = False
    fresh_m = False
    fresh_m20 = False
    if len(daily_closes) >= MIN_HISTORY:
        fresh_d = fresh_cross(daily_closes, FRESH_WINDOW_DAILY, daily_dates)
    if len(monthly_closes) >= MIN_HISTORY:
        fresh_m = monthly_fresh_cross(monthly_closes)
    if len(monthly_closes) >= SMA20_MONTH_WINDOW + 1:
        fresh_m20 = monthly_fresh_cross(monthly_closes, window=SMA20_MONTH_WINDOW)

    fresh = (fresh_d or fresh_m or fresh_m20) and not issues
    return {
        "ticker": ticker,
        "close": close,
        "close_date": daily[-1][0] if daily else None,
        "sma50d": sma50d,
        "sma50m": sma50m,
        "sma20m": sma20m,
        "sma200m": sma200m,
        "below_d": below_d,
        "below_m": below_m,
        "below_m20": below_m20,
        "aligned": aligned,
        "m20_above_200": m20_above_200,
        "m50_above_200": m50_above_200,
        "below_200": below_200,
        "stacked": stacked,
        "fresh_d": fresh_d,
        "fresh_m": fresh_m,
        "fresh_m20": fresh_m20,
        "fresh": fresh,
        "issues": issues,
    }


def collect(ticker: str, sealed_monthly: dict | None = None, sealed_daily: dict | None = None) -> dict:
    daily = fetch_yahoo_closes(ticker, "1d", "2y")
    monthly = fetch_yahoo_closes(ticker, "1mo", "max")
    ref_closes = fetch_stockanalysis_closes(ticker)
    alarms = drift_alarms(ticker, monthly, sealed_monthly or {}, by_month=True)
    alarms += drift_alarms(ticker, daily, sealed_daily or {}, flag_missing=False)
    return {
        "daily": daily,
        "monthly": monthly,
        "ref_closes": ref_closes,
        "drift_alarms": alarms,
    }


def collect_stock(
    ticker: str,
    sealed_month_end: dict | None = None,
    sealed_daily: dict | None = None,
) -> dict:
    daily = fetch_yahoo_closes(ticker, "1d", "10y")
    monthly = fetch_yahoo_closes(ticker, "1mo", "max")
    ref_closes = fetch_stockanalysis_closes_1y(ticker)
    series, autopsy = build_monthly_series(daily, monthly)
    alarms = drift_alarms(
        ticker,
        series,
        sealed_month_end or {},
        window_start=daily[0][0] if daily else None,
    )
    alarms += drift_alarms(ticker, daily, sealed_daily or {}, flag_missing=False)
    return {
        "daily": daily,
        "series": series,
        "autopsy": autopsy,
        "ref_closes": ref_closes,
        "drift_alarms": alarms,
    }


def evaluate_stock(
    ticker: str,
    daily: list[tuple[date, float]],
    series: list[tuple[date, float]],
    today: date,
    ref_closes: dict[date, float] | None,
    drift_alarm_list: list[str] | None = None,
) -> dict:
    issues: list[str] = []
    if drift_alarm_list:
        issues.extend(drift_alarm_list)

    if len(daily) < MIN_HISTORY:
        issues.append(f"daily history too short ({len(daily)} bars, need {MIN_HISTORY})")
    daily_dates = [d for d, _ in daily]
    if any(b <= a for a, b in zip(daily_dates, daily_dates[1:])):
        issues.append("daily dates not strictly increasing")
    if daily:
        daily_age = (today - daily[-1][0]).days
        if daily_age > MAX_DAILY_AGE_DAYS:
            issues.append(f"daily data stale ({daily_age} days old)")

    close = daily[-1][1] if daily else float("nan")
    ref_close = ref_closes.get(daily[-1][0]) if (ref_closes and daily) else None
    if ref_closes is None:
        issues.append("cross-source check unavailable (stockanalysis)")
    elif daily and ref_close is None:
        issues.append(f"cross-source bar missing for {daily[-1][0].isoformat()}")
    elif ref_close is not None and abs(close - ref_close) / ref_close > MAX_CROSS_SOURCE_DEVIATION:
        issues.append(
            f"cross-source deviation {abs(close - ref_close) / ref_close:.2%} "
            f"exceeds {MAX_CROSS_SOURCE_DEVIATION:.2%}"
        )

    series_closes = [c for _, c in series]
    sma20m = monthly_sma20_completed(series_closes)
    sma50m = monthly_sma_completed(series_closes)
    sma200m = monthly_sma_completed_window(series_closes, SMA200_MONTH_WINDOW)
    below_m20 = bool(sma20m is not None and close < sma20m)
    below_m = bool(sma50m is not None and close < sma50m)
    below_200 = bool(sma200m is not None and close < sma200m)

    rising2, rising_note = rising_check(series)
    failed, warnings, caveat200 = rule_gate(sma20m, sma50m, sma200m, close, rising2, rising_note)

    fresh_m20 = False
    if len(series_closes) >= SMA20_MONTH_WINDOW + 1:
        fresh_m20 = monthly_fresh_cross(series_closes, window=SMA20_MONTH_WINDOW)
    fresh = fresh_m20 and not issues
    return {
        "ticker": ticker,
        "close": close,
        "close_date": daily[-1][0] if daily else None,
        "sma20m": sma20m,
        "sma50m": sma50m,
        "sma200m": sma200m,
        "below_m20": below_m20,
        "below_m": below_m,
        "below_200": below_200,
        "rising2": rising2,
        "rising_note": rising_note,
        "failed": failed,
        "warnings": warnings,
        "caveat200": caveat200,
        "passing": not failed,
        "fresh_m20": fresh_m20,
        "fresh": fresh,
        "issues": issues,
    }


def failed_stock_eval(ticker: str, error: Exception) -> dict:
    return {
        "ticker": ticker,
        "close": float("nan"),
        "close_date": None,
        "sma20m": None,
        "sma50m": None,
        "sma200m": None,
        "below_m20": False,
        "below_m": False,
        "below_200": False,
        "rising2": None,
        "rising_note": "fetch failed",
        "failed": ["fetch failed"],
        "warnings": [],
        "caveat200": False,
        "passing": False,
        "fresh_m20": False,
        "fresh": False,
        "issues": [f"fetch failed: {error}"],
    }


# ---------------------------------------------------------------------------
# Recovery watch — "when it is over" alerts + ongoing-episode monitoring.
# Uses the SAME crossing state machine and de-noise gate as the ledgers
# (backtest_50sma.crossings + qualifies), so an episode is declared over
# exactly when the ledger would close it: close at/above the SMA on the
# latest completed bar, and the episode must pass the de-noise rule
# (depth <= -1% OR 2+ bars, AND span >= 60 days on monthly/weekly tiers).
# ---------------------------------------------------------------------------

RECOVERY_PREFIX = "Recovery alert:"
RECOVERY_KEY_PREFIX = "RECOVERY-KEY: "
# Same ledger window as the backtest engines (backtest_20sma.CUTOFF). Imported
# lazily below — backtest_50sma imports this module's selftest at its own top
# level, so a module-level engine import would be circular.
LEDGER_CUTOFF = date(2018, 1, 1)


def _ledger_gates():
    """Lazy import of the ledger crossing/de-noise gates (avoids import cycle)."""
    from backtest_50sma import crossings, qualifies

    return crossings, qualifies


def fresh_recoveries(events: list[dict], last_bar_date: date | None) -> list[dict]:
    """Episodes that ended exactly on the latest completed bar.

    The monitor runs after Friday's close, so an episode that ended on the
    most recent completed bar was still open at the previous run — this
    stateless rule catches the 'it is over' moment on the first run after
    the recovery bar completes. Repeats are deduped by the RECOVERY-KEY log
    on the tracking issue.
    """
    if last_bar_date is None:
        return []
    return [
        e
        for e in events
        if e["exit_date"] is not None and e["exit_date"] == last_bar_date
    ]


def qualifying_recoveries(
    events: list[dict], last_bar_date: date | None, monthly: bool = True
) -> list[dict]:
    """Fresh recoveries of episodes that PASS the de-noise rule (never noise)."""
    _, qualifies = _ledger_gates()
    hits = []
    for ep in fresh_recoveries(events, last_bar_date):
        bars = ep["below_days"] if ep["below_days"] is not None else 0
        if qualifies(ep, bars, ep.get("span_days"), monthly=monthly):
            hits.append(ep)
    return hits


def ongoing_from_events(events: list[dict]) -> list[dict]:
    """Ongoing (still-below) episodes that already pass the de-noise rule."""
    _, qualifies = _ledger_gates()
    out = []
    for ep in events:
        if ep["exit_date"] is None:
            bars = ep["below_days"] if ep["below_days"] is not None else 0
            if qualifies(ep, bars, ep.get("span_days"), monthly=True):
                out.append(ep)
    return out


def monthly_recovery_scan(
    dates: list[date], closes: list[float], windows: dict[str, int]
) -> tuple[list[tuple[str, dict]], list[tuple[str, dict]]]:
    """Fresh recoveries + ongoing episodes per ledger tier on a month-end series."""
    fresh: list[tuple[str, dict]] = []
    ongoing: list[tuple[str, dict]] = []
    if not closes:
        return fresh, ongoing
    crossings, qualifies = _ledger_gates()
    for label, window in windows.items():
        events = crossings(
            dates, closes, LEDGER_CUTOFF, last_index=len(closes) - 1, window=window
        )
        fresh.extend((label, ep) for ep in qualifying_recoveries(events, dates[-1]))
        ongoing.extend((label, ep) for ep in ongoing_from_events(events))
    return fresh, ongoing


def weekly_200w_scan(
    dates: list[date], closes: list[float]
) -> tuple[list[tuple[str, dict]], list[tuple[str, dict]]]:
    """Same scan on the weekly 200-week tier."""
    if not closes or len(closes) < SMA200_WEEK_WINDOW:
        return [], []
    crossings, qualifies = _ledger_gates()
    events = crossings(
        dates, closes, LEDGER_CUTOFF, last_index=len(closes) - 1, window=SMA200_WEEK_WINDOW
    )
    fresh = [("200w", ep) for ep in qualifying_recoveries(events, dates[-1])]
    ongoing = [("200w", ep) for ep in ongoing_from_events(events)]
    return fresh, ongoing


def episode_line(label: str, ticker: str, ep: dict) -> str:
    """One human-readable line for an ongoing or just-ended ledger episode."""
    gap_in = (ep["close"] - ep["sma"]) / ep["sma"]
    if ep["exit_date"] is None:
        return (
            f"{ticker} [{label}] STILL BELOW since {ep['date']:%a %Y-%m-%d} "
            f"(close {ep['close']:.2f} vs SMA {ep['sma']:.2f}, {gap_in:.2%}); "
            f"{ep['below_days']} bar(s) so far; deepest {ep['max_depth']:.2%} "
            f"on {ep['max_depth_date']:%a %Y-%m-%d}"
        )
    gap_out = (ep["exit_close"] - ep["exit_sma"]) / ep["exit_sma"]
    return (
        f"{ticker} [{label}] EPISODE OVER: slid below {ep['date']:%a %Y-%m-%d} "
        f"(close {ep['close']:.2f} vs SMA {ep['sma']:.2f}, {gap_in:.2%}), "
        f"recovered {ep['exit_date']:%a %Y-%m-%d} at {ep['exit_close']:.2f} "
        f"(+{gap_out:.2%} above SMA), span {ep.get('span_days')} days, "
        f"deepest {ep['max_depth']:.2%} on {ep['max_depth_date']:%a %Y-%m-%d}"
    )


def recovery_key(label: str, ticker: str, ep: dict) -> str:
    """Stable identity of an episode for exactly-once recovery alerts."""
    return f"{label}|{ticker}|{ep['date'].isoformat()}"


def alerted_recovery_keys(repo: str, token: str, tracking_number: int) -> set[str]:
    """Recovery keys already delivered, read back from the tracking issue log."""
    keys: set[str] = set()
    page = 1
    while True:
        comments = github_request(
            "GET",
            f"/repos/{repo}/issues/{tracking_number}/comments?per_page=100&page={page}",
            token,
        )
        for comment in comments:
            for line in comment.get("body", "").splitlines():
                if line.startswith(RECOVERY_KEY_PREFIX):
                    keys.add(line[len(RECOVERY_KEY_PREFIX) :].strip())
        if len(comments) < 100:
            return keys
        page += 1


def etf_section(evaluations: list[dict]) -> list[str]:
    fresh = [e for e in evaluations if e["fresh"]]
    with_issues = [e for e in evaluations if e["issues"]]
    lines = ["ETF 50-SMA weekly monitor", ""]
    lines.append(
        "Ticker | Close (date) | 20m SMA | <20m | 50m SMA | <50m | <200m | 50m<20m | 200m SMA | 20m>200m | 50m>200m | Fresh cross | Issues"
    )
    lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    for e in evaluations:
        close_date = e["close_date"].isoformat() if e["close_date"] else "n/a"
        sma20 = f"{e['sma20m']:.2f}" if e["sma20m"] is not None else "n/a"
        sma50 = f"{e['sma50m']:.2f}" if e["sma50m"] is not None else "n/a"
        sma200 = f"{e['sma200m']:.2f}" if e["sma200m"] is not None else "n/a"
        alignment = (
            ("yes" if e["aligned"] else "NO \u2014 20m BELOW 50m")
            if (e["sma20m"] is not None and e["sma50m"] is not None)
            else "n/a"
        )
        b200_20 = (
            ("yes" if e["m20_above_200"] else "NO \u2014 BELOW 200m")
            if (e["sma20m"] is not None and e["sma200m"] is not None)
            else "n/a"
        )
        b200_50 = (
            ("yes" if e["m50_above_200"] else "NO \u2014 BELOW 200m")
            if (e["sma50m"] is not None and e["sma200m"] is not None)
            else "n/a"
        )
        lines.append(
            f"{e['ticker']} | {e['close']:.2f} ({close_date}) | {sma20} | "
            f"{'YES' if e['below_m20'] else 'no'} | {sma50} | "
            f"{'YES' if e['below_m'] else 'no'} | {'YES' if e['below_200'] else 'no'} | "
            f"{alignment} | {sma200} | "
            f"{b200_20} | {b200_50} | "
            f"{'YES' if e['fresh'] else 'no'} | {', '.join(e['issues']) or '-'}"
        )
    lines.append("")
    if fresh:
        lines.append(
            "FRESH CROSSINGS: "
            + ", ".join(
                f"{e['ticker']} (20m: {e['close']:.2f} vs {e['sma20m']:.2f}; "
                f"50m: {e['close']:.2f} vs {e['sma50m']:.2f}; "
                f"50d: {e['close']:.2f} vs {e['sma50d']:.2f})"
                for e in fresh
            )
        )
    else:
        lines.append("No fresh crossings this week.")
    misaligned = [e["ticker"] for e in evaluations if e["sma20m"] is not None and e["sma50m"] is not None and not e["aligned"]]
    if misaligned:
        lines.append("")
        lines.append(
            "ALIGNMENT BREACH (20-month SMA is BELOW the 50-month SMA \u2014 rule requires 20m > 50m): "
            + ", ".join(misaligned)
        )
    above_200 = [
        e["ticker"]
        for e in evaluations
        if e["sma200m"] is not None
        and (
            e["below_200"]
            or (e["sma20m"] is not None and not e["m20_above_200"])
            or (e["sma50m"] is not None and not e["m50_above_200"])
        )
    ]
    if above_200:
        lines.append("")
        lines.append(
            "200-MONTH RULE BREACH (rule: price must be ABOVE the 200m SMA, and the "
            "20m and 50m SMAs must both be ABOVE the 200m SMA): "
            + ", ".join(above_200)
        )
    if with_issues:
        lines.append("")
        lines.append("Data-quality issues (excluded from signals):")
        for e in with_issues:
            lines.append(f"  {e['ticker']}: " + "; ".join(e["issues"]))
    lines.append("")
    lines.append(
        "Monitored: " + ", ".join(f"{t} ({TICKER_NAMES[t]})" for t in ETF_TICKERS)
    )
    return lines


def compose_email(evaluations: list[dict]) -> tuple[str, str]:
    fresh = [e for e in evaluations if e["fresh"]]
    with_issues = [e for e in evaluations if e["issues"]]
    if fresh:
        subject = "ETF weekly alert: " + ", ".join(e["ticker"] for e in fresh) + " SMA breach"
    elif with_issues:
        subject = (
            "ETF weekly check: data-quality issue on "
            + ", ".join(e["ticker"] for e in with_issues)
        )
    else:
        subject = "ETF weekly status: all clear"
    return subject, "\n".join(etf_section(evaluations))


def stock_section(stock_evals: list[dict]) -> list[str]:
    fresh = [e for e in stock_evals if e["fresh"]]
    with_issues = [e for e in stock_evals if e["issues"]]
    lines = ["Stocks weekly monitor (20m/50m/200m pass rule + 2 green bars)", ""]
    lines.append(
        "Ticker | Close (date) | 20m SMA | <20m | 50m SMA | <200m | 200m SMA | 2 green bars | Pass rule | Fresh cross | Issues"
    )
    lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    for e in stock_evals:
        close_date = e["close_date"].isoformat() if e["close_date"] else "n/a"
        sma20 = f"{e['sma20m']:.2f}" if e["sma20m"] is not None else "n/a"
        sma50 = f"{e['sma50m']:.2f}" if e["sma50m"] is not None else "n/a"
        sma200 = f"{e['sma200m']:.2f}" if e["sma200m"] is not None else "n/a"
        green = "n/a" if e["rising2"] is None else ("yes" if e["rising2"] else "NO")
        rule = "PASS" if not e["failed"] else "FAIL: " + ", ".join(e["failed"])
        if e["caveat200"]:
            rule += " (no 200m SMA yet \u2014 passes with caveat)"
        lines.append(
            f"{e['ticker']} | {e['close']:.2f} ({close_date}) | {sma20} | "
            f"{'YES' if e['below_m20'] else 'no'} | {sma50} | "
            f"{'YES' if e['below_m'] else 'no'} | {'YES' if e['below_200'] else 'no'} | "
            f"{green} | {rule} | "
            f"{'YES' if e['fresh'] else 'no'} | {', '.join(e['issues']) or '-'}"
        )
    lines.append("")
    if fresh:
        lines.append(
            "FRESH 20m CROSSINGS: "
            + ", ".join(
                f"{e['ticker']} ({e['close']:.2f} vs 20m {e['sma20m']:.2f})"
                for e in fresh
            )
        )
    else:
        lines.append("No fresh stock crossings this week.")
    removed = [e["ticker"] for e in stock_evals if e["failed"]]
    if removed:
        lines.append("")
        lines.append(
            "REMOVED FROM THE CONSOLIDATED LEDGER (price must be ABOVE the 20m > 50m > 200m "
            "SMAs and the last 2 completed monthly bars must be green): "
            + ", ".join(removed)
        )
    if with_issues:
        lines.append("")
        lines.append("Data-quality issues (excluded from signals):")
        for e in with_issues:
            lines.append(f"  {e['ticker']}: " + "; ".join(e["issues"]))
    lines.append("")
    lines.append(
        "Monitored: " + ", ".join(f"{t} ({STOCK_NAMES[t]})" for t in STOCKS)
    )
    return lines


def weekly_watch_lines(watch: list[dict]) -> list[str]:
    """Weekly intra-month price watch for ongoing monthly-tier episodes.

    INDICATIVE ONLY: the ledger mechanic is unchanged — an episode is over
    when a COMPLETED month-end close is at/above the SMA. This line just
    shows, every Friday, where the live price stands against the same
    completed-months SMA the month-end bar will be judged against.
    """
    if not watch:
        return []
    lines = [
        "",
        "Weekly price watch (indicative — official 'over' still requires the "
        "month-end close at/above the SMA):",
    ]
    for w in watch:
        gap = (w["close"] - w["sma"]) / w["sma"]
        head = (
            f"  {w['ticker']} [{w['label']}] {w['close_date']:%a %Y-%m-%d} close "
            f"{w['close']:.2f} vs {w['label']} SMA {w['sma']:.2f}: {gap:+.2%}"
        )
        if gap < 0:
            need = w["sma"] / w["close"] - 1
            lines.append(head + f" (BELOW; needs +{need:.2%} to reach the line)")
        else:
            lines.append(head + " (AT/ABOVE — awaiting the month-end confirmation bar)")
    return lines


def recovery_section(
    fresh: list[tuple[str, str, dict]],
    ongoing: list[tuple[str, str, dict]],
    weekly_watch: list[dict] | None = None,
) -> list[str]:
    lines = [
        "Recovery watch — 'it is over' alerts (20m/50m monthly + 200w weekly, de-noised)",
        "",
    ]
    if fresh:
        lines.append("EPISODE(S) OVER — close back at/above the SMA on the latest completed bar:")
        for label, ticker, ep in fresh:
            lines.append("  " + episode_line(label, ticker, ep))
    else:
        lines.append("No episode ended on the latest completed bar.")
    lines.append("")
    if ongoing:
        lines.append("Still below — monitored until over:")
        for label, ticker, ep in ongoing:
            lines.append("  " + episode_line(label, ticker, ep))
    else:
        lines.append("No verified episode is currently below its SMA.")
    lines.extend(weekly_watch_lines(weekly_watch or []))
    return lines


def compose_digest(
    etf_evals: list[dict],
    stock_evals: list[dict],
    recovery_fresh: list[tuple[str, str, dict]] | None = None,
    recovery_ongoing: list[tuple[str, str, dict]] | None = None,
    weekly_watch: list[dict] | None = None,
) -> tuple[str, str]:
    recovery_fresh = recovery_fresh or []
    recovery_ongoing = recovery_ongoing or []
    etf_fresh = [e for e in etf_evals if e["fresh"]]
    stock_fresh = [e for e in stock_evals if e["fresh"]]
    with_issues = [e for e in etf_evals + stock_evals if e["issues"]]
    if recovery_fresh:
        subject = (
            RECOVERY_PREFIX
            + " episode over: "
            + ", ".join(f"{t} [{lab}]" for lab, t, _ in recovery_fresh)
        )
    elif etf_fresh and stock_fresh:
        subject = (
            "ETF/Stocks weekly alert: "
            + ", ".join(e["ticker"] for e in etf_fresh + stock_fresh)
            + " SMA breach"
        )
    elif etf_fresh:
        subject = "ETF weekly alert: " + ", ".join(e["ticker"] for e in etf_fresh) + " SMA breach"
    elif stock_fresh:
        subject = (
            "Stocks weekly alert: "
            + ", ".join(e["ticker"] for e in stock_fresh)
            + " SMA breach"
        )
    elif with_issues:
        subject = (
            "SMA weekly check: data-quality issue on "
            + ", ".join(e["ticker"] for e in with_issues)
        )
    else:
        subject = "SMA weekly status: all clear"
    if not recovery_fresh and recovery_ongoing:
        # Make the standing watch visible from the inbox subject line.
        tickers = sorted({t for _l, t, _e in recovery_ongoing})
        # Separate, labelled clause: the watch list is unrelated to any fresh
        # breach named earlier in the subject (issue #6 read as "NVDA ... (IBM, ORCL)").
        subject += (
            f" | Recovery watch: {len(recovery_ongoing)} episode(s) still below SMA"
            f" ({', '.join(tickers)})"
        )
    body = "\n".join(
        etf_section(etf_evals)
        + [""]
        + stock_section(stock_evals)
        + [""]
        + recovery_section(recovery_fresh, recovery_ongoing, weekly_watch)
    )
    return subject, body


def send_email(subject: str, body: str) -> None:
    address = os.environ["GMAIL_ADDRESS"]
    password = os.environ["GMAIL_APP_PASSWORD"]
    # RECIPIENT may be a single address or a comma-separated list
    # (e.g. "a@gmail.com, b@yahoo.com") — EmailMessage handles both.
    recipient = os.environ.get("RECIPIENT", address)
    message = EmailMessage()
    message["From"] = address
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)
    context = ssl.create_default_context()

    def send_once() -> None:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(address, password)
            server.send_message(message)

    smtp_send_with_retry(send_once)


TRACKING_TITLE = "ETF 50-SMA weekly monitor log"


def github_request(method: str, path: str, token: str, payload: dict | None = None) -> dict:
    request = urllib.request.Request(
        f"https://api.github.com{path}",
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
        },
        method=method,
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read().decode()
    return json.loads(raw) if raw else {}


def list_open_issues(repo: str, token: str) -> list[dict]:
    issues = github_request(
        "GET", f"/repos/{repo}/issues?state=open&per_page=100", token
    )
    return [i for i in issues if "pull_request" not in i]


ALERT_PREFIXES = (
    "ETF weekly alert:",
    "Stocks weekly alert:",
    "ETF/Stocks weekly alert:",
    "Recovery alert:",
)


def alert_prefix(subject: str) -> str | None:
    for prefix in ALERT_PREFIXES:
        if subject.startswith(prefix):
            return prefix
    return None


def deliver_github(subject: str, body: str) -> None:
    token = os.environ["GITHUB_TOKEN"]
    repo = os.environ["GITHUB_REPOSITORY"]
    prefix = alert_prefix(subject)
    # Recovery subjects are handled by deliver_recovery_alert() (deduped by
    # RECOVERY-KEY); the digest must not create a duplicate alert issue.
    if prefix and not subject.startswith(RECOVERY_PREFIX):
        alert_title = ("ALERT:" + subject[len(prefix):]).strip()
        existing = {i["title"] for i in list_open_issues(repo, token)}
        if alert_title not in existing:
            github_request(
                "POST",
                f"/repos/{repo}/issues",
                token,
                {"title": alert_title, "body": body},
            )
            print(f"opened alert issue: {alert_title}")
    issues = list_open_issues(repo, token)
    tracking = next((i for i in issues if i["title"] == TRACKING_TITLE), None)
    entry = f"**{subject}**\n\n{body}"
    if tracking is None:
        github_request(
            "POST",
            f"/repos/{repo}/issues",
            token,
            {"title": TRACKING_TITLE, "body": entry},
        )
        print("created tracking issue with first digest")
    else:
        github_request(
            "POST",
            f"/repos/{repo}/issues/{tracking['number']}/comments",
            token,
            {"body": entry},
        )
        print(f"commented digest on issue #{tracking['number']}")


def deliver_recovery_alert(
    events: list[tuple[str, str, dict]],
) -> list[tuple[str, str, dict]]:
    """Deliver the 'it is over' alert exactly once per episode.

    Dedupe: each delivered alert logs a RECOVERY-KEY line on the tracking
    issue; keys already present are skipped. Returns the events that were
    newly delivered.
    """
    token = os.environ["GITHUB_TOKEN"]
    repo = os.environ["GITHUB_REPOSITORY"]
    issues = list_open_issues(repo, token)
    tracking = next((i for i in issues if i["title"] == TRACKING_TITLE), None)
    seen = alerted_recovery_keys(repo, token, tracking["number"]) if tracking else set()
    pending = [
        (label, ticker, ep)
        for label, ticker, ep in events
        if recovery_key(label, ticker, ep) not in seen
    ]
    if not pending:
        print("recovery: no new episodes ended (already alerted)")
        return []
    subject = (
        RECOVERY_PREFIX
        + " episode over: "
        + ", ".join(f"{t} [{lab}]" for lab, t, _ in pending)
    )
    lines = [
        "The following SMA ledger episodes are OVER — the close is back at or "
        "above the SMA on the latest completed bar:",
        "",
    ]
    for label, ticker, ep in pending:
        lines.append("- " + episode_line(label, ticker, ep))
        lines.append(f"  {RECOVERY_KEY_PREFIX}{recovery_key(label, ticker, ep)}")
    body = "\n".join(lines)
    alert_title = ("ALERT:" + subject[len(RECOVERY_PREFIX) :]).strip()
    existing = {i["title"] for i in list_open_issues(repo, token)}
    if alert_title not in existing:
        github_request(
            "POST", f"/repos/{repo}/issues", token, {"title": alert_title, "body": body}
        )
        print(f"opened recovery alert issue: {alert_title}")
    issues = list_open_issues(repo, token)
    tracking = next((i for i in issues if i["title"] == TRACKING_TITLE), None)
    if tracking is None:
        github_request(
            "POST", f"/repos/{repo}/issues", token, {"title": TRACKING_TITLE, "body": body}
        )
        print("created tracking issue with first recovery alert")
    else:
        github_request(
            "POST",
            f"/repos/{repo}/issues/{tracking['number']}/comments",
            token,
            {"body": body},
        )
        print(f"logged recovery on issue #{tracking['number']}")
    return pending


def selftest() -> int:
    from datetime import timedelta

    day = date(2026, 11, 27)

    def series(closes: list[float]) -> list[tuple[date, float]]:
        return [(day - timedelta(days=len(closes) - 1 - i), c) for i, c in enumerate(closes)]

    deep_one_bar = series([100.0] * 58 + [95.0])
    standing_below = series([100.0] * 10 + [100.0 - 0.2 * i for i in range(1, 50)])
    shallow_one_bar = series([100.0] * 58 + [99.5])
    shallow_two_bars = series([100.0] * 57 + [99.5, 99.4])
    short_span_four_bars = series([100.0] * 55 + [99.5, 99.4, 99.3, 99.2])
    persistent_cross = series([100.0] * 54 + [99.9, 99.5, 99.4, 99.3, 99.2])
    monthly = [
        (day - timedelta(days=30 * (50 - i)), 40.0) for i in range(50)
    ] + [(day, 39.0)]

    deep = evaluate_ticker("TEST", deep_one_bar, monthly, day, {day: 95.0})
    assert deep["below_d"], "expected below 50d SMA"
    assert not deep["fresh_d"], "episode under 4 bars must not alert even when deep"
    standing = evaluate_ticker("TEST2", standing_below, monthly, day, None)
    assert standing["below_d"], "expected standing below 50d SMA"
    assert not standing["fresh_d"], "standing-below must not be a fresh cross"
    assert standing["issues"], "cross-source unavailable must be an issue"
    assert not standing["fresh"], "issues must disqualify signals"
    shallow1 = evaluate_ticker("TEST3", shallow_one_bar, monthly, day, {day: 99.5})
    assert not shallow1["fresh_d"], "shallow one-bar wiggle must not alert"
    shallow2 = evaluate_ticker("TEST4", shallow_two_bars, monthly, day, {day: 99.4})
    assert not shallow2["fresh_d"], "two-bar cross must not alert"
    shortspan = evaluate_ticker("TEST5", short_span_four_bars, monthly, day, {day: 99.2})
    assert not shortspan["fresh_d"], "4 bars with a 3-day span must not alert"
    persistent = evaluate_ticker("TEST6", persistent_cross, monthly, day, {day: 99.2})
    assert persistent["fresh_d"], "4+ bars over a 4+ day span must alert"
    assert persistent["fresh_m20"], "fresh deep 20m crossing must alert"
    assert not persistent["below_m20"], "daily close above the 20m SMA must not be flagged"
    assert not persistent["aligned"], "flat 40s SMAs must not count as 50m < 20m"
    rising = series([100.0] * 58)
    rising_monthly = [
        (day - timedelta(days=30 * (50 - i)), 40.0 + i) for i in range(50)
    ] + [(day, 90.0 + 50)]
    bull = evaluate_ticker("TEST7", rising, rising_monthly, day, {day: 100.0})
    assert bull["aligned"], "rising market must keep the 50m SMA below the 20m SMA"
    assert not bull["below_m20"], "price 100 above the 20m SMA must not be flagged"
    assert not bull["fresh"], "no crossing in a clean uptrend"
    long_monthly = [
        (day - timedelta(days=30 * (210 - i)), 40.0 if i < 190 else 40.0 + 4.0 * (i - 190))
        for i in range(210)
    ] + [(day, 150.0)]
    stack = evaluate_ticker("TEST8", series([150.0] * 58), long_monthly, day, {day: 150.0})
    assert stack["sma200m"] is not None, "210 monthly bars must yield a 200m SMA"
    assert stack["m20_above_200"], "20m SMA (78) must sit above the 200m SMA (~43.8) in this fixture"
    assert stack["m50_above_200"], "50m SMA (~55.2) must sit above the 200m SMA (~43.8) in this fixture"
    assert stack["aligned"], "fixture keeps 50m < 20m"
    assert stack["stacked"], "full stack (20m>50m, both above 200m) must hold"
    assert not stack["below_200"], "live close 150 above the ~44 200m SMA must not flag"
    flat_monthly = [(day - timedelta(days=30 * (210 - i)), 40.0) for i in range(210)] + [(day, 39.0)]
    flat = evaluate_ticker("TEST9", series([39.0] * 58), flat_monthly, day, {day: 39.0})
    assert flat["sma200m"] is not None and not flat["stacked"], "flat 40s must fail the 200m rule"
    assert not flat["m20_above_200"] and not flat["m50_above_200"], "flat 40s have 20m/50m not above 200m"
    assert flat["below_200"], "close 39 below the 40 200m SMA must flag below_200"
    subject, _ = compose_email([persistent, standing])
    assert subject.startswith("ETF weekly alert:"), subject
    subject2, _ = compose_email([standing])
    assert subject2.startswith("ETF weekly check:"), subject2

    assert rule_gate(110.0, 100.0, 90.0, 120.0) == ([], [], False)
    below20 = rule_gate(110.0, 100.0, 90.0, 105.0)
    assert below20[0] == ["price below 20m SMA"] and not below20[2], below20
    below200 = rule_gate(110.0, 100.0, 90.0, 85.0)
    assert "price below 200m SMA" in below200[0] and not below200[2], below200
    caveat = rule_gate(110.0, 100.0, None, 120.0)
    assert caveat[2] and "price below" not in caveat[0], caveat
    disorder = rule_gate(90.0, 100.0, 95.0, 120.0)
    assert "20m SMA below 50m SMA" in disorder[0] and "20m SMA below 200m SMA" in disorder[0], disorder
    assert disorder[1] == [], disorder
    assert rule_gate(120.0, 100.0, 95.0, 130.0) == ([], [], False)
    not_green = rule_gate(110.0, 100.0, 90.0, 120.0, False, "last 2 monthly bars not both green")
    assert any("green" in f for f in not_green[0]), not_green
    insufficient = rule_gate(None, None, None, 100.0)
    assert insufficient[0] == ["insufficient history (< 21 monthly bars)"], insufficient

    utc_today = datetime.now(timezone.utc).date()
    stock_live = utc_today
    green_series = [
        (utc_today - timedelta(days=30 * (60 - i)), 40.0 + i)
        for i in range(60)
    ] + [(stock_live, 100.0 + 1)]
    rising2, note = rising_check(green_series)
    assert rising2 is True, (rising2, note)
    red_series = [
        (utc_today - timedelta(days=30 * (62 - i)), 40.0 + i)
        for i in range(60)
    ] + [
        (utc_today - timedelta(days=60), 102.0),
        (utc_today - timedelta(days=30), 101.0),
        (stock_live, 101.5),
    ]
    rising2_red, _ = rising_check(red_series)
    assert rising2_red is False, "two falling completed bars must fail the rising check"
    short_series = [(utc_today - timedelta(days=30 * (2 - i)), 40.0 + i) for i in range(2)] + [(stock_live, 43.0)]
    rising2_short, note_short = rising_check(short_series)
    assert rising2_short is None and "insufficient" in note_short

    bull_monthly = [
        (utc_today - timedelta(days=30 * (60 - i)), 40.0 + i)
        for i in range(60)
    ] + [(stock_live, 101.0)]
    bull_daily = [(utc_today - timedelta(days=59 - i), 90.0 + i) for i in range(59)] + [(stock_live, 101.0)]
    bull = evaluate_stock("TSTB", bull_daily, bull_monthly, utc_today, {stock_live: 101.0})
    assert bull["passing"], bull["failed"]
    assert bull["caveat200"], "60 monthly bars cannot produce a 200m SMA"
    assert not bull["fresh_m20"] and not bull["fresh"], "a clean uptrend must not alert"
    assert bull["rising2"] is True

    flat_monthly = [
        (utc_today - timedelta(days=30 * (60 - i)), 40.0)
        for i in range(60)
    ] + [(stock_live, 39.0)]
    flat_daily = [(utc_today - timedelta(days=59 - i), 40.0) for i in range(59)] + [(stock_live, 39.0)]
    broken = evaluate_stock("TSTC", flat_daily, flat_monthly, utc_today, {stock_live: 39.0})
    assert broken["below_m20"] and broken["below_m"], "close 39 below the 40 SMAs must flag"
    assert not broken["passing"], "price below the stack must fail the pass rule"
    assert broken["fresh_m20"], "deep one-month 20m crossing must be a fresh alert"
    assert broken["fresh"], "no data issues in the fixture, so the crossing must alert"

    digest_subject, digest_body = compose_digest([persistent], [broken, bull])
    assert digest_subject.startswith("ETF/Stocks weekly alert:"), digest_subject
    assert "Stocks weekly monitor" in digest_body and "ETF 50-SMA weekly monitor" in digest_body
    digest_subject2, _ = compose_digest([persistent], [bull])
    assert digest_subject2.startswith("ETF weekly alert:"), digest_subject2
    digest_subject3, _ = compose_digest([], [broken])
    assert digest_subject3.startswith("Stocks weekly alert:"), digest_subject3
    assert alert_prefix("Stocks weekly alert: X") == "Stocks weekly alert:"
    assert alert_prefix("ETF weekly alert: X") == "ETF weekly alert:"
    assert alert_prefix("ETF/Stocks weekly alert: X") == "ETF/Stocks weekly alert:"
    assert alert_prefix("Recovery alert: X") == "Recovery alert:"
    assert alert_prefix("SMA weekly status: all clear") is None

    # --- recovery watch ("when it is over") ---
    def ep(start: date, exit_day, close: float, sma: float,
           bars: int, span, exit_close=None, exit_sma=None) -> dict:
        return {
            "date": start, "close": close, "sma": sma,
            "below_days": bars, "exit_date": exit_day,
            "exit_close": exit_close, "exit_sma": exit_sma,
            "span_days": span, "max_depth": -0.05,
            "max_depth_date": start,
        }

    deep = ep(day - timedelta(days=91), day, 95.0, 100.0, 3, 91, 101.0, 100.0)
    older = ep(day - timedelta(days=200), day - timedelta(days=30), 95.0, 100.0, 3, 170, 101.0, 100.0)
    assert len(fresh_recoveries([deep, older], day)) == 1, "only the episode that ended on the latest bar is fresh"
    assert fresh_recoveries([older], day) == [], "an episode that ended weeks ago must not re-alert"
    assert fresh_recoveries([deep], None) == [], "no bars -> no recoveries"
    open_ep = ep(day - timedelta(days=91), None, 95.0, 100.0, 3, 91)
    assert fresh_recoveries([open_ep], day) == [], "ongoing episodes have not recovered yet"
    assert ongoing_from_events([open_ep, deep]) == [open_ep], "open qualifying episode is monitored until over"
    assert qualifying_recoveries([deep], day) == [deep], "deep + 91d span recovery passes de-noise"
    noise_span = ep(day - timedelta(days=30), day, 99.8, 100.0, 3, 30, 100.2, 100.0)
    assert qualifying_recoveries([noise_span], day) == [], "span < 60 days is noise -> no 'over' alert"
    shallow = ep(day - timedelta(days=91), day, 99.8, 100.0, 1, 91, 100.2, 100.0)
    assert qualifying_recoveries([shallow], day) == [], "1 bar at -0.2% depth is noise -> no 'over' alert"
    subj_r, body_r = compose_digest([], [], [("20m", "ORCL", deep)], [("20m", "IBM", open_ep)])
    assert subj_r.startswith("Recovery alert:"), subj_r
    assert "EPISODE OVER" in body_r and "STILL BELOW" in body_r
    line = episode_line("20m", "ORCL", deep)
    assert "EPISODE OVER" in line and "2026-11-27" in line, line

    # --- weekly price watch (indicative, mechanic unchanged) ---
    watch = [
        {"ticker": "ORCL", "label": "20m", "close_date": day, "close": 146.55, "sma": 188.19},
        {"ticker": "XLP", "label": "50m", "close_date": day, "close": 92.0, "sma": 78.20},
    ]
    wlines = weekly_watch_lines(watch)
    assert any("BELOW" in l and "+27.94%" not in l and "needs +" in l for l in wlines), wlines
    assert any("AT/ABOVE" in l for l in wlines), wlines
    below = [l for l in wlines if "BELOW" in l][0]
    need = 188.19 / 146.55 - 1
    assert f"needs +{need:.2%}" in below, below
    assert weekly_watch_lines([]) == [], "no watch entries -> no lines"
    subj_w, body_w = compose_digest([], [], [], [("20m", "ORCL", open_ep)], watch)
    assert "| Recovery watch: 1 episode(s) still below SMA (ORCL)" in subj_w, subj_w
    assert "Weekly price watch" in body_w and "month-end close at/above" in body_w

    # --- daily instant-alert gating ---
    assert should_notify(True, False), "Friday always sends the full digest"
    assert should_notify(False, True), "a fresh recovery/crossing emails immediately"
    assert not should_notify(False, False), "a quiet Mon-Thu run stays silent"
    print("selftest: all checks passed")
    return 0


def should_notify(friday: bool, has_news: bool) -> bool:
    """Daily-run email gate: Friday always reports; other days only on news.

    The workflow runs every weekday after the US close. A Mon-Thu run has
    nothing new most days — emailing then would be spam. But an episode
    recovery can only be confirmed on the evening its confirming bar
    completes (month-end for 20m/50m, Friday close for 200w), so the daily
    run after that bar must email IMMEDIATELY instead of waiting for
    Friday. Friday keeps the full digest + ledger report.
    """
    return friday or has_news


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    dry_run = bool(os.environ.get("DRY_RUN"))
    has_github = bool(os.environ.get("GITHUB_TOKEN") and os.environ.get("GITHUB_REPOSITORY"))
    has_gmail = bool(os.environ.get("GMAIL_ADDRESS") and os.environ.get("GMAIL_APP_PASSWORD"))
    if not dry_run and not has_github and not has_gmail:
        print(
            "No delivery configured: set GITHUB_TOKEN+GITHUB_REPOSITORY (Actions "
            "provide these automatically) or GMAIL_ADDRESS+GMAIL_APP_PASSWORD."
        )
        return 1
    today = datetime.now(timezone.utc).date()
    baseline = load_baseline()
    sealed_monthly = baseline.get("yahoo_monthly", {})
    sealed_month_end = baseline.get("month_end", {})
    sealed_daily = baseline.get("daily", {})
    evaluations = []
    recovery_fresh: list[tuple[str, str, dict]] = []
    recovery_ongoing: list[tuple[str, str, dict]] = []
    weekly_watch: list[dict] = []
    monthly_windows = {"20m": SMA20_MONTH_WINDOW, "50m": 50}

    def register_watch(
        ticker: str,
        ongoing: list[tuple[str, dict]],
        daily: list[tuple[date, float]],
        m_closes: list[float],
    ) -> None:
        """Weekly intra-month price watch for tickers with ongoing monthly episodes."""
        if not ongoing or not daily:
            return
        close_date, close = daily[-1]
        for label, _ep in ongoing:
            sma_c = monthly_sma_completed_window(m_closes, monthly_windows[label])
            if sma_c is None:
                continue
            weekly_watch.append(
                {
                    "ticker": ticker,
                    "label": label,
                    "close_date": close_date,
                    "close": close,
                    "sma": sma_c,
                }
            )
    for ticker in ETF_TICKERS:
        try:
            data = collect(ticker, sealed_monthly.get(ticker), sealed_daily.get(ticker))
        except (OSError, KeyError, IndexError, ValueError) as error:
            evaluations.append(
                {
                    "ticker": ticker,
                    "close": float("nan"),
                    "close_date": None,
                    "sma50d": None,
                    "sma50m": None,
                    "sma20m": None,
                    "sma200m": None,
                    "below_d": False,
                    "below_m": False,
                    "below_m20": False,
                    "aligned": False,
                    "m20_above_200": False,
                    "m50_above_200": False,
                    "below_200": False,
                    "stacked": False,
                    "fresh_d": False,
                    "fresh_m": False,
                    "fresh_m20": False,
                    "fresh": False,
                    "issues": [f"fetch failed: {error}"],
                }
            )
            continue
        evaluations.append(
            evaluate_ticker(
                ticker,
                data["daily"],
                data["monthly"],
                today,
                data["ref_closes"],
                drift_alarm_list=data["drift_alarms"],
            )
        )
        for alarm in data["drift_alarms"]:
            print(f"DRIFT ALARM: {alarm}")
        if not data["drift_alarms"]:
            series_raw, _ = build_monthly_series(data["daily"], data["monthly"])
            series_m = merged_with_seal(
                sealed_month_end.get(ticker, {}), series_raw, monthly=True
            )
            m_dates = [d for d, _ in series_m]
            m_closes = [c for _, c in series_m]
            fresh, ongoing = monthly_recovery_scan(m_dates, m_closes, monthly_windows)
            recovery_fresh.extend((label, ticker, ep) for label, ep in fresh)
            recovery_ongoing.extend((label, ticker, ep) for label, ep in ongoing)
            register_watch(ticker, ongoing, data["daily"], m_closes)

    stock_evaluations = []
    for ticker in STOCKS:
        try:
            data = collect_stock(ticker, sealed_month_end.get(ticker), sealed_daily.get(ticker))
        except (OSError, KeyError, IndexError, ValueError) as error:
            stock_evaluations.append(failed_stock_eval(ticker, error))
            continue
        stock_evaluations.append(
            evaluate_stock(
                ticker,
                data["daily"],
                data["series"],
                today,
                data["ref_closes"],
                drift_alarm_list=data["drift_alarms"],
            )
        )
        for alarm in data["drift_alarms"]:
            print(f"DRIFT ALARM: {alarm}")
        for line in data["autopsy"]:
            print(f"AUTOPSY: {ticker}: {line}")
        if not data["drift_alarms"]:
            series_m = merged_with_seal(
                sealed_month_end.get(ticker, {}), data["series"], monthly=True
            )
            m_dates = [d for d, _ in series_m]
            m_closes = [c for _, c in series_m]
            fresh, ongoing = monthly_recovery_scan(m_dates, m_closes, monthly_windows)
            recovery_fresh.extend((label, ticker, ep) for label, ep in fresh)
            recovery_ongoing.extend((label, ticker, ep) for label, ep in ongoing)
            register_watch(ticker, ongoing, data["daily"], m_closes)

    # 200-week tier: weekly series from the 20y daily fetch, sealed-merged,
    # same crossings/de-noise gate as backtest_200w.py.
    for ticker in tuple(ETF_TICKERS) + tuple(STOCKS):
        try:
            daily = fetch_yahoo_closes(ticker, "1d", "20y")
            weekly = fetch_yahoo_closes(ticker, "1wk", "20y")
        except (OSError, KeyError, IndexError, ValueError) as error:
            print(f"recovery 200w fetch failed for {ticker}: {error}")
            continue
        daily_raw = daily
        daily = merged_with_seal(sealed_daily.get(ticker, {}), daily)
        w_series, _ = build_weekly_series(daily, weekly)
        w_completed = completed_weeks(w_series)
        w_dates = [d for d, _ in w_completed]
        w_closes = [c for _, c in w_completed]
        alarms = drift_alarms(ticker, daily_raw, sealed_daily.get(ticker, {}), flag_missing=False)
        if alarms:
            for alarm in alarms:
                print(f"DRIFT ALARM: {alarm}")
            continue
        fresh, ongoing = weekly_200w_scan(w_dates, w_closes)
        recovery_fresh.extend((label, ticker, ep) for label, ep in fresh)
        recovery_ongoing.extend((label, ticker, ep) for label, ep in ongoing)

    friday = bool(os.environ.get("FRIDAY")) or today.weekday() == 4
    has_news = bool(recovery_fresh) or any(
        e["fresh"] for e in evaluations + stock_evaluations
    )
    if not should_notify(friday, has_news):
        print(
            "daily check: no fresh crossings and no episode ended on the "
            "latest bar — silent (no email); Friday sends the full digest"
        )
        return 0

    subject, body = compose_digest(
        evaluations, stock_evaluations, recovery_fresh, recovery_ongoing, weekly_watch
    )
    if dry_run:
        print("DRY RUN — delivery target: " + ("GitHub issues" if has_github else "Gmail" if has_gmail else "stdout"))
        print(subject)
        print(body)
        return 0
    delivered = False
    if has_gmail:
        try:
            send_email(subject, body)
            print("emailed digest to " + os.environ.get("RECIPIENT", os.environ["GMAIL_ADDRESS"]))
            delivered = True
        except Exception as exc:
            # A Gmail failure must never swallow the GitHub delivery below —
            # the digest/alerts still go to the tracking issue.
            print(
                f"GMAIL SEND FAILED ({type(exc).__name__}: {exc}) — "
                "continuing with GitHub issue delivery"
            )
    if has_github:
        deliver_github(subject, body)
        delivered = True
    if not delivered:
        send_email(subject, body)
    if has_github and recovery_fresh:
        deliver_recovery_alert(recovery_fresh)
    print(f"delivered: {subject}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
