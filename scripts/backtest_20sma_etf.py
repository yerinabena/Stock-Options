"""20-month SMA episode ledger for the 10 ETFs, counted from their 50m recovery.

The consolidated 50-month SMA episode ledger (2018-01-01 -> 2026-11-29) shows
every one of the 10 ETFs fully recovered above its 50m SMA. This ledger applies
the 20-month SMA to the same 10 ETFs over the same window and reports, in the
user's attached episode-ledger format:
  1. the full consolidated 20m ledger (2018-01-01 -> date),
  2. the post-recovery consolidated ledger: per ETF, 20m episodes starting
     after that ETF's last 50m recovery (anchor = latest recovery among its
     VERIFIED 50m episodes only, de-noise rule applied; noise episodes are
     excluded and ongoing episodes still block; ETFs never breached keep the
     full window),
  3. the rolling forward ledger (2026-11-29 -> no end date),
  4. current status with the rule check: price above 20m, 50m below 20m.

Same forensic data rule as the stocks 20m ledger: month-end closes are derived
from the Yahoo DAILY series (validated), Yahoo monthly bars fill only
pre-daily history and are autopsied against the daily-derived month-ends.
"""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))

from backtest_20sma import (
    CUTOFF,
    FORWARD_START,
    HEADER,
    NOISE_HEADER,
    NOISE_SEP,
    SEP,
    WINDOW,
    build_monthly_series,
    emit_removed_section,
    monthly_sma20_completed,
    row_body,
    rule_gate,
)
from drift_guard import drift_alarms, load as load_baseline
from backtest_50sma import (
    audit_series,
    crossings,
    fetch_stockanalysis_closes,
    fetch_yahoo_closes,
    monthly_sma_completed_window,
    qualifies,
)
from etf_sma_monitor import ETF_TICKERS, TICKER_NAMES

REPORT = "backtest_20sma_etf_results.md"
ARTIFACT = "sma20m_etf_episode_ledger.md"


def main() -> int:
    today = date.today()
    consolidated: list[tuple] = []
    consolidated_noise: list[tuple] = []
    post: list[tuple] = []
    post_noise: list[tuple] = []
    forward: list[tuple] = []
    anchors: list[str] = []
    status_rows: list[str] = []
    fetch_failures: list[str] = []
    rule_status: dict[str, list[str]] = {}
    rule_detail: dict[str, tuple[str, str, list[str], list[str], bool]] = {}
    baseline = load_baseline()
    sealed_month_end = baseline.get("month_end", {})
    all_alarms: list[str] = []

    lines = [
        "# 20-month SMA episode ledger — 10 ETFs (post-50m-recovery, rolling)",
        "",
        f"Window: {CUTOFF.isoformat()} to {today.isoformat()}. Same episode format and",
        "de-noise rule as the 50-month ETF ledger and the 20-month stock ledger.",
        "Crossing = month-end close falls below its 20-month SMA after being at or",
        "above it the prior month-end. Monthly de-noise rule: depth <= -1% OR below",
        "for 2+ month-ends. Month-end closes derived from the validated Yahoo daily",
        "series; Yahoo monthly bars only for pre-daily history, autopsied in overlap.",
        "Post-recovery anchor per ETF = latest recovery among its VERIFIED 50m",
        "episodes only (de-noise rule: depth <= -1% OR 2+ months below, AND span >= 60 days; noise",
        "episodes are excluded) in the consolidated 50-month SMA episode ledger",
        "(2018-01-01 -> 2026-11-29); an ongoing 50m episode still blocks the",
        "anchor; ETFs never breached their 50m SMA keep the full window from",
        "2018-01-01.",
        "",
    ]
    if all_alarms:
        lines.append(f"**DRIFT ALARM — {len(all_alarms)} sealed baseline violation(s); treat all numbers below as untrusted:**")
        lines.append("")
        lines.extend(f"- {a}" for a in all_alarms)
        lines.append("")

    for ticker in ETF_TICKERS:
        try:
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
            daily = fetch_yahoo_closes(ticker, "1d", "10y")
        except Exception as error:
            fetch_failures.append(f"{ticker}: {error}")
            rule_status[ticker] = [f"fetch failed: {error}"]
            lines.append(f"## {ticker} — {TICKER_NAMES[ticker]}")
            lines.append("")
            lines.append(f"FETCH FAILED: {error}")
            lines.append("")
            continue

        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        series, autopsy = build_monthly_series(daily, monthly)
        s_dates = [d for d, _ in series]
        s_closes = [c for _, c in series]
        sealed = sealed_month_end.get(ticker, {})
        alarms = drift_alarms(
            ticker, series, sealed, window_start=d_dates[0] if d_dates else None
        )
        all_alarms.extend(alarms)
        audit = audit_series(d_dates, "daily", 15) + audit_series(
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

        events50 = crossings(
            s_dates, s_closes, CUTOFF, last_index=len(s_closes) - 1, window=50
        )
        rec50 = [
            e["exit_date"] for e in events50
            if e["exit_date"] is not None
            and qualifies(
                e,
                e["below_days"] if e["below_days"] is not None else 0,
                e.get("span_days"),
                monthly=True,
            )
        ]
        anchor = max(rec50) if rec50 else CUTOFF
        ongoing50 = [e for e in events50 if e["exit_date"] is None]
        if ongoing50:
            anchor = CUTOFF
        anchors.append(
            f"{ticker}: 50m episodes since 2018-01-01 = {len(events50)} "
            f"({len(rec50)} verified after de-noise, {len(ongoing50)} ongoing); "
            f"last verified 50m recovery = "
            f"{max(rec50).strftime('%a %Y-%m-%d') if rec50 else 'never breached (full window from start)'}; "
            f"20m ledger counted from {anchor.strftime('%a %Y-%m-%d')}"
        )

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
        m_post = [e for e in m_keep if e["date"] > anchor]
        m_post_noise = [e for e in m_noise if e["date"] > anchor]

        lines.append(f"## {ticker} — {TICKER_NAMES[ticker]}")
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
        lines.append(f"- 50m recovery anchor: {anchors[-1]}")
        lines.append("")
        lines.append(
            f"### 20-month SMA episode ledger {CUTOFF.isoformat()} to date: "
            f"{len(m_keep)} verified alert(s); {len(m_noise)} noise episode(s) excluded"
        )
        lines.append("")
        if m_keep:
            lines.append("# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
            lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
            for n, e in enumerate(m_keep, 1):
                lines.append(f"{n} | {row_body(e, last_daily_date, refs, sealed)}")
        else:
            lines.append(
                f"No month-end close slid below the 20m SMA on or after {CUTOFF.isoformat()}."
            )
        lines.append("")

        for e in m_keep:
            consolidated.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))
        for e in m_noise:
            consolidated_noise.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))
        for e in m_post:
            post.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))
        for e in m_post_noise:
            post_noise.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))

        fwd = [
            e for e in m_keep
            if e["date"] >= FORWARD_START
            or (e["exit_date"] is not None and e["date"] < FORWARD_START <= e["exit_date"])
            or (e["exit_date"] is None and e["date"] < FORWARD_START)
        ]
        for e in fwd:
            forward.append((e["date"], e["exit_date"], ticker, row_body(e, last_daily_date, refs, sealed)))

        sma20 = monthly_sma20_completed(s_closes)
        sma50 = monthly_sma_completed_window(s_closes, 50)
        sma200 = monthly_sma_completed_window(s_closes, 200)
        close = d_closes[-1]
        failed, warnings, caveat200 = rule_gate(sma20, sma50, sma200, close)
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
            None,
        )
        if sma20 is None:
            status_rows.append(
                f"{ticker} | {last_daily_date.strftime('%a %Y-%m-%d')} | {close:.2f} | "
                f"insufficient history (< {WINDOW + 1} monthly bars) | - | "
                + (f"{sma50:.2f}" if sma50 is not None else "insufficient history (< 51 monthly bars)")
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

    def emit_consolidated(title: str, rows: list[tuple]) -> None:
        lines.append(title)
        lines.append("")
        lines.append(HEADER)
        lines.append(SEP)
        if rows:
            for n, (_, _, row_ticker, body) in enumerate(
                sorted(rows, key=lambda t: (t[0], t[2])), 1
            ):
                lines.append(f"{row_ticker} | {n} | {body}")
        else:
            lines.append(
                f"No verified alert in this window. This table fills automatically "
                f"the moment any month-end close crosses below its 20m SMA."
            )
        lines.append("")

    removed = [t for t in ETF_TICKERS if rule_status.get(t)]
    passing = [t for t in ETF_TICKERS if not rule_status.get(t)]
    consolidated = [t for t in consolidated if t[2] in passing]
    post = [t for t in post if t[2] in passing]
    forward = [t for t in forward if t[2] in passing]

    removed_lines: list[str] = []
    emit_removed_section(removed_lines, removed, passing, rule_detail, universe=list(ETF_TICKERS))
    lines.extend(removed_lines)

    emit_consolidated(
        "## All 10 ETFs — consolidated 20-month SMA episode ledger (2018-01-01 → 2026-11-29)",
        consolidated,
    )
    lines.append(
        f"Consolidated: {len(consolidated)} verified alerts across {len(passing)} of "
        f"{len(ETF_TICKERS)} ETFs ({len(removed)} removed — failed the 20m > 50m > 200m "
        f"rule, see removal section), {len(consolidated_noise)} noise episode(s) excluded "
        "(monthly de-noise: depth <= -1% OR below for 2+ month-ends, AND calendar span >= 60 days)."
    )
    lines.append("")
    lines.append("Post-50m-recovery anchors (from the consolidated 50m ledger):")
    lines.append("")
    lines.extend(f"- {a}" for a in anchors)
    lines.append("")
    emit_consolidated(
        "## All 10 ETFs — consolidated 20-month SMA episode ledger (after the 50m recovery of all 10 ETFs → 2026-11-29)",
        post,
    )
    lines.append(
        f"Post-recovery consolidated: {len(post)} verified alerts, "
        f"{len(post_noise)} noise episode(s) excluded after the anchors above; "
        f"{len(removed)} ETFs removed by the 20m > 50m > 200m rule gate."
    )
    lines.append("")
    emit_consolidated(
        "## All 10 ETFs — consolidated 20-month SMA episode ledger (2026-11-29 → rolling, no end date)",
        forward,
    )
    lines.append("## Current 20-month status (completed months, fresh data at run time)")
    lines.append("")
    lines.append(
        "Rule check per ticker: price must be ABOVE all three of the 20-month, "
        "50-month and 200-month SMAs; the 20-month SMA must be ABOVE the 50-month "
        "SMA; and both the 20m and 50m SMAs must be ABOVE the 200-month SMA."
    )
    lines.append("")
    lines.append("Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m")
    lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    lines.extend(status_rows)
    lines.append("")
    breaches = [r for r in status_rows if "NO —" in r]
    if breaches:
        lines.append(f"Rule breaches: {len(breaches)} — see NO rows above.")
    else:
        lines.append(
            "Rule check: all ETFs with sufficient history hold price above the 20m, "
            "50m and 200m SMAs, with the 20m SMA above the 50m SMA and both the 20m "
            "and 50m SMAs above the 200m SMA."
        )
    lines.append("")

    if consolidated_noise or post_noise:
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

    with open(REPORT, "w") as handle:
        handle.write("\n".join(lines) + "\n")

    artifact = [
        "# 20-month SMA episode ledger — 10 ETFs (saved artifact)",
        "",
        f"Generated {today.isoformat()}; window {CUTOFF.isoformat()} to date. "
        "Month-end closes derived from the validated Yahoo daily series. "
        "Post-recovery anchor = latest VERIFIED 50m recovery per ETF (de-noise",
        "rule applied; noise episodes excluded; ongoing episodes block).",
        "",
        "## Current 20-month status (with rule check: price above 20m/50m/200m, 20m above 50m, both above 200m)",
        "",
        "Ticker | As of | Close | 20m SMA | Gap now | 50m SMA | Price>20m | Price>50m | 20m>50m | 200m SMA | Price>200m | 20m>200m | 50m>200m",
        "--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---",
        *status_rows,
        "",
        *removed_lines,
        "## Post-50m-recovery anchors",
        "",
        *anchors,
        "",
    ]
    artifact.extend(lines[lines.index("## All 10 ETFs — consolidated 20-month SMA episode ledger (2018-01-01 → 2026-11-29)"):])
    with open(ARTIFACT, "w") as handle:
        handle.write("\n".join(artifact) + "\n")

    print(f"wrote {REPORT} and {ARTIFACT}")
    print(
        f"20m ETFs: {len(consolidated)} alerts full window, {len(post)} post-recovery, "
        f"{len(consolidated_noise)} noise, {len(fetch_failures)} fetch failures"
    )
    if all_alarms:
        print(f"DRIFT ALARM: {len(all_alarms)} sealed baseline violation(s)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
