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
from backtest_50sma import (
    audit_series,
    crossings,
    fetch_stockanalysis_closes,
    fetch_yahoo_closes,
    monthly_sma_completed_window,
    qualifies,
)
from drift_guard import (
    drift_alarms,
    load as load_baseline,
    verify_ref,
)
from etf_sma_monitor import ETF_TICKERS, TICKER_NAMES
from sma_common import (
    SMA200_WEEK_WINDOW,
    STOCKS,
    STOCK_NAMES,
    build_monthly_series,
    build_weekly_series,
    completed_weeks,
    month_end_map,
    monthly_sma20_completed,
    rising_check,
    rising_changes,
    rule_gate,
)

WINDOW = 20
CUTOFF = date(2018, 1, 1)
LEDGER_2024_START = date(2024, 1, 1)
FORWARD_START = date(2026, 11, 29)
HEADER = "Ticker | # | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
SEP = "--- | --- | --- | --- | --- | --- | --- | --- | --- | ---"
HEADER_50 = "Ticker | # | Slid below | Close | 50m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
SEP_50 = "--- | --- | --- | --- | --- | --- | --- | --- | --- | ---"
NOISE_HEADER = "Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
NOISE_SEP = "--- | --- | --- | --- | --- | --- | --- | --- | ---"


def emit_removed_section(
    out: list[str],
    removed: list[str],
    passing: list[str],
    rule_detail: dict[str, tuple],
    universe: list[str] | None = None,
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
    out.append("Ticker | As of | Close | 20m SMA | 50m SMA | 200m SMA | Price vs stack | Last 2 bars | Verdict")
    out.append("--- | --- | --- | --- | --- | --- | --- | --- | ---")
    for ticker in universe if universe is not None else passing + removed:
        detail = rule_detail.get(ticker)
        if detail is None:
            out.append(f"{ticker} | \u2014 | \u2014 | n/a | n/a | n/a | n/a | n/a | FAIL: no data \u2014 excluded (fail-closed)")
            continue
        as_of, close_txt, failed, _, caveat200, sma20, sma50, sma200, changes = detail
        if sma20 is None:
            stack = "n/a (insufficient history)"
        else:
            below = [c for c in failed if c.startswith("price below")]
            if below:
                stack = "below " + ", ".join(
                    c.replace("price below ", "").replace(" SMA", "") for c in below
                )
            elif caveat200:
                stack = "above 20m and 50m (no 200m yet)"
            else:
                stack = "above all 3"
        bars = "\u2014" if changes is None else f"{changes[0]:+.2%} then {changes[1]:+.2%}"
        verdict = "PASS" if not failed else "FAIL: " + "; ".join(failed)
        fmt = lambda v: f"{v:.2f}" if v is not None else "n/a"
        out.append(
            f"{ticker} | {as_of} | {close_txt} | {fmt(sma20)} | {fmt(sma50)} | {fmt(sma200)} | "
            f"{stack} | {bars} | {verdict}"
        )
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
    """Date when ALL 10 ETFs had recovered from their 50m SMA episodes.

    Per ETF the anchor is the latest recovery among its VERIFIED 50m
    episodes only (de-noise rule: depth <= -1% OR 2+ months below, AND span >= 60 days; noise
    episodes are excluded), computed on the same clean daily-derived
    month-end series as the ledgers. An ongoing episode still blocks the
    gate regardless of noise status. Returns (None, notes) if any ETF
    fetch fails or still has an ongoing 50m episode — the caller then
    falls back to the full window and says so explicitly.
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
        rec = [
            e["exit_date"] for e in events
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
                monthly=True,
            )
        ]
        last = max(rec) if rec else CUTOFF
        notes.append(
            f"{ticker}: 50m episodes since 2018-01-01 = {len(events)} "
            f"({len(rec)} verified after de-noise); last verified recovery = "
            f"{last.strftime('%a %Y-%m-%d') if rec else 'never breached (full window from start)'}"
        )
        recoveries.append(last)
    joint = max(recoveries)
    notes.append(
        f"joint anchor = {joint.strftime('%a %Y-%m-%d')} (latest recovery across all "
        f"{len(ETF_TICKERS)} ETFs — all recovered, stocks ledger counted from here)"
    )
    return joint, notes


def etf_200w_joint_recovery_anchor() -> tuple[date | None, list[str]]:
    """Date when ALL 10 ETFs had recovered from their 200-WEEK SMA episodes.

    Weekly-timeframe sequencing gate for the all-stocks 20-month ledger:
    per ETF the anchor is the latest recovery among its VERIFIED 200w
    episodes only (de-noise rule: depth <= -1% OR 2+ weekly bars, AND span >= 60 days; noise
    episodes are excluded), computed on the daily-derived week-end series
    (1d/20y, downsample-guarded) with the completed-weeks convention. An
    ongoing episode still blocks the gate regardless of noise status.
    Returns (None, notes) if any ETF fetch fails, has a downsampled daily
    series, or still has an ongoing 200w episode.
    """
    notes: list[str] = []
    recoveries: list[date] = []
    for ticker in ETF_TICKERS:
        try:
            daily = fetch_yahoo_closes(ticker, "1d", "20y")
            weekly = fetch_yahoo_closes(ticker, "1wk", "20y")
        except Exception as error:
            notes.append(f"{ticker}: fetch failed ({error}) — anchor not established")
            return None, notes
        d_dates = [d for d, _ in daily]
        downsampled = [1 for a, b in zip(d_dates, d_dates[1:]) if (b - a).days > 10]
        if downsampled:
            notes.append(
                f"{ticker}: daily fetch DOWNSAMPLED ({len(downsampled)} gaps > 10d) "
                "— anchor not established (fail-closed)"
            )
            return None, notes
        w_series, _ = build_weekly_series(daily, weekly)
        w_completed = completed_weeks(w_series)
        w_dates = [d for d, _ in w_completed]
        w_closes = [c for _, c in w_completed]
        if len(w_closes) < SMA200_WEEK_WINDOW:
            notes.append(
                f"{ticker}: insufficient history for the 200w SMA "
                f"({len(w_closes)} completed weekly bars) — anchor not established"
            )
            return None, notes
        events = crossings(
            w_dates, w_closes, CUTOFF, last_index=len(w_closes) - 1,
            window=SMA200_WEEK_WINDOW,
        )
        if any(e["exit_date"] is None for e in events):
            notes.append(f"{ticker}: 200w episode ONGOING — joint 200w recovery NOT done")
            return None, notes
        rec = [
            e["exit_date"] for e in events
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
                monthly=True,
            )
        ]
        last = max(rec) if rec else CUTOFF
        notes.append(
            f"{ticker}: 200w episodes since 2018-01-01 = {len(events)} "
            f"({len(rec)} verified after de-noise); last verified recovery = "
            f"{last.strftime('%a %Y-%m-%d') if rec else 'never breached (full window from start)'}"
        )
        recoveries.append(last)
    joint = max(recoveries)
    notes.append(
        f"joint 200w anchor = {joint.strftime('%a %Y-%m-%d')} (latest recovery across all "
        f"{len(ETF_TICKERS)} ETFs — all recovered, stocks 20m ledger counted from here)"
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
        "depth <= -1% OR below for 2+ month-ends, AND calendar span >= 60 days. Current status uses completed "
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
        alarms = drift_alarms(
            ticker, series, sealed, window_start=d_dates[0] if d_dates else None
        )
        all_alarms.extend(alarms)
        events = crossings(
            s_dates, s_closes, CUTOFF, last_index=len(s_closes) - 1, window=WINDOW
        )
        m_keep = [
            e for e in events
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
                monthly=True,
            )
        ]
        m_noise = [e for e in events if e not in m_keep]

        events50 = crossings(
            s_dates, s_closes, CUTOFF, last_index=len(s_closes) - 1, window=50
        )
        keep50 = [
            e for e in events50
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
                monthly=True,
            )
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
            sma20,
            sma50,
            sma200,
            rising_changes(series),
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
    emit_removed_section(removed_lines, removed, passing, rule_detail, universe=list(STOCKS))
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
        "(after the 50m recovery of all 10 ETFs → 2018-01-01 to date)"
    )
    lines.append("")
    lines.append(
        f"Ledger window: 2018-01-01 → {today.isoformat()} (full window, as required). "
        "The joint 50m recovery of all 10 ETFs is the gate that switches this "
        f"all-stocks ledger ON; its anchor is {anchor_label}. Tickers whose PRICE "
        "is below the 20m/50m/200m stack, or whose last 2 completed monthly "
        "bars are not both rising (green), are removed (see removal section)."
    )
    lines.append("")
    if anchor is None:
        lines.append(
            "WARNING: the joint 50m recovery of all 10 ETFs could not be established "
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

    anchor200, anchor200_notes = etf_200w_joint_recovery_anchor()
    anchor200_label = (
        anchor200.strftime("%a %Y-%m-%d") if anchor200 is not None else "NOT ESTABLISHED"
    )
    stocks_post200 = [
        t for t in consolidated if anchor200 is not None and t[0] > anchor200
    ]
    stocks_post200_noise = [
        t for t in consolidated_noise if anchor200 is not None and t[0] > anchor200
    ]
    lines.append(
        "## All stocks — consolidated 20-month SMA episode ledger "
        "(after the 200W recovery of all 10 ETFs → 2018-01-01 to date)"
    )
    lines.append("")
    lines.append(
        f"Ledger window: 2018-01-01 → {today.isoformat()} (full window, as "
        "required). The joint 200-WEEK recovery of all 10 ETFs is the gate "
        f"that switches this all-stocks ledger ON; its anchor is "
        f"{anchor200_label}. Tickers whose PRICE is below the 20m/50m/200m "
        "stack, or whose last 2 completed monthly bars are not both rising "
        "(green), are removed (see removal section)."
    )
    lines.append("")
    if anchor200 is None:
        lines.append(
            "WARNING: the joint 200w recovery of all 10 ETFs could not be "
            "established — see notes below. The table below is issued "
            "regardless, flagged for review."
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
        f"(2018-01-01 → {today.isoformat()}), of which {len(stocks_post200)} began "
        f"after the joint 200W recovery anchor {anchor200_label} (broken out "
        f"below); {len(removed)} tickers removed by the pass rule gate."
    )
    lines.append("")
    lines.append(
        f"### Of which began after the joint 200W recovery anchor ({anchor200_label})"
    )
    lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    if stocks_post200:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(stocks_post200, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            f"No stock month-end close slid below its 20m SMA after {anchor200_label}."
        )
    lines.append("")
    lines.append(
        f"Post-anchor: {len(stocks_post200)} verified alerts, "
        f"{len(stocks_post200_noise)} noise episode(s) excluded after {anchor200_label}."
    )
    lines.append("")
    lines.append("Anchor derivation (200w episodes per ETF, daily-derived week-end series):")
    lines.append("")
    lines.extend(f"- {note}" for note in anchor200_notes)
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
        "(after the 50m recovery of all 10 ETFs \u2192 2018-01-01 to date)"
    )
    lines.append("")
    if anchor is None:
        lines.append(
            "GATE NOT SATISFIED: the joint 50m recovery of all 10 ETFs could not be "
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
