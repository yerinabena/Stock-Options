"""20-month SMA episode ledger for the user's attached stocks.

Same episode-ledger format as the 50-month ETF ledger: a crossing is a
month-end close falling below its 20-month SMA after being at or above it on
the prior month-end. Monthly de-noise rule: depth <= -1% OR below for 2+
month-ends. Current status uses the completed-months convention
(fmean of the last 20 completed month-end closes, excluding the live month),
the convention verified against the user's TradingView screenshots.
"""

import sys
from datetime import date
from statistics import fmean

from backtest_50sma import (
    audit_series,
    crossings,
    fetch_stockanalysis_closes,
    fetch_yahoo_closes,
    qualifies,
    verify_event,
)

WINDOW = 20
CUTOFF = date(2018, 1, 1)
LEDGER_2024_START = date(2024, 1, 1)
FORWARD_START = date(2026, 11, 29)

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
SEP = "--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---"
NOISE_HEADER = "Ticker | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source"
NOISE_SEP = "--- | --- | --- | --- | --- | --- | --- | --- | --- | ---"


def monthly_sma20_completed(closes: list[float]) -> float | None:
    if len(closes) < WINDOW + 1:
        return None
    return fmean(closes[-(WINDOW + 1) : -1])


def actual_month_day(month_end: dict, label: date) -> date:
    return month_end.get((label.year, label.month), label)


def row_body(e, month_end, last_daily_date, refs) -> tuple:
    gap = (e["close"] - e["sma"]) / e["sma"]
    cross_actual = actual_month_day(month_end, e["date"])
    if e["exit_date"] is not None:
        exit_actual = actual_month_day(month_end, e["exit_date"])
        span = f"{(exit_actual - cross_actual).days} days"
        recovered = exit_actual.strftime("%a %Y-%m-%d")
        exit_gap = (e["exit_close"] - e["exit_sma"]) / e["exit_sma"]
        exit_note = f" (recovered +{exit_gap:.2%} above SMA)" if exit_gap > 0 else " (recovered at SMA)"
        recovered += exit_note
    else:
        exit_actual = None
        span = f"{(last_daily_date - cross_actual).days} days so far"
        recovered = f"ONGOING as of {last_daily_date.strftime('%a %Y-%m-%d')}"
    deepest = (
        f"{e['max_depth']:+.2%} on {actual_month_day(month_end, e['max_depth_date']).strftime('%a %Y-%m-%d')}"
        if e.get("max_depth") is not None
        else "n/a"
    )
    below = e["below_days"] if e["below_days"] is not None else "?"
    body = (
        f"{cross_actual.strftime('%a %Y-%m-%d')} | {e['close']:.2f} | "
        f"{e['sma']:.2f} | {gap:+.2%} | {below} | {span} | {recovered} | "
        f"{deepest} | {verify_event(e, refs, monthly=True)}"
    )
    return body, cross_actual, exit_actual


def render_rows(target: list, out: list[str]) -> None:
    out.append("# | Slid below | Close | 20m SMA | Gap | Months | Span | Recovered | Deepest | Cross-source")
    out.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    for n, e in enumerate(target, 1):
        body, _, _ = row_body(e, MONTH_END, LAST_DAILY_DATE, REFS)
        out.append(f"{n} | {body}")


MONTH_END = {}
LAST_DAILY_DATE = None
REFS = {}


def main() -> int:
    global MONTH_END, LAST_DAILY_DATE, REFS
    today = date.today()
    lines = [
        "# 20-month SMA episode ledger — attached stocks",
        "",
        f"Window: {CUTOFF.isoformat()} to {today.isoformat()}. Format identical to the "
        "50-month ETF ledger. Crossing = month-end close falls below its 20-month SMA "
        "after being at or above it the prior month-end. Monthly de-noise rule: "
        "depth <= -1% OR below for 2+ month-ends. Current status uses completed "
        "months only (verified TradingView convention).",
        "",
    ]
    consolidated: list[tuple] = []
    consolidated_noise: list[tuple] = []
    status_rows: list[str] = []
    fetch_failures: list[str] = []

    for ticker in STOCKS:
        try:
            monthly = fetch_yahoo_closes(ticker, "1mo", "max")
            daily = fetch_yahoo_closes(ticker, "1d", "10y")
        except Exception as error:
            fetch_failures.append(f"{ticker}: {error}")
            lines.append(f"## {ticker} — {STOCK_NAMES[ticker]}")
            lines.append("")
            lines.append(f"FETCH FAILED: {error}")
            lines.append("")
            continue

        m_dates = [d for d, _ in monthly]
        m_closes = [c for _, c in monthly]
        d_dates = [d for d, _ in daily]
        d_closes = [c for _, c in daily]
        audit = audit_series(m_dates, "monthly", 45) + audit_series(d_dates, "daily", 15)
        REFS = {}
        try:
            REFS, _ = fetch_stockanalysis_closes(ticker, CUTOFF)
        except Exception:
            REFS = {}
        coverage = (
            f"{min(REFS).isoformat()} to {max(REFS).isoformat()}" if REFS else "none"
        )
        MONTH_END = {}
        for d in d_dates:
            key = (d.year, d.month)
            if key not in MONTH_END or d > MONTH_END[key]:
                MONTH_END[key] = d
        LAST_DAILY_DATE = d_dates[-1]

        events = crossings(
            m_dates, m_closes, CUTOFF, last_index=len(m_closes) - 1, window=WINDOW
        )
        m_keep = [
            e for e in events
            if qualifies(e, e["below_days"] if e["below_days"] is not None else 0, monthly=True)
        ]
        m_noise = [e for e in events if e not in m_keep]

        lines.append(f"## {ticker} — {STOCK_NAMES[ticker]}")
        lines.append("")
        if audit:
            lines.append(f"- audit: {'; '.join(audit)}")
        else:
            lines.append("- audit: monthly and daily series clean")
        lines.append(f"- cross-source coverage: {coverage}")
        lines.append("")

        lines.append(
            f"### 20-month SMA episode ledger {CUTOFF.isoformat()} to date: "
            f"{len(m_keep)} verified alert(s); {len(m_noise)} noise episode(s) excluded"
        )
        lines.append("")
        if m_keep:
            render_rows(m_keep, lines)
        else:
            lines.append(
                f"No month-end close slid below the 20m SMA on or after {CUTOFF.isoformat()}."
            )
        lines.append("")

        for e in m_keep:
            body, cross_actual, exit_actual = row_body(e, MONTH_END, LAST_DAILY_DATE, REFS)
            consolidated.append((cross_actual, exit_actual, ticker, body))
        for e in m_noise:
            body, cross_actual, exit_actual = row_body(e, MONTH_END, LAST_DAILY_DATE, REFS)
            consolidated_noise.append((cross_actual, exit_actual, ticker, body))

        sma20 = monthly_sma20_completed(m_closes)
        if sma20 is None:
            status_rows.append(
                f"{ticker} | {d_dates[-1].strftime('%a %Y-%m-%d')} | {d_closes[-1]:.2f} | "
                f"insufficient history (< {WINDOW + 1} monthly bars) | -"
            )
        else:
            status_rows.append(
                f"{ticker} | {d_dates[-1].strftime('%a %Y-%m-%d')} | {d_closes[-1]:.2f} | "
                f"{sma20:.2f} | {(d_closes[-1] - sma20) / sma20:+.2%}"
            )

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
        f"Consolidated: {len(consolidated)} verified alerts across {len(STOCKS)} stocks, "
        f"{len(consolidated_noise)} noise episode(s) excluded."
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
    lines.append("Ticker | As of | Close | 20m SMA | Gap now")
    lines.append("--- | --- | --- | --- | ---")
    lines.extend(status_rows)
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
        "Same format and de-noise rules as the 50-month ETF ledger.",
        "",
        "## Current 20-month status",
        "",
        "Ticker | As of | Close | 20m SMA | Gap now",
        "--- | --- | --- | --- | ---",
        *status_rows,
        "",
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
    with open("sma20m_stocks_episode_ledger.md", "w") as handle:
        handle.write("\n".join(artifact) + "\n")

    print("wrote backtest_20sma_results.md and sma20m_stocks_episode_ledger.md")
    print(
        f"20m stocks: {len(consolidated)} alerts, {len(consolidated_noise)} noise, "
        f"{len(fetch_failures)} fetch failures"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
