"""20-month SMA episode ledger for the user's attached stocks.

Same episode-ledger format as the 50-month ETF ledger: a crossing is a
month-end close falling below its 20-month SMA after being at or above it on
the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+
month-ends. Current status uses the completed-months convention
(fmean of the last 20 completed month-end closes, excluding the live month),
the convention verified against the user's TradingView screenshots.

Forensic data rule: the month-end series is built from the Yahoo DAILY series
(the same series every date, span and recovered column is derived from), not
from Yahoo's monthly bars. Yahoo's monthly series for stocks was autopsied and
found unreliable (duplicate months, closes belonging to other dates), so it is
used only for months older than daily coverage, and every overlapping bar is
cross-checked against the daily-derived month-end close.
"""

import sys
from datetime import date
from statistics import fmean

from backtest_50sma import (
    audit_series,
    crossings,
    fetch_stockanalysis_closes,
    fetch_yahoo_closes,
    monthly_sma_completed_window,
    qualifies,
)
from drift_guard import (
    completed_months,
    drift_alarms,
    load as load_baseline,
    verify_ref,
)
from etf_sma_monitor import ETF_TICKERS, TICKER_NAMES

WINDOW = 20
CUTOFF = date(2018, 1, 1)
LEDGER_2024_START = date(2024, 1, 1)
FORWARD_START = date(2026, 11, 29)
OVERLAP_MAX_DEVIATION = 0.005

STOCKS = (
    "AAPL", "AMAT", "AMD", "ANET", "AVGO", "CRWD", "CSCO", "DELL",
    "IBM", "LRCX", "MSFT", "MU", "NVDA", "ORCL", "PLTR", "SKHY",
    "TSM", "TXN",
)

STOCK_NAMES = {
    "AAPL": "Apple Inc.",
    "AMAT": "Applied Materials Inc.",
    "AMD": "Advanced Micro Devices Inc.",
    "ANET": "Arista Networks Inc.",
    "AVGO": "Broadcom Inc.",
    "CRWD": "CrowdStrike Holdings Inc.",
    "CSCO": "Cisco Systems Inc.",
    "DELL": "Dell Technologies Inc.",
    "IBM": "International Business Machines Corp.",
    "LRCX": "Lam Research Corp.",
    "MSFT": "Microsoft Corp.",
    "MU": "Micron Technology Inc.",
    "NVDA": "NVIDIA Corp.",
    "ORCL": "Oracle Corp.",
    "PLTR": "Palantir Technologies Inc.",
    "SKHY": "SKHY (as provided by user)",
    "TSM": "Taiwan Semiconductor Manufacturing ADR",
    "TXN": "Texas Instruments Inc.",
}

HEADER = "Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
SEP = "--- | --- | --- | --- | --- | --- | --- | --- | --- | ---"
HEADER_50 = "Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
SEP_50 = "--- | --- | --- | --- | --- | --- | --- | --- | --- | ---"
NOISE_HEADER = "Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
NOISE_SEP = "--- | --- | --- | --- | --- | --- | --- | --- | ---"


def month_end_map(daily: list[tuple[date, float]]) -> dict[tuple[int, int], tuple[date, float]]:
    month_end: dict[tuple[int, int], tuple[date, float]] = {}
    for d, c in daily:
        key = (d.year, d.month)
        if key not in month_end or d > month_end[key][0]:
            month_end[key] = (d, c)
    return month_end


def build_monthly_series(
    daily: list[tuple[date, float]],
    monthly: list[tuple[date, float]],
) -> tuple[list[tuple[date, float]], list[str]]:
    """Authoritative month-end close series.

    Daily-derived month-end closes win wherever daily data exists; Yahoo
    monthly bars fill only the older history. Every Yahoo monthly bar inside
    daily coverage is cross-checked against the daily-derived month-end close
    and deviations are reported as an autopsy.
    """
    month_end = month_end_map(daily)
    yahoo_by_key: dict[tuple[int, int], tuple[date, float]] = {}
    duplicate_months: list[tuple[int, int]] = []
    for d, c in monthly:
        key = (d.year, d.month)
        if key in yahoo_by_key:
            duplicate_months.append(key)
        yahoo_by_key[key] = (d, c)

    autopsy: list[str] = []
    if duplicate_months:
        uniq = sorted(set(duplicate_months))
        sample = ", ".join(f"{y}-{m:02d}" for y, m in uniq[:8])
        autopsy.append(
            f"yahoo monthly series has {len(duplicate_months)} extra bar(s) in "
            f"already-seen months (e.g. {sample}) — not one bar per month; "
            "excluded in favour of daily-derived month-ends"
        )
    overlap_total = 0
    overlap_bad = 0
    examples: list[str] = []
    for key in sorted(yahoo_by_key):
        if key not in month_end:
            continue
        md, mc = yahoo_by_key[key]
        dd, dc = month_end[key]
        overlap_total += 1
        deviation = abs(mc - dc) / dc
        if deviation > OVERLAP_MAX_DEVIATION:
            overlap_bad += 1
            if len(examples) < 6:
                examples.append(
                    f"{md.isoformat()} yahoo {mc:.2f} vs daily month-end {dc:.2f} ({deviation:.2%})"
                )
    if overlap_total:
        line = (
            f"yahoo monthly vs daily-derived month-end overlap: "
            f"{overlap_bad}/{overlap_total} bars deviate > "
            f"{OVERLAP_MAX_DEVIATION:.1%}"
        )
        if examples:
            line += " (e.g. " + "; ".join(examples) + ")"
        autopsy.append(line)

    first_daily_key = min(month_end)
    series: list[tuple[date, float]] = []
    for key in sorted(yahoo_by_key):
        if key < first_daily_key:
            md, mc = yahoo_by_key[key]
            series.append((md, mc))
    for key in sorted(month_end):
        dd, dc = month_end[key]
        series.append((dd, dc))
    return series, autopsy


def monthly_sma20_completed(closes: list[float]) -> float | None:
    if len(closes) < WINDOW + 1:
        return None
    return fmean(closes[-(WINDOW + 1) : -1])


def rising_check(
    series: list[tuple[date, float]],
) -> tuple[bool | None, str]:
    """Last 2 completed monthly bars both green (each above the prior one).

    Uses completed months only (the live month's close changes daily and
    would make the gate non-deterministic). Returns (None, note) when there
    is not enough completed history.
    """
    comp = completed_months(series)
    closes = [c for _, c in comp]
    if len(closes) < 3:
        return None, (
            f"insufficient completed months for the 2-bar rising check ({len(closes)})"
        )
    if closes[-1] > closes[-2] > closes[-3]:
        return True, ""
    chg1 = (closes[-1] - closes[-2]) / closes[-2]
    chg2 = (closes[-2] - closes[-3]) / closes[-3]
    return False, f"last 2 monthly bars not both green ({chg2:+.2%} then {chg1:+.2%})"


def rule_gate(
    sma20: float | None,
    sma50: float | None,
    sma200: float | None,
    close: float,
    rising2: bool | None = True,
    rising_note: str = "",
) -> tuple[list[str], list[str], bool]:
    """Evaluate the pass rule for one ticker.

    The removal trigger is the PRICE: it must be ABOVE the 20m, 50m and 200m
    SMAs of the 20m > 50m > 200m stack. The stocks ledgers additionally pass
    rising2/rising_note from rising_check(): the last 2 completed monthly
    bars must be rising (green). Failing either (or insufficient history)
    removes the ticker from the consolidated analysis. SMA-vs-SMA ordering
    violations (20m below 50m, 20m/50m below 200m) are warnings only — they
    do not remove a ticker whose price is above all three SMAs. A missing
    200m SMA (young listing) passes with a caveat instead of failing.
    Callers that omit rising2 get the price-only gate (ETF ledgers).

    Returns (failed_conditions, ordering_warnings, caveat_200_missing).
    """
    failed: list[str] = []
    warnings: list[str] = []
    if sma20 is None:
        return [f"insufficient history (< {WINDOW + 1} monthly bars)"], [], False
    if not (close > sma20):
        failed.append("price below 20m SMA")
    if sma50 is None:
        failed.append("insufficient history for 50m SMA (< 51 monthly bars)")
    elif not (close > sma50):
        failed.append("price below 50m SMA")
    if rising2 is False:
        failed.append(rising_note)
    elif rising2 is None:
        failed.append(rising_note)
    if sma200 is None:
        return failed, warnings, True
    if not (close > sma200):
        failed.append("price below 200m SMA")
    if sma50 is not None:
        if not (sma20 > sma50):
            warnings.append("20m SMA below 50m SMA")
        if not (sma50 > sma200):
            warnings.append("50m SMA below 200m SMA")
    if not (sma20 > sma200):
        warnings.append("20m SMA below 200m SMA")
    return failed, warnings, False


def emit_removed_section(
    out: list[str],
    removed: list[str],
    passing: list[str],
    rule_detail: dict[str, tuple[str, str, list[str], list[str], bool]],
) -> None:
    out.append(
        "## Removed from analysis \u2014 FAILED the pass rule "
        "(price above 20m > 50m > 200m + last 2 monthly bars green)"
    )
    out.append("")
    out.append(
        "Pass rule: the PRICE must be ABOVE the 20-month, 50-month and "
        "200-month SMAs of the 20m > 50m > 200m stack, AND the last 2 "
        "completed monthly bars must be rising (green). A ticker failing "
        "either is REMOVED from every consolidated table below until it "
        "passes again; its per-ticker section keeps the full history. "
        "SMA-ordering deviations (20m/50m vs 200m) are reported as warnings "
        "but do not remove a ticker whose price is above all three."
    )
    out.append("")
    out.append("Ticker | As of | Close | Failed conditions")
    out.append("--- | --- | --- | ---")
    for ticker in removed:
        as_of, close_txt, failed, _, _ = rule_detail.get(
            ticker, ("\u2014", "\u2014", ["no data \u2014 excluded (fail-closed)"])
        )
        out.append(f"{ticker} | {as_of} | {close_txt} | {'; '.join(failed)}")
    out.append("")
    warned = [
        (t, rule_detail[t][3]) for t in passing
        if rule_detail.get(t) and rule_detail[t][3]
    ]
    if warned:
        out.append(
            "Stack warnings (price above all three SMAs — NOT removed):"
        )
        out.append("")
        for ticker, w in warned:
            out.append(f"- {ticker}: {'; '.join(w)}")
        out.append("")
    caveat = [
        t for t in passing
        if rule_detail.get(t) and rule_detail[t][4]
    ]
    if caveat:
        out.append(
            f"Passing with caveat (200m SMA not yet defined — young listing, "
            f"included on price > 20m > 50m): {', '.join(caveat)}."
        )
    else:
        out.append(
            f"Passing (included in all consolidated tables): {', '.join(passing)}."
        )
    out.append("")


def etf_joint_recovery_anchor() -> tuple[date | None, list[str]]:
    """Date when ALL 9 ETFs had recovered from their 50m SMA episodes.

    Per ETF the anchor is the latest recovery among all its 50m episodes
    (verified + noise), computed on the same clean daily-derived month-end
    series as the ledgers. Returns (None, notes) if any ETF fetch fails or
    still has an ongoing 50m episode — the caller then falls back to the
    full window and says so explicitly.
    """
    notes: list[str] = []
    recoveries: list[date] = []
    for ticker in ETF_TICKERS:
        try:
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
            daily = fetch_yahoo_closes(ticker, "1d", "10y")
        except Exception as error:
            notes.append(f"{ticker}: fetch failed ({error}) — anchor not established")
            return None, notes
        series, _ = build_monthly_series(daily, monthly)
        s_dates = [d for d, _ in series]
        s_closes = [c for _, c in series]
        events = crossings(
            s_dates, s_closes, CUTOFF, last_index=len(s_closes) - 1, window=50
        )
        if any(e["exit_date"] is None for e in events):
            notes.append(f"{ticker}: 50m episode ONGOING — joint recovery NOT done")
            return None, notes
        rec = [e["exit_date"] for e in events]
        last = max(rec) if rec else CUTOFF
        notes.append(
            f"{ticker}: 50m episodes since 2018-01-01 = {len(events)}; last "
            f"recovery = {last.strftime('%a %Y-%m-%d') if rec else 'never breached (full window from start)'}"
        )
        recoveries.append(last)
    joint = max(recoveries)
    notes.append(
        f"joint anchor = {joint.strftime('%a %Y-%m-%d')} (latest recovery across all "
        f"{len(ETF_TICKERS)} ETFs — all recovered, stocks ledger counted from here)"
    )
    return joint, notes


def verify_monthly(event, refs: dict[date, float], sealed_map: dict | None = None) -> str:
    if sealed_map is None:
        sealed_map = {}
    return verify_ref(event["date"], event["close"], refs, sealed_map)


def row_body(e, last_daily_date, refs, sealed_map: dict | None = None) -> str:
    gap = (e["close"] - e["sma"]) / e["sma"]
    if e["exit_date"] is not None:
        span = f"{(e['exit_date'] - e['date']).days} days"
        recovered = e["exit_date"].strftime("%a %Y-%m-%d")
        exit_gap = (e["exit_close"] - e["exit_sma"]) / e["exit_sma"]
        exit_note = f" (recovered +{exit_gap:.2%} above SMA)" if exit_gap > 0 else " (recovered at SMA)"
        recovered += exit_note
    else:
        span = f"{(last_daily_date - e['date']).days} days so far"
        recovered = f"ONGOING as of {last_daily_date.strftime('%a %Y-%m-%d')}"
    deepest = (
        f"{e['max_depth']:+.2%} on {e['max_depth_date'].strftime('%a %Y-%m-%d')}"
        if e.get("max_depth") is not None
        else "n/a"
    )
    below = e["below_days"] if e["below_days"] is not None else "?"
    return (
        f"{e['date'].strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
        f"{e['sma']:.2f} | {gap:+.2%} | {below} | {span} | {recovered} | "
        f"{deepest} | {verify_monthly(e, refs, sealed_map)}"
    )


def render_rows(target: list, refs, last_daily_date, out: list[str], sealed_map: dict | None = None, header: str = "# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source") -> None:
    out.append(header)
    out.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    for n, e in enumerate(target, 1):
        out.append(f"{n} | {row_body(e, last_daily_date, refs, sealed_map)}")


def main() -> int:
    today = date.today()
    baseline = load_baseline()
    sealed_month_end = baseline.get("month_end", {})
    all_alarms: list[str] = []
    lines = [
        "# 20-month SMA episode ledger — attached stocks",
        "",
    ]
    if all_alarms:
        lines.append(f"**DRIFT ALARM — {len(all_alarms)} sealed baseline violation(s); treat all numbers below as untrusted:**")
        lines.append("")
        lines.extend(f"- {a}" for a in all_alarms)
        lines.append("")
    lines.extend([
        f"Window: {CUTOFF.isoformat()} to {today.isoformat()}. Format identical to the "
        "50-month ETF ledger. Crossing = month-end close falls below its 20-month SMA "
        "after being at or above it the prior month-end. Monthly de-noise rule: "
        "depth <= -1% OR below for 2+ month-ends. Current status uses completed "
        "months only (verified TradingView convention).",
        "Month-end closes are derived from the Yahoo daily series (validated source); "
        "Yahoo monthly bars are used only for pre-daily history and are autopsied "
        "against the daily-derived month-ends in the overlap.",
        "",
    ])
    consolidated: list[tuple] = []
    consolidated_noise: list[tuple] = []
    consolidated_50: list[tuple] = []
    consolidated_50_noise: list[tuple] = []
    status_rows: list[str] = []
    fetch_failures: list[str] = []
    rule_status: dict[str, list[str]] = {}
    rule_detail: dict[str, tuple[str, str, list[str], list[str], bool]] = {}

    for ticker in STOCKS:
        try:
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
            daily = fetch_yahoo_closes(ticker, "1d", "10y")
        except Exception as error:
            fetch_failures.append(f"{ticker}: {error}")
            rule_status[ticker] = [f"fetch failed: {error}"]
            lines.append(f"## {ticker} — {STOCK_NAMES[ticker]}")
            lines.append("")
            lines.append(f"FETCH FAILED: {error}")
            lines.append("")
            continue

        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        series, autopsy = build_monthly_series(daily, monthly)
        s_dates = [d for d, _ in series]
        s_closes = [c for _, c in series]
        audit = audit_series([d for d, _ in daily], "daily", 15) + audit_series(
            s_dates, "month-end series", 45
        )
        try:
            refs, _ = fetch_stockanalysis_closes(ticker, CUTOFF)
        except Exception:
            refs = {}
        coverage = (
            f"{min(refs).isoformat()} to {max(refs).isoformat()}" if refs else "none"
        )
        last_daily_date = d_dates[-1]

        sealed = sealed_month_end.get(ticker, {})
        alarms = drift_alarms(ticker, series, sealed)
        all_alarms.extend(alarms)
        events = crossings(
            s_dates, s_closes, CUTOFF, last_index=len(s_closes) - 1, window=WINDOW
        )
        m_keep = [
            e for e in events
            if qualifies(e, e["below_days"] if e["below_days"] is not None else 0, monthly=True)
        ]
        m_noise = [e for e in events if e not in m_keep]

        events50 = crossings(
            s_dates, s_closes, CUTOFF, last_index=len(s_closes) - 1, window=50
        )
        keep50 = [
            e for e in events50
            if qualifies(e, e["below_days"] if e["below_days"] is not None else 0, monthly=True)
        ]
        noise50 = [e for e in events50 if e not in keep50]

        lines.append(f"## {ticker} — {STOCK_NAMES[ticker]}")
        lines.append("")
        if audit:
            lines.append(f"- audit: {'; '.join(audit)}")
        else:
            lines.append("- audit: daily and month-end series clean (monotonic, no gaps)")
        for line in autopsy:
            lines.append(f"- autopsy: {line}")
        if sealed:
            lines.append(
                f"- drift-guard: {len(sealed)} sealed baseline bars, {len(alarms)} alarm(s)"
            )
        else:
            lines.append("- drift-guard: no sealed baseline for this ticker yet")
        lines.append(f"- cross-source coverage: {coverage}")
        lines.append("")

        lines.append(
            f"### 20-month SMA episode ledger {CUTOFF.isoformat()} to date: "
            f"{len(m_keep)} verified alert(s); {len(m_noise)} noise episode(s) excluded"
        )
        lines.append("")
        if m_keep:
            render_rows(m_keep, refs, last_daily_date, lines, sealed)
        else:
            lines.append(
                f"No month-end close slid below the 20m SMA on or after {CUTOFF.isoformat()}."
            )
        lines.append("")

        for e in m_keep:
            consolidated.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))
        for e in m_noise:
            consolidated_noise.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))

        lines.append(
            f"### 50-month SMA episode ledger {CUTOFF.isoformat()} to date: "
            f"{len(keep50)} verified alert(s); {len(noise50)} noise episode(s) excluded"
        )
        lines.append("")
        if len(s_closes) < 51:
            lines.append(
                f"Insufficient history for the 50m SMA ({len(s_closes)} monthly bars; need 51+)."
            )
        elif keep50:
            render_rows(keep50, refs, last_daily_date, lines, sealed, header=HEADER_50)
        else:
            lines.append(
                f"No month-end close slid below the 50m SMA on or after {CUTOFF.isoformat()}."
            )
        lines.append("")

        for e in keep50:
            consolidated_50.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))
        for e in noise50:
            consolidated_50_noise.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))

        sma20 = monthly_sma20_completed(s_closes)
        sma50 = monthly_sma_completed_window(s_closes, 50)
        sma200 = monthly_sma_completed_window(s_closes, 200)
        close = d_closes[-1]
        rising2, rising_note = rising_check(series)
        failed, warnings, caveat200 = rule_gate(
            sma20, sma50, sma200, close, rising2, rising_note
        )
        rule_status[ticker] = failed
        rule_detail[ticker] = (
            last_daily_date.strftime("%a %Y-%m-%d"),
            f"{close:.2f}",
            failed,
            warnings,
            caveat200,
        )
        if sma20 is None:
            status_rows.append(
                f"{ticker} | {last_daily_date.strftime('%a %Y-%m-%d')} | {close:.2f} | "
                f"insufficient history (< {WINDOW + 1} monthly bars) | - | "
                + (f"{sma50:.2f}" if sma50 is not None else f"insufficient history (< 51 monthly bars)")
                + " | n/a | n/a | n/a | n/a | n/a | n/a | n/a"
            )
        else:
            above20 = close > sma20
            if sma50 is None:
                above50_txt, align_txt = "n/a", "n/a"
            else:
                above50_txt = "yes" if close > sma50 else "NO — BELOW 50m"
                align_txt = "yes" if sma50 < sma20 else "NO — 20m BELOW 50m"
            if sma200 is None:
                above200_txt, b200_20_txt, b200_50_txt = "n/a", "n/a", "n/a"
            else:
                above200_txt = "yes" if close > sma200 else "NO — BELOW 200m"
                b200_20_txt = "yes" if sma20 > sma200 else "NO — 20m BELOW 200m"
                b200_50_txt = (
                    "yes" if (sma50 is not None and sma50 > sma200)
                    else ("n/a" if sma50 is None else "NO — 50m BELOW 200m")
                )
            status_rows.append(
                f"{ticker} | {last_daily_date.strftime('%a %Y-%m-%d')} | {close:.2f} | "
                f"{sma20:.2f} | {(close - sma20) / sma20:+.2%} | "
                + (f"{sma50:.2f}" if sma50 is not None else "insufficient history (< 51 monthly bars)")
                + f" | {'yes' if above20 else 'NO — BELOW 20m'} | {above50_txt} | {align_txt} | "
                + (f"{sma200:.2f}" if sma200 is not None else "insufficient history (< 201 monthly bars)")
                + f" | {above200_txt} | {b200_20_txt} | {b200_50_txt}"
            )

    removed = [t for t in STOCKS if rule_status.get(t)]
    passing = [t for t in STOCKS if not rule_status.get(t)]
    consolidated = [t for t in consolidated if t[2] in passing]
    consolidated_50 = [t for t in consolidated_50 if t[2] in passing]

    removed_lines: list[str] = []
    emit_removed_section(removed_lines, removed, passing, rule_detail)
    lines.extend(removed_lines)

    lines.append("## Consolidated 20-month SMA episode ledger (2018-01-01 to date)")
    lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    for n, (_, _, row_ticker, body) in enumerate(
        sorted(consolidated, key=lambda t: (t[0], t[2])), 1
    ):
        lines.append(f"{row_ticker} | {n} | {body}")
    lines.append("")
    lines.append(
        f"Consolidated: {len(consolidated)} verified alerts across {len(passing)} of "
        f"{len(STOCKS)} stocks ({len(removed)} removed — failed the "
        f"pass rule: price above the 20m > 50m > 200m stack + last 2 monthly bars green), "
        f"{len(consolidated_noise)} noise episode(s) excluded (noise table "
        "unfiltered, informational)."
    )
    lines.append("")

    ledger_2024 = [t for t in consolidated if t[0] >= LEDGER_2024_START]
    lines.append("## Consolidated 20-month SMA episode ledger (2024-01-01 to date)")
    lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    if ledger_2024:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(ledger_2024, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            f"No verified alert on or after {LEDGER_2024_START.isoformat()}."
        )
    lines.append("")

    forward = [
        t for t in consolidated
        if t[0] >= FORWARD_START or (t[1] is not None and t[0] < FORWARD_START <= t[1])
    ]
    forward.extend(
        t for t in consolidated
        if t[0] < FORWARD_START and t[1] is None
    )

    anchor, anchor_notes = etf_joint_recovery_anchor()
    anchor_label = (
        anchor.strftime("%a %Y-%m-%d") if anchor is not None else "NOT ESTABLISHED"
    )
    stocks_post = [t for t in consolidated if anchor is not None and t[0] > anchor]
    stocks_post_noise = [
        t for t in consolidated_noise if anchor is not None and t[0] > anchor
    ]

    lines.append(
        "## All stocks — consolidated 20-month SMA episode ledger "
        "(after the 50m recovery of all 9 ETFs → 2018-01-01 to date)"
    )
    lines.append("")
    lines.append(
        f"Ledger window: 2018-01-01 → {today.isoformat()} (full window, as required). "
        "The joint 50m recovery of all 9 ETFs is the gate that switches this "
        f"all-stocks ledger ON; its anchor is {anchor_label}. Tickers whose PRICE "
        "is below the 20m/50m/200m stack, or whose last 2 completed monthly "
        "bars are not both rising (green), are removed (see removal section)."
    )
    lines.append("")
    if anchor is None:
        lines.append(
            "WARNING: the joint 50m recovery of all 9 ETFs could not be established "
            "— see notes below. The full-window ledger below is issued regardless, "
            "flagged for review."
        )
        lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    if consolidated:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(consolidated, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            f"No stock month-end close slid below its 20m SMA on or after {CUTOFF.isoformat()}."
        )
    lines.append("")
    lines.append(
        f"Full-window consolidated: {len(consolidated)} verified alerts "
        f"(2018-01-01 → {today.isoformat()}), of which {len(stocks_post)} began "
        f"after the joint 50m recovery anchor {anchor_label} (broken out below); "
        f"{len(removed)} tickers removed by the pass rule gate."
    )
    lines.append("")
    lines.append(
        f"### Of which began after the joint 50m recovery anchor ({anchor_label})"
    )
    lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    if stocks_post:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(stocks_post, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            f"No stock month-end close slid below its 20m SMA after {anchor_label}."
        )
    lines.append("")
    lines.append(
        f"Post-anchor: {len(stocks_post)} verified alerts, "
        f"{len(stocks_post_noise)} noise episode(s) excluded after {anchor_label}."
    )
    lines.append("")
    lines.append("Anchor derivation (50m episodes per ETF, clean daily-derived series):")
    lines.append("")
    lines.extend(f"- {note}" for note in anchor_notes)
    lines.append("")

    lines.append(
        "## Consolidated 50-month SMA episode ledger \u2014 all stocks "
        "(2018-01-01 to date)"
    )
    lines.append("")
    lines.append(HEADER_50)
    lines.append(SEP_50)
    if consolidated_50:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(consolidated_50, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            f"No stock month-end close slid below its 50m SMA on or after {CUTOFF.isoformat()}."
        )
    lines.append("")
    lines.append(
        f"Consolidated 50m: {len(consolidated_50)} verified alerts across "
        f"{len(passing)} of {len(STOCKS)} stocks ({len(removed)} removed — failed "
        f"the pass rule), {len(consolidated_50_noise)} noise episode(s) "
        "excluded (noise table unfiltered, informational)."
    )
    lines.append("")
    if consolidated_50_noise:
        lines.append("50m noise episodes excluded (no alert fired):")
        lines.append("")
        lines.append(NOISE_HEADER)
        lines.append(NOISE_SEP)
        for _, _, row_ticker, body in sorted(consolidated_50_noise, key=lambda t: (t[0], t[2])):
            lines.append(f"{row_ticker} | \u2014 | {body}")
        lines.append("")

    stocks_50_post = [
        t for t in consolidated_50 if anchor is not None and t[0] > anchor
    ]
    stocks_50_post_noise = [
        t for t in consolidated_50_noise if anchor is not None and t[0] > anchor
    ]
    lines.append(
        "## All stocks \u2014 recovery for consolidated 50-month SMA episode ledger "
        "(after the 50m recovery of all 9 ETFs \u2192 2018-01-01 to date)"
    )
    lines.append("")
    if anchor is None:
        lines.append(
            "GATE NOT SATISFIED: the joint 50m recovery of all 9 ETFs could not be "
            "established \u2014 see notes above. No post-recovery 50m stocks ledger is issued."
        )
        lines.append("")
    else:
        lines.append(HEADER_50)
        lines.append(SEP_50)
        if stocks_50_post:
            for n, (_, _, row_ticker, body) in enumerate(
                sorted(stocks_50_post, key=lambda t: (t[0], t[2])), 1
            ):
                lines.append(f"{row_ticker} | {n} | {body}")
        else:
            lines.append(
                f"No stock month-end close slid below its 50m SMA after {anchor_label}."
            )
        lines.append("")
        lines.append(
            f"Post-recovery 50m consolidated: {len(stocks_50_post)} verified alerts, "
            f"{len(stocks_50_post_noise)} noise episode(s) excluded after {anchor_label}; "
            f"{len(removed)} tickers removed by the pass rule gate."
        )
        lines.append("")

    lines.append("## Consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)")
    lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    if forward:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(forward, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            "No 20-month SMA episode has begun on or after 2026-11-29. "
            "This table fills automatically the moment any month-end close crosses below."
        )
    lines.append("")

    lines.append("## Current 20-month status (completed months, fresh data at run time)")
    lines.append("")
    lines.append(
        "Rule check per ticker: price must be ABOVE all three of the 20-month, "
        "50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month "
        "SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA. "
        "The 200-month SMA spans more than 16 years, so its pre-daily segment "
        "(before 2016-11) comes from the Yahoo monthly series — see each ticker's "
        "audit/autopsy lines for that segment's verified gaps."
    )
    lines.append("")
    lines.append("Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m")
    lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    lines.extend(status_rows)
    lines.append("")
    breaches = [
        r for r in status_rows
        if "NO —" in r
    ]
    if breaches:
        lines.append(f"Rule breaches: {len(breaches)} — see NO rows above.")
    else:
        lines.append(
            "Rule check: all stocks with sufficient history hold price above the 20m, "
            "50m and 200m SMAs, with the 20m SMA above the 50m SMA and both the 20m "
            "and 50m SMAs above the 200m SMA."
        )
    lines.append("")

    if consolidated_noise:
        lines.append("Noise episodes excluded (no alert fired):")
        lines.append("")
        lines.append(NOISE_HEADER)
        lines.append(NOISE_SEP)
        for _, _, row_ticker, body in sorted(consolidated_noise, key=lambda t: (t[0], t[2])):
            lines.append(f"{row_ticker} | — | {body}")
        lines.append("")

    if fetch_failures:
        lines.append("Fetch failures (no data, no signals — needs investigation):")
        lines.append("")
        for failure in fetch_failures:
            lines.append(f"- {failure}")
        lines.append("")

    with open("backtest_20sma_results.md", "w") as handle:
        handle.write("\n".join(lines) + "\n")

    artifact = [
        "# 20-month SMA episode ledger — attached stocks (saved artifact)",
        "",
        f"Generated {today.isoformat()}; window {CUTOFF.isoformat()} to date. "
        "Same format and de-noise rules as the 50-month ETF ledger. Month-end "
        "closes derived from the validated Yahoo daily series.",
        "",
        "## Current 20-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)",
        "",
        "Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m",
        "--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---",
        *status_rows,
        "",
        *removed_lines,
    ]
    artifact.append("## Consolidated ledger (2018-01-01 to date)")
    artifact.append("")
    artifact.append(HEADER)
    artifact.append(SEP)
    for n, (_, _, row_ticker, body) in enumerate(
        sorted(consolidated, key=lambda t: (t[0], t[2])), 1
    ):
        artifact.append(f"{row_ticker} | {n} | {body}")
    artifact.append("")
    artifact.extend(
        lines[lines.index("## Consolidated 20-month SMA episode ledger (2024-01-01 to date)"):]
    )
    ledger_50 = [
        "# 50-month SMA episode ledger \u2014 all stocks (saved artifact)",
        "",
        f"Generated {today.isoformat()}; window {CUTOFF.isoformat()} to date. "
        "Crossing = month-end close falls below its 50-month SMA after being at or "
        "above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below "
        "for 2+ month-ends. Month-end closes derived from the validated Yahoo daily "
        "series; drift-guard sealed baseline verification throughout.",
        "",
        *removed_lines,
    ]
    ledger_50.extend(
        lines[lines.index("## Consolidated 50-month SMA episode ledger \u2014 all stocks (2018-01-01 to date)"):
              lines.index("## Consolidated 20-month SMA episode ledger (2026-11-29 \u2192 rolling, no end date)")]
    )
    with open("sma50m_stocks_episode_ledger.md", "w") as handle:
        handle.write("\n".join(ledger_50) + "\n")

    with open("sma20m_stocks_episode_ledger.md", "w") as handle:
        handle.write("\n".join(artifact) + "\n")

    print("wrote backtest_20sma_results.md and sma20m_stocks_episode_ledger.md")
    print(
        f"20m stocks: {len(consolidated)} alerts, {len(consolidated_noise)} noise, "
        f"{len(fetch_failures)} fetch failures"
    )
    if all_alarms:
        print(f"DRIFT ALARM: {len(all_alarms)} sealed baseline violation(s)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
