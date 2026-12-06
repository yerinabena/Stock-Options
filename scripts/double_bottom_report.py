"""Standing double-bottom report — 50-month SMA, uptrend pullback (T1 above).

Rule (user-mandated; detector hardened across v1-v5; the below-SMA
orientation was removed 2026-12 after the zero-bias head-to-head showed
the above-SMA walk converts significantly better, 30.1% vs 18.9%, p=0.0035):
  T1  a >= 15% drawdown trough (close <= 85% of the prior 60-trading-day high,
      local minimum within +/-10 days) printing while price is ABOVE the
      50-month SMA (50 completed true month-end closes strictly before the
      day's month).
  Bounce  a rally of >= +10% off T1 (peak = running maximum).
  Retest  the first close back into the T1 zone (<= 1.03 * T1) at least
      15 trading days after T1 (earlier zone entries are T1 churn, not a
      retest).
  T2  the low of the retest attempt, held until the close recovers above
      1.03 * T1.  A close below 0.97 * T1 breaks the pattern (lower low).
  Confirmation  a rally of >= +10% off T2 within 120 trading days.

Feed safety (the v5 structural-gap fixes, kept verbatim):
  F1  month-end closes come from build_monthly_series (daily-derived
      month-ends win; the raw Yahoo 1mo feed is contaminated — weekly bars
      for CRWD/PLTR/ALAB/BSY/DDOG/IOT/MDB, daily for SKHY/CHYM, quarterly
      for AAPL/AMAT/AMD/IBM/LRCX/MSFT/MU/ORCL/TXN/CDNS/GLW).
  F2  per-ticker validity: only genuine-monthly feeds may use pre-daily-
      coverage months; every other ticker's 50-bar window must lie fully
      inside daily coverage (daily history is capped at 10y — F3), so those
      tickers become valid around Mar 2021.
  F4  zone entries within 15 trading days of T1 are ignored (churn).
  F5  sequential anatomy with lower-low invalidation.

Event-level accounting (forensic audit N1/N2/N4): the detection walk is
  untouched; the published tables count EPISODES — same-bottom duplicate
  T1s collapse to one event (N1), continuations where the prior confirmed
  T2 becomes the next T1 are suppressed from the confirmed table and kept
  in a separate audit-trail section (N2), and candidates whose retest
  never formed are summarized instead of listed row by row (N4).

Failure-cost forensics: for every BROKE-below-T1 near-miss the report
  quantifies what riding the failed pattern would have cost — the loss at
  the F5 exit trigger (close < 97% of T1), the final break low, and the
  eventual low within the pattern horizon — per scan and per stock.
  Pure helpers: failure_cost_row / failure_cost_summary.

F6 T2-quality gate (added 2026-12-06, user-approved): the retest low T2
  must hold >= 95% of T1. Evidence from the 2018-to-date audit: ALL 94
  BROKE failures printed their T2 BELOW T1 (81 of 94 more than 5% below),
  while only 4 of 149 confirmed signals did — a deeper "retest" is a
  failed base, not a double bottom. The gate removes 86% of BROKE cases
  up front for a 2.7% pass cost; rejected candidates keep full audit rows
  (F6 why-label, would-have-confirmed counterfactual, F5-later flag).

Universe is sma_common.STOCKS, so the report auto-expands with the universe.
Output: double_bottom_report.md at the repo root (attached to the Friday
ledger email by scripts/email_report.py). DRY_RUN=1 prints to stdout.

Usage:
  python scripts/double_bottom_report.py                 # write the report
  DRY_RUN=1 python scripts/double_bottom_report.py       # preview only
"""

from __future__ import annotations

import os
import statistics
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from sma_common import (  # noqa: E402
    STOCKS,
    build_monthly_series,
    fetch_yahoo_closes,
    month_end_map,
)

START = date(2018, 1, 1)

# --- confirmed rule constants -------------------------------------------------
LOOKBACK_HIGH_DAYS = 60     # prior high window for the T1 drawdown
LOCAL_MIN_RADIUS = 10       # T1 must be the lowest close within +/-10 days
DRAWDOWN_MAX = 0.15         # T1 <= (1 - 15%) * prior 60-day high
SMA_WINDOW = 50             # 50 completed month-end closes
RETEST_ZONE = 1.03          # retest zone: close <= 1.03 * T1
BREAK_LEVEL = 0.97          # invalidation: close < 0.97 * T1 (lower low)
T2_QUALITY_FLOOR = 0.95     # F6: the retest low must hold >= 95% of T1
MIN_BOUNCE = 0.10           # rally off T1 before the retest counts
MIN_RALLY = 0.10            # confirmation rally off T2
RALLY_WINDOW = 120          # trading days allowed for the T2 rally
SEPARATION_DAYS = 15        # trading days T1 -> zone entry (F4 churn filter)
PATTERN_HORIZON_DAYS = 600  # calendar days from T1 within which it must resolve
DEDUP_DAYS = 10             # candidate T1s within 10 days are the same trough
CASCADE_LINK_DAYS = 3       # T1 within 3d of the prior event's T2 = continuation, not a fresh bottom

RULES_SUMMARY = (
    f"T1 = >={DRAWDOWN_MAX:.0%} drawdown trough while price is ABOVE the "
    f"{SMA_WINDOW}-month SMA (uptrend pullback); bounce >={MIN_BOUNCE:.0%}; "
    f"retest <={RETEST_ZONE:.0%} of T1 at least {SEPARATION_DAYS} trading days "
    f"later; lower low <{BREAK_LEVEL:.0%} of T1 invalidates; confirmation "
    f">={MIN_RALLY:.0%} off T2 within {RALLY_WINDOW} trading days; "
    f"T2 must hold >={T2_QUALITY_FLOOR:.0%} of T1 (F6 quality gate)."
)


def collapse_events(
    events: list[dict], cascades: bool = True
) -> tuple[list[dict], int, list[dict]]:
    """Event-level noise removal (forensic audit findings N1 + N2).

    Pure post-processing on detector output — the detection walk itself is
    untouched, so every raw row is still auditable.

    N1  same-bottom dedup: several T1s can resolve into the SAME T2 (one
        physical bottom fed by two trough candidates).  Keep one event per
        (implied stock,) T2 — the one with the EARLIEST T1 (the trough that
        started the episode).  Returns the number of duplicate rows removed.
    N2  cascade suppression: a T1 that starts within CASCADE_LINK_DAYS of
        the previous event's T2 is the same ongoing episode continuing (the
        prior T2 literally became the next T1 — e.g. AMD 2021's triple
        chain), not a fresh double bottom.  The chain head is kept; links
        are returned separately so nothing is silently discarded.

    Events need 't1' and 't2' (t2 may be None for no-retest near-misses —
    those are only N1-deduped and never cascade-suppressed).
    Returns (kept_events, n_dups_removed, cascade_links).
    """
    # N1 — one event per T2, earliest T1 wins; t2=None events (no-retest
    # near-misses) have no shared bottom, so they pass through individually
    by_t2: dict[date, dict] = {}
    no_t2: list[dict] = []
    for e in events:
        t2 = e.get("t2")
        if t2 is None:
            no_t2.append(e)
            continue
        cur = by_t2.get(t2)
        if cur is None or e["t1"] < cur["t1"]:
            by_t2[t2] = e
    unique = sorted(list(by_t2.values()) + no_t2, key=lambda e: e["t1"])
    n_dups = len(events) - len(unique)
    if not cascades:
        return unique, n_dups, []

    # N2 — episode-chain collapse (passes always have a T2; nears may not)
    kept: list[dict] = []
    links: list[dict] = []
    last_t2: date | None = None
    for e in unique:
        if (
            last_t2 is not None
            and e.get("t2") is not None
            and abs((e["t1"] - last_t2).days) <= CASCADE_LINK_DAYS
        ):
            e = dict(e)
            e["cascade_of_t2"] = last_t2
            links.append(e)
        else:
            kept.append(e)
        last_t2 = e.get("t2") or last_t2
    return kept, n_dups, links


def feed_kind(monthly: list[tuple[date, float]]) -> str:
    """Modal bar spacing of the raw Yahoo monthly feed (the v5 classifier)."""
    spans = [(monthly[i + 1][0] - monthly[i][0]).days for i in range(len(monthly) - 1)]
    if not spans:
        return "DAILY"
    modal, _ = Counter(spans).most_common(1)[0]
    if modal >= 28:
        return "MONTHLY"
    if modal == 7:
        return "WEEKLY"
    return "DAILY"


def month_points(
    daily: list[tuple[date, float]],
    monthly: list[tuple[date, float]],
    start: date = START,
) -> tuple[list[tuple], str, list[str]]:
    """Per-trading-day points with the engine-safe 50m SMA.

    Returns (points, feed_kind, autopsy) where each point is
    (day, close, below_50m, sma50, window_valid).
    """
    series, autopsy = build_monthly_series(daily, monthly)
    kind = feed_kind(monthly)
    me = month_end_map(daily)
    first_daily_month = min(me.keys()) if me else None
    mdates = [d for d, _c in series]
    mvals = [c for _d, c in series]
    pts: list[tuple] = []
    for d, c in daily:
        if d < start:
            continue
        win = [
            (md, v)
            for md, v in zip(mdates, mvals)
            if (md.year, md.month) < (d.year, d.month)
        ]
        if len(win) < SMA_WINDOW + 1:
            continue
        window = win[-SMA_WINDOW:]
        if kind == "MONTHLY":
            ok = True  # F2: genuine monthly feed, pre-daily months are real
        else:
            ok = all(
                (md.year, md.month) >= first_daily_month for md, _ in window
            )
        sma = sum(v for _md, v in window) / SMA_WINDOW
        pts.append((d, c, c < sma, sma, ok))
    return pts, kind, autopsy


def detect(
    daily: list[tuple[date, float]],
    monthly: list[tuple[date, float]],
    start: date = START,
) -> dict:
    """Run the full detector on one ticker's data. Pure — no network.

    T1 must print while price is ABOVE the 50-month SMA (uptrend pullback
    double bottoms).  The below-SMA orientation was removed 2026-12: the
    zero-bias head-to-head (PR #19/#20 analysis) showed the above-SMA walk
    converts significantly better (30.1% vs 18.9%, p=0.0035) with far
    shallower failure tails, so only it is published.
    """
    pts, kind, autopsy = month_points(daily, monthly, start)
    result: dict = {
        "kind": kind,
        "autopsy": autopsy,
        "valid": bool(pts) and any(p[4] for p in pts),
        "passes": [],
        "nears": [],
        "pts": pts,
    }
    if not result["valid"]:
        return result

    n = len(pts)
    cands: list[tuple[int, date, float]] = []
    for k in range(LOOKBACK_HIGH_DAYS, n):
        d1, c1, _b1, _s1, ok = pts[k]
        if not ok:
            continue
        prior = [c for _d, c, _b, _s, _o in pts[k - LOOKBACK_HIGH_DAYS : k + 1]]
        if c1 > max(prior) * (1 - DRAWDOWN_MAX):
            continue
        lo = min(
            c for _d, c, _b, _s, _o in pts[max(0, k - LOCAL_MIN_RADIUS) : min(n, k + LOCAL_MIN_RADIUS + 1)]
        )
        if c1 > lo:
            continue
        if c1 <= _s1:  # T1 strictly above the 50m SMA (uptrend pullback)
            continue
        cands.append((k, d1, c1))

    seen: list[date] = []
    for k, d1, c1 in cands:
        if any(abs((d1 - sd).days) <= DEDUP_DAYS for sd in seen):
            continue
        seen.append(d1)
        horizon = d1 + timedelta(days=PATTERN_HORIZON_DAYS)
        peak, jp = c1, k
        retest: tuple[int, float] | None = None
        broken: tuple[int, float] | None = None
        m = k + 1
        while m < n and pts[m][0] <= horizon:
            dm, cm, bm, sm, ok = pts[m]
            if cm > peak:
                peak, jp = cm, m
            if cm <= c1 * RETEST_ZONE and (m - k) >= SEPARATION_DAYS:  # F4
                low, lm = cm, m
                j = m + 1
                while j < n and pts[j][0] <= horizon:
                    dj, cj, bj, sj, oj = pts[j]
                    if cj > c1 * RETEST_ZONE:
                        break
                    if cj < low:
                        low, lm = cj, j
                    if cj < c1 * BREAK_LEVEL:  # F5: lower low invalidates
                        broken = (lm, low)
                    j += 1
                retest = (lm, low)
                break
            m += 1

        bounce = peak / c1 - 1
        if bounce < MIN_BOUNCE:
            result["nears"].append(
                {
                    "t1": d1, "t1_close": c1, "peak_date": pts[jp][0],
                    "peak": peak, "t2": None, "t2_close": None,
                    "t1_t2_days": None, "sma_at_t2": None,
                    "why": f"bounce {bounce:.0%} < {MIN_BOUNCE:.0%} before any retest",
                }
            )
            continue
        if retest is None:
            # E2: if the 600-day horizon runs past the last data point, the
            # pattern may still resolve - label it open, not failed.
            open_end = d1 + timedelta(days=PATTERN_HORIZON_DAYS) > pts[-1][0]
            suffix = " \u2014 horizon still open at data end" if open_end else ""
            best = None
            for mm in range(jp + 1, min(n, jp + 300)):
                rel = pts[mm][1] / c1 - 1
                if best is None or abs(rel) < abs(best[1]):
                    best = (mm, rel)
            if best:
                result["nears"].append(
                    {
                        "t1": d1, "t1_close": c1, "peak_date": pts[jp][0],
                        "peak": peak, "t2": pts[best[0]][0],
                        "t2_close": pts[best[0]][1],
                        "t1_t2_days": (pts[best[0]][0] - d1).days,
                        "sma_at_t2": pts[best[0]][3],
                        "why": (
                            "retest never entered "
                            f"{RETEST_ZONE:.0%} zone (closest {best[1]:+.1%})"
                            f"{suffix}"
                        ),
                    }
                )
            else:
                # E1: never lose a candidate silently - with no data after
                # the peak there is nothing to evaluate; report it unresolved.
                result["nears"].append(
                    {
                        "t1": d1, "t1_close": c1, "peak_date": pts[jp][0],
                        "peak": peak, "t2": None, "t2_close": None,
                        "t1_t2_days": None, "sma_at_t2": None,
                        "why": (
                            "no data after the peak to evaluate a retest "
                            f"\u2014 unresolved{suffix}"
                        ),
                    }
                )
            continue

        lm, c2 = retest
        d2 = pts[lm][0]
        rel = c2 / c1 - 1
        if rel < -(1 - T2_QUALITY_FLOOR):  # F6: T2 must hold >= 95% of T1
            # Full audit row: counterfactual rally (would this T2 have
            # confirmed?) and whether F5 fired later, so the report can
            # price the gate's pass cost and failure kill.
            would_rally = 0.0
            for r in range(lm + 1, min(n, lm + 1 + RALLY_WINDOW)):
                would_rally = max(would_rally, pts[r][1] / c2 - 1)
            result["nears"].append(
                {
                    "t1": d1, "t1_close": c1, "peak_date": pts[jp][0],
                    "peak": peak, "t2": d2, "t2_close": c2,
                    "t1_t2_days": (d2 - d1).days, "sma_at_t2": pts[lm][3],
                    "f6": True, "f5_later": bool(broken),
                    "would_rally": would_rally,
                    "why": (
                        f"F6 quality gate: T2 {rel:+.1%} vs T1 (must hold "
                        f">={T2_QUALITY_FLOOR:.0%} of T1)"
                    ),
                }
            )
            continue
        if broken:
            result["nears"].append(
                {
                    "t1": d1, "t1_close": c1, "peak_date": pts[jp][0],
                    "peak": peak, "t2": d2, "t2_close": c2,
                    "t1_t2_days": (d2 - d1).days, "sma_at_t2": pts[lm][3],
                    "why": (
                        f"retest BROKE below T1: lower low {broken[1]:.2f} "
                        f"on {pts[broken[0]][0]}"
                    ),
                }
            )
            continue
        rally = 0.0
        for r in range(lm + 1, min(n, lm + 1 + RALLY_WINDOW)):
            rally = max(rally, pts[r][1] / c2 - 1)
        if rally < MIN_RALLY:
            pending = (n - lm) < RALLY_WINDOW
            result["nears"].append(
                {
                    "t1": d1, "t1_close": c1, "peak_date": pts[jp][0],
                    "peak": peak, "t2": d2, "t2_close": c2,
                    "t1_t2_days": (d2 - d1).days, "sma_at_t2": pts[lm][3],
                    "why": (
                        f"rally off T2 only {rally:.0%} (<{MIN_RALLY:.0%})"
                        + (" — confirmation window still open" if pending else "")
                    ),
                }
            )
            continue
        result["passes"].append(
            {
                "t1": d1, "t1_close": c1, "peak_date": pts[jp][0], "peak": peak,
                "t2": d2, "t2_close": c2, "t1_t2_days": (d2 - d1).days,
                "sma_at_t2": pts[lm][3], "rally": rally,
            }
        )
    return result


def fetch_all() -> dict[str, dict]:
    """Fetch live data and run the detector for every stock (network)."""
    out: dict[str, dict] = {}
    for ticker in STOCKS:
        monthly = fetch_yahoo_closes(ticker, "1mo", "max")
        daily = fetch_yahoo_closes(ticker, "1d", "10y")  # F3: Yahoo caps at 10y
        out[ticker] = detect(daily, monthly)
    return out


def _collapse_per_ticker(
    results: dict[str, dict], key: str, cascades: bool = True
) -> tuple[list[tuple[str, dict]], int, list[tuple[str, dict]]]:
    """Apply collapse_events per ticker (cascade linkage is same-stock only)."""
    kept: list[tuple[str, dict]] = []
    dups = 0
    links: list[tuple[str, dict]] = []
    for t, r in sorted(results.items()):
        events = r[key]
        k, nd, lk = collapse_events(events, cascades=cascades)
        kept.extend((t, e) for e in k)
        dups += nd
        links.extend((t, e) for e in lk)
    kept.sort(key=lambda x: (x[0], x[1]["t1"]))
    links.sort(key=lambda x: (x[0], x[1]["t1"]))
    return kept, dups, links


def _pass_row(t: str, p: dict) -> str:
    return (
        f"{t} | {p['t1']} @ {p['t1_close']:.2f} "
        f"| {p['peak_date']} @ {p['peak']:.2f} (+{(p['peak'] / p['t1_close'] - 1) * 100:.0f}%) "
        f"| {p['t2']} @ {p['t2_close']:.2f} ({(p['t2_close'] / p['t1_close'] - 1) * 100:+.1f}%) "
        f"| {p['t1_t2_days']} days "
        f"| {p['sma_at_t2']:.2f} (price {(p['t2_close'] / p['sma_at_t2'] - 1) * 100:+.1f}%) "
        f"| +{p['rally'] * 100:.0f}%"
    )


def _near_row(t: str, m: dict) -> str:
    if m["t2"] is None:
        return (
            f"{t} | {m['t1']} @ {m['t1_close']:.2f} "
            f"| {m['peak_date']} @ {m['peak']:.2f} (+{(m['peak'] / m['t1_close'] - 1) * 100:.0f}%) "
            f"| - | - | - | {m['why']}"
        )
    return (
        f"{t} | {m['t1']} @ {m['t1_close']:.2f} "
        f"| {m['peak_date']} @ {m['peak']:.2f} (+{(m['peak'] / m['t1_close'] - 1) * 100:.0f}%) "
        f"| {m['t2']} @ {m['t2_close']:.2f} ({(m['t2_close'] / m['t1_close'] - 1) * 100:+.1f}%) "
        f"| {m['t1_t2_days']}d | {m['sma_at_t2']:.2f} | {m['why']}"
    )


def _mode(why: str) -> str:
    if "BROKE" in why:
        return "BROKE below T1"
    if "never entered" in why:
        return "never retested (churn)"
    if why.startswith("bounce"):
        return "bounce <10%"
    if why.startswith("rally"):
        return "rally off T2 <10%"
    return "other"


def failure_cost_row(e: dict, pts: list[tuple]) -> dict:
    """F5-exit economics for one BROKE-below-T1 near-miss (pure).

    Scenario: a trader buys at T1 and rides the failed pattern. The F5
    invalidation (close < BREAK_LEVEL * T1) is the exit. This computes:
      - trigger: the first close below BREAK_LEVEL * T1 after the bounce
        peak (the day the exit rule fires) and the loss vs T1 there;
      - break low: the lowest in-zone close (what the near-miss row shows);
      - eventual low: the lowest close within PATTERN_HORIZON_DAYS of T1
        (how much worse it got after the exit).
    """
    t1, c1, pk_d = e["t1"], e["t1_close"], e["peak_date"]
    horizon = t1 + timedelta(days=PATTERN_HORIZON_DAYS)
    trig_d = trig_c = None
    for d, c, *_rest in pts:
        if d <= pk_d:
            continue
        if c < c1 * BREAK_LEVEL:
            trig_d, trig_c = d, c
            break
    lo, lo_d = c1, t1
    for d, c, *_rest in pts:
        if t1 < d <= horizon and c < lo:
            lo, lo_d = c, d
    return {
        "t1": t1, "t1_close": c1,
        "trig_date": trig_d, "trig_close": trig_c,
        "break_low_date": e["t2"], "break_low": e["t2_close"],
        "final_low": lo, "final_low_date": lo_d,
    }


def failure_cost_summary(rows: list[dict]) -> dict | None:
    """Aggregate per-event F5-exit economics into scan-level stats (pure).

    Returns None when there is nothing measurable (no BROKE rows, or none
    with a trigger close — an empty/edge case the render must skip).
    """
    trig = [r for r in rows if r["trig_close"] is not None]
    if not trig:
        return None

    def pct(x: float, base: float) -> float:
        return (x / base - 1) * 100

    trig_loss = [pct(r["trig_close"], r["t1_close"]) for r in trig]
    brk_loss = [pct(r["break_low"], r["t1_close"]) for r in rows]
    extra = [pct(r["final_low"], r["trig_close"]) for r in trig]
    hold = [(r["trig_date"] - r["t1"]).days for r in trig]
    return {
        "n": len(rows),
        "trig_med": statistics.median(trig_loss),
        "trig_mean": statistics.fmean(trig_loss),
        "trig_worst": min(trig_loss),
        "hold_med": statistics.median(hold),
        "hold_min": min(hold),
        "hold_max": max(hold),
        "brk_med": statistics.median(brk_loss),
        "brk_worst": min(brk_loss),
        "extra_med": statistics.median(extra),
        "extra_worst": min(extra),
        "kept_falling": sum(1 for x in extra if x < -1),
        "kept_total": len(extra),
    }


def _failure_cost_section(
    lines: list[str], results: dict[str, dict], nears: list[tuple[str, dict]],
    label: str,
) -> None:
    """Append the failure-cost forensics section for one scan (E3-guarded)."""
    rows: list[tuple[str, dict, dict]] = []
    for t, m in nears:
        # F6-reclassified rows keep their F5 economics: the gate relabels
        # them, it does not erase what riding the break would have cost.
        if not (m.get("f5_later") or "BROKE" in m["why"]):
            continue
        rows.append((t, m, failure_cost_row(m, results[t]["pts"])))
    if not rows:
        return
    summary = failure_cost_summary([r for _t, _m, r in rows])
    if summary is None:
        return
    lines.append(
        f"### Failure-cost forensics \u2014 {label}: riding a BROKE failure "
        f"({summary['n']} events)"
    )
    lines.append("")
    lines.append(
        "Scenario: buy at T1, the pattern fails, the F5 invalidation "
        f"(close < {BREAK_LEVEL:.0%} of T1) is the exit."
    )
    lines.append("")
    lines.append("Metric | Value")
    lines.append("--- | ---")
    lines.append(
        f"Loss at the F5 exit trigger | median {summary['trig_med']:+.1f}%, "
        f"mean {summary['trig_mean']:+.1f}%, worst {summary['trig_worst']:+.1f}%"
    )
    lines.append(
        f"Time T1 \u2192 exit | median {summary['hold_med']:.0f} days "
        f"(range {summary['hold_min']}-{summary['hold_max']})"
    )
    lines.append(
        f"Final break low vs T1 | median {summary['brk_med']:+.1f}%, "
        f"worst {summary['brk_worst']:+.1f}%"
    )
    lines.append(
        f"Extra decline the exit avoided | median {summary['extra_med']:+.1f}% "
        f"more, max {summary['extra_worst']:+.1f}% more"
    )
    lines.append(
        f"Kept falling after the exit | {summary['kept_falling']} of "
        f"{summary['kept_total']}"
    )
    lines.append("")
    # Per stock
    per: dict[str, list[dict]] = {}
    for t, _m, r in rows:
        per.setdefault(t, []).append(r)
    lines.append("Stock | BROKE | exit loss med | exit worst | worst eventual low")
    lines.append("--- | --- | --- | --- | ---")

    def pct(x: float, base: float) -> float:
        return (x / base - 1) * 100

    for t in sorted(per, key=lambda k: (-len(per[k]), k)):
        evs = per[t]
        tl = [pct(r["trig_close"], r["t1_close"]) for r in evs if r["trig_close"]]
        el = [pct(r["final_low"], r["t1_close"]) for r in evs]
        lines.append(
            f"{t} | {len(evs)} | {statistics.median(tl):+.1f}% | "
            f"{min(tl):+.1f}% | {min(el):+.1f}%"
        )
    lines.append("")
    # Worst rides detail
    lines.append("Worst 5 by eventual low:")
    lines.append("")
    lines.append("Stock | T1 | Exit | Break low | Eventual low")
    lines.append("--- | --- | --- | --- | ---")
    for t, _m, r in sorted(rows, key=lambda x: pct(x[2]["final_low"], x[2]["t1_close"]))[:5]:
        if r["trig_close"] is None:
            exit_txt = "no trigger close"
        else:
            exit_txt = (
                f"{r['trig_date']} @ {r['trig_close']:.2f} "
                f"({pct(r['trig_close'], r['t1_close']):+.1f}%)"
            )
        lines.append(
            f"{t} | {r['t1']} @ {r['t1_close']:.2f} | {exit_txt} "
            f"| {r['break_low_date']} @ {r['break_low']:.2f} "
            f"({pct(r['break_low'], r['t1_close']):+.1f}%) "
            f"| {r['final_low_date']} @ {r['final_low']:.2f} "
            f"({pct(r['final_low'], r['t1_close']):+.1f}%)"
        )
    lines.append("")


def _no_retest_summary(
    lines: list[str], title: str, nears: list[tuple[str, dict]]
) -> None:
    """Compact summary for candidates whose retest NEVER formed (N4 noise)."""
    modes = Counter(_mode(m["why"]) for _t, m in nears)
    per_stock = Counter(t for t, _m in nears)
    lines.append(f"### {title} ({len(nears)})")
    lines.append("")
    lines.append("Failure mode | Count")
    lines.append("--- | ---")
    for mode, cnt in modes.most_common():
        lines.append(f"{mode} | {cnt}")
    lines.append("")
    lines.append("Stock | Near-misses")
    lines.append("--- | ---")
    for t, cnt in per_stock.most_common():
        lines.append(f"{t} | {cnt}")
    lines.append("")


def render(results: dict[str, dict]) -> str:
    """Markdown report in the user's confirmed column format.

    Event-level accounting (forensic audit N1/N2/N4): the detection walk is
    untouched and every raw row stays auditable, but the published tables
    count EPISODES \u2014 same-bottom duplicates collapse to one event, episode
    continuations (a T1 that starts at the prior confirmed T2) are listed
    separately instead of double-counting one trend, and candidates whose
    retest never formed move to a compact summary.
    """
    lines: list[str] = []
    lines.append(
        "# Stock double bottoms \u2014 50-month SMA (T1 above price, uptrend pullback)"
    )
    lines.append("")
    lines.append(f"Generated: {date.today().isoformat()} | Universe: {len(STOCKS)} stocks")
    lines.append(f"Rules: {RULES_SUMMARY}")
    lines.append(
        "Month-end closes use the engine-safe build_monthly_series path "
        "(daily-derived month-ends win; per-ticker window validity enforced)."
    )
    lines.append(
        "Event accounting: one signal per bottom \u2014 same-bottom duplicate T1s "
        "collapse, episode continuations (T1 = prior confirmed T2) are listed "
        "separately, no-retest candidates are summarized."
    )
    lines.append("")

    # ================== the scan: T1 above the 50m SMA ======================
    raw_n = sum(len(r["passes"]) for r in results.values())
    passes, dups, links = _collapse_per_ticker(results, "passes")
    lines.append(
        f"## \u2705 Double bottoms confirmed \u2014 T1 above the 50m SMA "
        f"({len(passes)} episode signals)"
    )
    lines.append("")
    lines.append(
        f"_Raw walk: {raw_n} candidate rows \u2192 {dups} same-bottom duplicate(s) "
        f"removed \u2192 {len(links)} continuation(s) suppressed \u2192 "
        f"{len(passes)} signals._"
    )
    lines.append("")
    lines.append("Stock | T1 | Peak | T2 | T1\u2192T2 | 50m SMA at T2 | Rally off T2")
    lines.append("--- | --- | --- | --- | --- | --- | ---")
    for t, p in passes:
        lines.append(_pass_row(t, p))
    lines.append("")

    if links:
        lines.append(f"### Continuations \u2014 episode chains suppressed ({len(links)})")
        lines.append("")
        lines.append(
            "The prior confirmed T2 became this pattern's T1: one ongoing episode, "
            "not a fresh double bottom. Kept here for the audit trail."
        )
        lines.append("")
        lines.append("Stock | Prior confirmed T2 | This T1 | T2 | Rally off T2")
        lines.append("--- | --- | --- | --- | ---")
        for t, p in links:
            lines.append(
                f"{t} | {p['cascade_of_t2']} | {p['t1']} @ {p['t1_close']:.2f} "
                f"| {p['t2']} @ {p['t2_close']:.2f} | +{p['rally'] * 100:.0f}%"
            )
        lines.append("")

    nears, _ndups_n, _ = _collapse_per_ticker(results, "nears", cascades=False)
    # "retest came" = the walk actually entered the zone (BROKE / rally-fail).
    # "never entered" rows carry a closest-approach date but never retested.
    formed = [
        (t, m)
        for t, m in nears
        if m["t2"] is not None and "never entered" not in m["why"]
    ]
    noretest = [
        (t, m)
        for t, m in nears
        if m["t2"] is None or "never entered" in m["why"]
    ]
    if formed:  # E3: never render empty section shells
        lines.append(f"## \u274c Near-misses \u2014 retest came but broke a rule ({len(formed)})")
        lines.append("")
        lines.append("Stock | T1 | Peak | T2 | T1\u2192T2 | 50m SMA at T2 | Failed at")
        lines.append("--- | --- | --- | --- | --- | --- | ---")
        for t, m in formed:
            lines.append(_near_row(t, m))
        lines.append("")
    f6 = [(t, m) for t, m in nears if m.get("f6")]
    if f6:  # E3: never render empty section shells
        f5_all = sum(1 for _t, m in nears if m.get("f5_later") or "BROKE" in m["why"])
        f5_fired = sum(1 for _t, m in f6 if m["f5_later"])
        # True pass cost: under the original pipeline (no F6) a rejected
        # candidate only becomes a PASS if F5 never fires AND the rally
        # reaches +10% off T2. A rally after an F5 break is not a pass \u2014
        # the F5 exit ends the trade long before it.
        would_confirm = sum(
            1 for _t, m in f6
            if m["would_rally"] >= MIN_RALLY and not m["f5_later"]
        )
        tradable_fail = len(formed) - len(f6)
        rate_with = len(passes) / (len(passes) + tradable_fail)
        rate_without = (len(passes) + would_confirm) / (len(passes) + len(formed))
        lines.append(f"### F6 T2-quality gate \u2014 rejected at T2 ({len(f6)})")
        lines.append("")
        lines.append(
            f"Rule F6: the retest low must hold \u2265 {T2_QUALITY_FLOOR:.0%} of T1 "
            "\u2014 a T2 more than 5% below T1 is a failed base, not a double "
            "bottom. Rejected rows stay listed above with their F6 label; "
            "their F5-exit economics are still counted in the forensics."
        )
        lines.append("")
        lines.append("Metric | With F6 (published) | Without F6 (raw walk)")
        lines.append("--- | --- | ---")
        lines.append(
            f"Confirmed signals | {len(passes)} | {len(passes) + would_confirm}"
        )
        lines.append(f"BROKE failures | {f5_all - f5_fired} | {f5_all}")
        lines.append(
            f"Confirmation rate (T2 formed) | {rate_with:.1%} | {rate_without:.1%}"
        )
        lines.append("")
        lines.append(
            f"Of the {len(f6)} rejected: {would_confirm} would have confirmed "
            f"(\u2265{MIN_RALLY:.0%} off T2) \u2014 the gate's pass cost \u2014 and "
            f"{f5_fired} later broke below T1 (F5), the failures the gate "
            "removes before any entry signal."
        )
        lines.append("")
        lines.append("Stock | F6 rejects")
        lines.append("--- | ---")
        per6 = Counter(t for t, _m in f6)
        for t, cnt in per6.most_common():
            lines.append(f"{t} | {cnt}")
        lines.append("")
    if noretest:
        _no_retest_summary(
            lines,
            "No-retest candidates \u2014 summary (the rally ran away or the bounce "
            "never reached +10%; nothing to retest)",
            noretest,
        )
    _failure_cost_section(lines, results, nears, "above-SMA")

    lines.append("## \U0001F440 Live watch \u2014 price vs the 50-month SMA now")
    lines.append("")
    lines.append("Stock | Close | 50m SMA | Depth | Note")
    lines.append("--- | --- | --- | --- | ---")
    below = 0
    for t in STOCKS:
        r = results[t]
        pts = r["pts"]
        if not pts:
            lines.append(
                f"{t} | - | - | - | 50m SMA not definable yet "
                f"({r['kind']} feed, window incomplete)"
            )
            continue
        d, c, is_below, sma, ok = pts[-1]
        depth = (c / sma - 1) * 100
        note = "feed window not fully valid yet" if not ok else ""
        if is_below:
            below += 1
            last_t1 = max((m["t1"] for m in r["nears"]), default=None)
            if last_t1:
                note = (note + "; " if note else "") + f"last T1 candidate {last_t1}"
            lines.append(f"{t} | {c:.2f} ({d}) | {sma:.2f} | {depth:+.1f}% | {note or '-'}")
        else:
            lines.append(f"{t} | {c:.2f} ({d}) | {sma:.2f} | {depth:+.1f}% | above SMA")
    lines.append("")
    lines.append(f"{below} of {len(STOCKS)} stocks currently below their 50-month SMA.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    results = fetch_all()
    report = render(results)
    if os.environ.get("DRY_RUN"):
        print(report)
        return 0
    out_path = REPO_ROOT / "double_bottom_report.md"
    out_path.write_text(report)
    n_passes = sum(
        len(collapse_events(r["passes"])[0]) for r in results.values()
    )
    print(
        f"double_bottom_report: wrote {out_path} "
        f"({n_passes} above-SMA episode signals, "
        f"across {len(results)} stocks; event-level accounting)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
