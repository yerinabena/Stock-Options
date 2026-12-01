"""Simulation lab for the quality gates — runs fully OFFLINE from the sealed baseline.

Three experiments, no network, no drift (sealed data only):

  1. Pass-rule strictness: warn-only vs STRICT stack ordering (20m > 50m > 200m)
     across all 28 tickers — quantifies exactly which tickers would flip.
  2. Monthly/weekly de-noise sensitivity: verified-episode counts over a grid of
     (gap %, bars, span) thresholds — shows whether the mandated thresholds sit
     on a plateau or on a knife edge.
  3. Daily de-noise sensitivity: same, over a (bars, span) grid, cutoff 2024-01-01.

Exit code 0 always (reporting tool, not a gate). Current-parameter counts are
marked and their plateau sensitivity is summarized at the end.
"""

from __future__ import annotations

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))

import drift_guard
from backtest_50sma import crossings
from sma_common import ETF_TICKERS, STOCKS, monthly_sma_completed_window, rising_check

CUTOFF_MONTHLY = date(2018, 1, 1)
CUTOFF_DAILY = date(2024, 1, 1)

# Mandated (current) parameters
CUR_GAP, CUR_BARS_M, CUR_SPAN_M = 0.01, 2, 60
CUR_BARS_D, CUR_SPAN_D = 4, 4


def sealed_pairs(kind: str, ticker: str, collapse: bool) -> list[tuple[date, float]]:
    raw = drift_guard.load()[kind][ticker]
    pairs = sorted((date.fromisoformat(d), float(v)) for d, v in raw.items())
    if collapse:
        pairs = drift_guard.collapse_month_pairs(pairs)
    return pairs


def qualifies_grid(event, gap: float, bars: int, span: int) -> bool:
    g = (event["close"] - event["sma"]) / event["sma"]
    if not (g <= -gap or event["below_days"] >= bars):
        return False
    sd = event.get("span_days")
    return sd is None or sd >= span


def sim_pass_rule() -> None:
    print("=" * 100)
    print("SIMULATION 1 — pass rule: warn-only (current) vs STRICT stack ordering (20m > 50m > 200m)")
    print("=" * 100)
    flips: list[str] = []
    warn_only_pass: list[str] = []
    strict_pass: list[str] = []
    for ticker in list(ETF_TICKERS) + list(STOCKS):
        pairs = sealed_pairs("month_end", ticker, collapse=True)
        closes = [c for _, c in pairs]
        close = closes[-1]
        s20 = monthly_sma_completed_window(closes, 20)
        s50 = monthly_sma_completed_window(closes, 50)
        s200 = monthly_sma_completed_window(closes, 200)
        rising2 = rising_check(pairs)[0] if ticker in STOCKS else True
        price_ok = (
            s20 is not None and close > s20
            and (s50 is None or close > s50)
            and (s200 is None or close > s200)
        )
        rising_ok = rising2 is not False
        warn_only = price_ok and rising_ok
        if s200 is None:
            order_ok = True
        elif s50 is None:
            order_ok = s20 > s200
        else:
            order_ok = s20 > s50 and s50 > s200 and s20 > s200
        strict = warn_only and order_ok
        if s200 is not None and not order_ok:
            flips.append(ticker)
        tag = "FLIP" if warn_only != strict else "same"
        fmt = lambda v: f"{v:9.2f}" if v is not None else "    n/a  "
        s200txt = fmt(s200)
        order_txt = "" if s200 is None else ("order OK " if order_ok else "ORDER BAD")
        if warn_only:
            warn_only_pass.append(ticker)
        if strict:
            strict_pass.append(ticker)
        print(
            f"{ticker:>5}: close {close:9.2f}  20m {fmt(s20)}  50m {fmt(s50)}  200m {s200txt}"
            f"  {order_txt:<9} warn-only {'PASS' if warn_only else 'fail':<4} ->"
            f" strict {'PASS' if strict else 'fail':<4} [{tag}]"
        )
    print(
        f"\nwarn-only pass: {len(warn_only_pass)}/{len(ETF_TICKERS)+len(STOCKS)}"
        f"  {warn_only_pass}"
    )
    print(f"strict    pass: {len(strict_pass)}/{len(ETF_TICKERS)+len(STOCKS)}  {strict_pass}")
    print(f"tickers that FLIP pass->fail under strict ordering: {flips or 'none'}\n")


def sim_monthly_denoise() -> None:
    print("=" * 100)
    print("SIMULATION 2 — monthly/weekly de-noise sensitivity (cutoff 2018-01-01, verified-episode counts)")
    print("=" * 100)
    events_by_win: dict[int, list] = {}
    for win in (20, 50):
        evs = []
        for ticker in list(ETF_TICKERS) + list(STOCKS):
            pairs = sealed_pairs("month_end", ticker, collapse=True)
            dates = [d for d, _ in pairs]
            closes = [c for _, c in pairs]
            evs += crossings(dates, closes, CUTOFF_MONTHLY, last_index=len(closes) - 1, window=win)
        events_by_win[win] = evs
    gaps = [0.0, 0.005, 0.01, 0.015, 0.02]
    bars_opts = [1, 2, 3]
    spans = [0, 40, 60, 90, 120]
    print(f"{'gap':>6} {'bars':>4} | " + " ".join(f"span>={s:<3}" for s in spans) + "   (w20 | w50 counts)")
    for gap in gaps:
        for bars in bars_opts:
            row_w20 = [sum(1 for e in events_by_win[20] if qualifies_grid(e, gap, bars, s)) for s in spans]
            row_w50 = [sum(1 for e in events_by_win[50] if qualifies_grid(e, gap, bars, s)) for s in spans]
            mark = " <== CURRENT" if (gap, bars) == (CUR_GAP, CUR_BARS_M) else ""
            print(
                f"{gap:>6.3f} {bars:>4} | "
                + " ".join(f"{a:>4}/{b:<4}" for a, b in zip(row_w20, row_w50))
                + mark
            )
    # plateau check on the current cell: one-axis steps
    cur20 = sum(1 for e in events_by_win[20] if qualifies_grid(e, CUR_GAP, CUR_BARS_M, CUR_SPAN_M))
    cur50 = sum(1 for e in events_by_win[50] if qualifies_grid(e, CUR_GAP, CUR_BARS_M, CUR_SPAN_M))
    print(f"\ncurrent cell (gap {CUR_GAP}, bars {CUR_BARS_M}, span {CUR_SPAN_M}): w20={cur20}  w50={cur50}")
    for label, alt in (
        ("span 60->40", (CUR_GAP, CUR_BARS_M, 40)),
        ("span 60->90", (CUR_GAP, CUR_BARS_M, 90)),
        ("gap 1%->0.5%", (0.005, CUR_BARS_M, CUR_SPAN_M)),
        ("gap 1%->2%", (0.02, CUR_BARS_M, CUR_SPAN_M)),
        ("bars 2->3", (CUR_GAP, 3, CUR_SPAN_M)),
    ):
        n20 = sum(1 for e in events_by_win[20] if qualifies_grid(e, *alt))
        n50 = sum(1 for e in events_by_win[50] if qualifies_grid(e, *alt))
        print(f"  {label:<14}: w20 {cur20}->{n20} ({n20-cur20:+d})   w50 {cur50}->{n50} ({n50-cur50:+d})")
    print()


def sim_daily_denoise() -> None:
    print("=" * 100)
    print("SIMULATION 3 — daily de-noise sensitivity (cutoff 2024-01-01, verified-episode counts)")
    print("=" * 100)
    evs = []
    for ticker in list(ETF_TICKERS) + list(STOCKS):
        pairs = sealed_pairs("daily", ticker, collapse=False)
        dates = [d for d, _ in pairs]
        closes = [c for _, c in pairs]
        evs += crossings(dates, closes, CUTOFF_DAILY, last_index=len(closes) - 1, window=50)
    bars_opts = [2, 3, 4, 5, 6]
    spans = [2, 3, 4, 5, 7, 10]
    print(f"{'bars':>4} | " + " ".join(f"span>={s:<3}" for s in spans))
    for bars in bars_opts:
        row = [
            sum(
                1
                for e in evs
                if e["below_days"] >= bars
                and (e.get("span_days") is None or e["span_days"] >= s)
            )
            for s in spans
        ]
        mark = " <== CURRENT" if bars == CUR_BARS_D else ""
        print(f"{bars:>4} | " + " ".join(f"{n:>5}" for n in row) + mark)
    cur = sum(
        1
        for e in evs
        if e["below_days"] >= CUR_BARS_D and (e.get("span_days") is None or e["span_days"] >= CUR_SPAN_D)
    )
    print(f"\ncurrent cell (bars {CUR_BARS_D}, span {CUR_SPAN_D}): {cur}")
    for label, (b, s) in (
        ("bars 4->3", (3, CUR_SPAN_D)),
        ("bars 4->5", (5, CUR_SPAN_D)),
        ("span 4->3", (CUR_BARS_D, 3)),
        ("span 4->5", (CUR_BARS_D, 5)),
        ("span 4->7", (CUR_BARS_D, 7)),
    ):
        n = sum(1 for e in evs if e["below_days"] >= b and (e.get("span_days") is None or e["span_days"] >= s))
        print(f"  {label:<10}: {cur}->{n} ({n-cur:+d})")
    print(f"\ntotal raw daily crossings (before de-noise): {len(evs)}")


def main() -> int:
    sim_pass_rule()
    sim_monthly_denoise()
    sim_daily_denoise()
    return 0


if __name__ == "__main__":
    sys.exit(main())
