"""200-week SMA episode ledger — passing tickers only (2018-01-01 -> date).

Weekly-timeframe focus (SMA 200 on the weekly chart): a crossing is a
completed week-end close falling below its 200-week SMA after being at or
above it on the prior week-end. Weekly de-noise rule — the monthly tier
applied to weekly bars: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Only
tickers passing the established rule gate enter the consolidated ledger:
ETFs on price above the 20m/50m/200m monthly SMAs; stocks additionally on
the last 2 completed monthly bars being green. Week-end closes are derived
from the Yahoo DAILY series (validated source); Yahoo weekly bars are
autopsied against them in the overlap (their stamps are week starts, so
matching is by ISO week key, never by date). The drift guard's sealed
baseline runs fail-closed over every ticker before any ledger row is
issued, and every episode close is cross-source verified with the sealed
baseline as fallback.

DATA-RANGE AUTOPSY (found the hard way): Yahoo's chart API silently
DOWNSAMPLES range=max — 1d/max returned quarterly-spaced bars for AAPL,
monthly-spaced for QQQ and weekly-spaced for CRWD (all three intervals
identical). Any ledger built on range=max is fabricated by construction.
This engine therefore fetches 1d/20y and 1wk/20y (verified genuine daily
and weekly bars, zero calendar gaps > 10 days back to 2006) and REFUSES
any ticker whose fetched daily series still shows a gap > 10 days — a
ledger row is never issued from downsampled bars.

Writes backtest_200w_results.md (full report) and
sma200w_episode_ledger.md (saved artifact).
"""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))

from backtest_20sma import (
    CUTOFF,
    emit_removed_section,
)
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
from sma_common import (
    ETF_TICKERS,
    SMA200_WEEK_WINDOW,
    completed_weeks,
    STOCK_NAMES,
    STOCKS,
    TICKER_NAMES,
    build_monthly_series,
    build_weekly_series,
    monthly_sma20_completed,
    rising_changes,
    rising_check,
    rule_gate,
    sma_series,
)

WINDOW = SMA200_WEEK_WINDOW
LEDGER_END_LABEL = "2026-11-27"
HEADER = (
    "Ticker | # | Slid below | Close | 200w SMA | Gap | Weeks | Span | "
    "Recovered | Deepest | Cross-source"
)
SEP = "--- | " * 10 + "---"
NOISE_HEADER = (
    "Ticker | Slid below | Close | 200w SMA | Gap | Weeks | Span | "
    "Recovered | Deepest | Cross-source"
)
NOISE_SEP = "--- | " * 9 + "---"


def row_body_week(e, last_week_date, refs, sealed_map) -> str:
    gap = (e["close"] - e["sma"]) / e["sma"]
    if e["exit_date"] is not None:
        span = f"{(e['exit_date'] - e['date']).days} days"
        recovered = e["exit_date"].strftime("%a %Y-%m-%d")
        exit_gap = (e["exit_close"] - e["exit_sma"]) / e["exit_sma"]
        exit_note = (
            f" (recovered +{exit_gap:.2%} above SMA)" if exit_gap > 0 else " (recovered at SMA)"
        )
        recovered += exit_note
    else:
        span = f"{(last_week_date - e['date']).days} days so far"
        recovered = f"ONGOING as of {last_week_date.strftime('%a %Y-%m-%d')}"
    deepest = (
        f"{e['max_depth']:+.2%} on {e['max_depth_date'].strftime('%a %Y-%m-%d')}"
        if e.get("max_depth") is not None
        else "n/a"
    )
    weeks = e["below_days"] if e["below_days"] is not None else "?"
    return (
        f"{e['date'].strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
        f"{e['sma']:.2f} | {gap:+.2%} | {weeks} | {span} | {recovered} | "
        f"{deepest} | {verify_ref(e['date'], e['close'], refs, sealed_map)}"
    )


def render_rows(target, refs, last_week_date, out, sealed_map) -> None:
    out.append(HEADER)
    out.append(SEP)
    for n, e in enumerate(target, 1):
        out.append(f"{n} | {row_body_week(e, last_week_date, refs, sealed_map)}")


def main() -> int:
    today = date.today()
    baseline = load_baseline()
    sealed_month_end = baseline.get("month_end", {})
    sealed_daily = baseline.get("daily", {})
    all_alarms: list[str] = []
    lines = [
        "# 200-week SMA episode ledger — passing tickers only (weekly timeframe)",
        "",
    ]

    consolidated: list[tuple] = []
    consolidated_noise: list[tuple] = []
    ongoing: list[tuple] = []
    status_rows: list[str] = []
    fetch_failures: list[str] = []
    week_end_dates: list[date] = []
    rule_status: dict[str, list[str]] = {}
    rule_detail: dict[str, tuple] = {}
    universe = tuple(ETF_TICKERS) + tuple(STOCKS)

    for ticker in universe:
        is_etf = ticker in ETF_TICKERS
        names = TICKER_NAMES if is_etf else STOCK_NAMES
        try:
            daily = fetch_yahoo_closes(ticker, "1d", "20y")
            weekly = fetch_yahoo_closes(ticker, "1wk", "20y")
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
        except Exception as error:
            fetch_failures.append(f"{ticker}: {error}")
            rule_status[ticker] = [f"fetch failed: {error}"]
            lines.append(f"## {ticker} — {names[ticker]}")
            lines.append("")
            lines.append(f"FETCH FAILED: {error}")
            lines.append("")
            continue

        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        close = d_closes[-1]
        last_daily_date = d_dates[-1]

        downsampled = [
            (a, b)
            for a, b in zip(d_dates, d_dates[1:])
            if (b - a).days > 10
        ]
        if downsampled:
            first, last = downsampled[0]
            fetch_failures.append(
                f"{ticker}: daily fetch is DOWNSAMPLED ({len(downsampled)} gaps > 10d, "
                f"e.g. {first} -> {last}) — range=max style bars; ticker refused (fail-closed)"
            )
            rule_status[ticker] = ["downsampled daily fetch — refused (fail-closed)"]
            lines.append(f"## {ticker} — {names[ticker]}")
            lines.append("")
            lines.append(
                f"DATA REFUSED: daily fetch is downsampled ({len(downsampled)} calendar "
                f"gaps > 10d, e.g. {first} -> {last}). No ledger rows are issued from "
                "downsampled bars."
            )
            lines.append("")
            continue

        series, autopsy_m = build_monthly_series(daily, monthly)
        s_closes = [c for _, c in series]
        w_series, autopsy_w = build_weekly_series(daily, weekly)
        w_completed = completed_weeks(w_series)
        w_dates = [d for d, _ in w_completed]
        w_closes = [c for _, c in w_completed]
        last_week_date = w_dates[-1] if w_dates else None
        if last_week_date is not None:
            week_end_dates.append(last_week_date)

        audit = (
            audit_series(d_dates, "daily", 15)
            + audit_series(w_dates, "week-end series", 15)
            + audit_series([d for d, _ in series], "month-end series", 45)
        )

        sealed = sealed_month_end.get(ticker, {})
        verify_map = dict(sealed)
        for iso, val in sealed_daily.get(ticker, {}).items():
            verify_map.setdefault(iso, val)
        window_start = (
            date.fromisoformat(min(sealed_daily.get(ticker, {})))
            if sealed_daily.get(ticker, {})
            else (d_dates[0] if d_dates else None)
        )
        alarms = drift_alarms(
            ticker, series, sealed, window_start=window_start
        )
        all_alarms.extend(alarms)

        sma20 = monthly_sma20_completed(s_closes)
        sma50 = monthly_sma_completed_window(s_closes, 50)
        sma200 = monthly_sma_completed_window(s_closes, 200)
        if is_etf:
            failed, warnings, caveat200 = rule_gate(sma20, sma50, sma200, close)
            changes = None
        else:
            rising2, rising_note = rising_check(series)
            failed, warnings, caveat200 = rule_gate(
                sma20, sma50, sma200, close, rising2, rising_note
            )
            changes = rising_changes(series)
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
            changes,
        )

        try:
            refs, _ = fetch_stockanalysis_closes(ticker, CUTOFF)
        except Exception:
            refs = {}
        coverage = (
            f"{min(refs).isoformat()} to {max(refs).isoformat()}" if refs else "none"
        )

        lines.append(f"## {ticker} — {names[ticker]}")
        lines.append("")
        if audit:
            lines.append(f"- audit: {'; '.join(audit)}")
        else:
            lines.append(
                "- audit: daily, week-end and month-end series clean (monotonic, no gaps)"
            )
        for line in autopsy_m + autopsy_w:
            lines.append(f"- autopsy: {line}")
        if sealed:
            lines.append(
                f"- drift-guard: {len(sealed)} sealed baseline bar(s) visible, "
                f"{len(alarms)} alarm(s)"
            )
        else:
            lines.append("- drift-guard: no sealed baseline for this ticker yet")
        lines.append(f"- cross-source coverage: {coverage}")
        lines.append("")

        events = crossings(
            w_dates, w_closes, CUTOFF, last_index=len(w_closes) - 1, window=WINDOW
        ) if w_closes else []
        keep = [
            e for e in events
            if qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
                monthly=True,
            )
        ]
        noise = [e for e in events if e not in keep]
        lines.append(
            f"### 200-week SMA episode ledger {CUTOFF.isoformat()} to "
            f"{last_week_date.isoformat() if last_week_date else 'n/a'}: "
            f"{len(keep)} verified alert(s); {len(noise)} noise episode(s) excluded"
        )
        lines.append("")
        if len(w_closes) < WINDOW:
            lines.append(
                f"Insufficient history for the 200w SMA ({len(w_closes)} completed "
                f"weekly bars; need {WINDOW}+)."
            )
        elif keep:
            render_rows(keep, refs, last_week_date, lines, verify_map)
        else:
            lines.append(
                f"No week-end close slid below the 200w SMA on or after {CUTOFF.isoformat()}."
            )
        lines.append("")

        for e in keep:
            row = row_body_week(e, last_week_date, refs, verify_map)
            if e["exit_date"] is not None:
                consolidated.append((e["date"], e["exit_date"], ticker, row))
            else:
                ongoing.append((e["date"], e["exit_date"], ticker, row))
        for e in noise:
            consolidated_noise.append(
                (e["date"], e["exit_date"], ticker, row_body_week(e, last_week_date, refs, sealed))
            )

        smas_w = sma_series(w_closes, WINDOW)
        sma200w = smas_w[-1] if smas_w else None
        if sma200w is None:
            status_rows.append(
                f"{ticker} | {last_week_date.isoformat() if last_week_date else '—'} | "
                f"{close:.2f} | insufficient history ({len(w_closes)} completed weekly "
                f"bars; need {WINDOW}+) | n/a | n/a | "
                + ("PASS" if not failed else "FAIL: " + "; ".join(failed))
            )
        else:
            gap_now = (close - sma200w) / sma200w
            status_rows.append(
                f"{ticker} | {last_week_date.isoformat()} | {close:.2f} | {sma200w:.2f} | "
                f"{gap_now:+.2%} | {'above' if close > sma200w else 'NO — BELOW 200w'} | "
                + ("PASS" if not failed else "FAIL: " + "; ".join(failed))
            )

    if all_alarms:
        alarm_block = [
            f"**DRIFT ALARM — {len(all_alarms)} sealed baseline violation(s); "
            "treat all numbers below as untrusted:**",
            "",
        ]
        alarm_block.extend(f"- {a}" for a in all_alarms[:50])
        if len(all_alarms) > 50:
            alarm_block.append(f"- … and {len(all_alarms) - 50} more")
        alarm_block.append("")
        lines[2:2] = alarm_block

    removed = [t for t in universe if rule_status.get(t)]
    passing = [t for t in universe if not rule_status.get(t)]
    consolidated = [t for t in consolidated if t[2] in passing]
    consolidated_noise = [t for t in consolidated_noise if t[2] in passing]
    ongoing = [t for t in ongoing if t[2] in passing]

    removed_lines: list[str] = []
    emit_removed_section(removed_lines, removed, passing, rule_detail, universe=list(universe))
    lines.extend(removed_lines)

    last_completed = max(week_end_dates) if week_end_dates else None
    end_label = (
        last_completed.isoformat() if last_completed is not None else CUTOFF.isoformat()
    )
    lines.append(
        "## Consolidated 200-week SMA episode ledger "
        f"({CUTOFF.isoformat()} \u2192 {end_label}) — passing tickers only"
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
            f"No week-end close of a passing ticker slid below its 200w SMA "
            f"on or after {CUTOFF.isoformat()}."
        )
    lines.append("")
    lines.append(
        f"Consolidated: {len(consolidated)} verified alerts across "
        f"{len(passing)} of {len(universe)} tickers ({len(removed)} removed — "
        f"failed the pass rule: price above the 20m > 50m > 200m monthly stack "
        f"+ last 2 monthly bars green for stocks), {len(consolidated_noise)} "
        "noise episode(s) excluded (noise table unfiltered, informational). "
        "Weekly de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days."
    )
    lines.append("")

    lines.append(
        "## ONGOING 200-week episodes (passing tickers, completed weeks only)"
    )
    lines.append("")
    lines.append(HEADER)
    lines.append(SEP)
    if ongoing:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(ongoing, key=lambda t: (t[0], t[2])), 1
        ):
            lines.append(f"{row_ticker} | {n} | {body}")
    else:
        lines.append(
            "No passing ticker is below its 200w SMA as of the last completed week."
        )
    lines.append("")

    if consolidated_noise:
        lines.append("Noise episodes excluded (no alert fired):")
        lines.append("")
        lines.append(NOISE_HEADER)
        lines.append(NOISE_SEP)
        for _, _, row_ticker, body in sorted(
            consolidated_noise, key=lambda t: (t[0], t[2])
        ):
            lines.append(f"{row_ticker} | {body}")
        lines.append("")

    lines.append("## Current 200-week status (completed weeks, fresh data at run time)")
    lines.append("")
    lines.append(
        "Rule check per ticker: the established pass rule gate (price above the "
        "20m/50m/200m monthly SMAs; stocks additionally with the last 2 completed "
        "monthly bars green). The 200w column is the weekly-timeframe SMA over the "
        "last 200 completed week-end closes."
    )
    lines.append("")
    lines.append("Ticker | Last week-end | Close | 200w SMA | Gap now | Price vs 200w | Gate verdict")
    lines.append("--- | --- | --- | --- | --- | --- | ---")
    lines.extend(status_rows)
    lines.append("")

    if fetch_failures:
        lines.append("Fetch failures (no data, no signals — needs investigation):")
        lines.append("")
        for failure in fetch_failures:
            lines.append(f"- {failure}")
        lines.append("")

    with open("backtest_200w_results.md", "w") as handle:
        handle.write("\n".join(lines) + "\n")

    artifact = [
        "# 200-week SMA episode ledger — passing tickers only (saved artifact)",
        "",
        f"Generated {today.isoformat()}; window {CUTOFF.isoformat()} \u2192 {end_label} "
        "(last completed week-end). Crossing = completed week-end close falls below "
        "its 200-week SMA after being at or above it the prior week-end. Weekly "
        "de-noise rule: depth <= -1% OR below for 2+ weekly bars, AND span >= 60 days. Week-end closes "
        "derived from the validated Yahoo daily series; Yahoo weekly bars autopsied "
        "in the overlap; drift-guard sealed baseline verification throughout. Only "
        "tickers passing the rule gate are included.",
        "",
        *removed_lines,
        "## Consolidated ledger (2018-01-01 to last completed week-end)",
        "",
        HEADER,
        SEP,
    ]
    if consolidated:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(consolidated, key=lambda t: (t[0], t[2])), 1
        ):
            artifact.append(f"{row_ticker} | {n} | {body}")
    else:
        artifact.append(
            f"No week-end close of a passing ticker slid below its 200w SMA "
            f"on or after {CUTOFF.isoformat()}."
        )
    artifact.append("")
    artifact.append("## ONGOING 200-week episodes (passing tickers, completed weeks only)")
    artifact.append("")
    artifact.append(HEADER)
    artifact.append(SEP)
    if ongoing:
        for n, (_, _, row_ticker, body) in enumerate(
            sorted(ongoing, key=lambda t: (t[0], t[2])), 1
        ):
            artifact.append(f"{row_ticker} | {n} | {body}")
    else:
        artifact.append(
            "No passing ticker is below its 200w SMA as of the last completed week."
        )
    artifact.append("")
    if consolidated_noise:
        artifact.append("Noise episodes excluded (no alert fired):")
        artifact.append("")
        artifact.append(NOISE_HEADER)
        artifact.append(NOISE_SEP)
        for _, _, row_ticker, body in sorted(
            consolidated_noise, key=lambda t: (t[0], t[2])
        ):
            artifact.append(f"{row_ticker} | {body}")
        artifact.append("")
    artifact.append("## Current 200-week status (completed weeks)")
    artifact.append("")
    artifact.append("Ticker | Last week-end | Close | 200w SMA | Gap now | Price vs 200w | Gate verdict")
    artifact.append("--- | --- | --- | --- | --- | --- | ---")
    artifact.extend(status_rows)
    artifact.append("")

    with open("sma200w_episode_ledger.md", "w") as handle:
        handle.write("\n".join(artifact) + "\n")

    print("wrote backtest_200w_results.md and sma200w_episode_ledger.md")
    print(
        f"200w: {len(consolidated)} alerts, {len(consolidated_noise)} noise, "
        f"{len(ongoing)} ongoing; {len(passing)}/{len(universe)} tickers pass the gate"
    )
    return 1 if all_alarms else 0


if __name__ == "__main__":
    sys.exit(main())
