"""Standing double-bottom report — 50-month SMA, both orientations.

Primary rule (confirmed by the user, detector hardened across v1-v5):
  T1  a >= 15% drawdown trough (close <= 85% of the prior 60-trading-day high,
      local minimum within +/-10 days) printing while price is BELOW the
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

The INVERTED scan (price ABOVE the 50-month SMA at T1 — uptrend pullback
double bottoms) reuses the identical walk with the single T1-side flip
(`above=True`); its confirmed table and a near-miss summary are appended
to the same report file.

Universe is sma_common.STOCKS, so the report auto-expands with the universe.
Output: double_bottom_report.md at the repo root (attached to the Friday
ledger email by scripts/email_report.py). DRY_RUN=1 prints to stdout.

Usage:
  python scripts/double_bottom_report.py                 # write the report
  DRY_RUN=1 python scripts/double_bottom_report.py       # preview only
"""

from __future__ import annotations

import os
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
MIN_BOUNCE = 0.10           # rally off T1 before the retest counts
MIN_RALLY = 0.10            # confirmation rally off T2
RALLY_WINDOW = 120          # trading days allowed for the T2 rally
SEPARATION_DAYS = 15        # trading days T1 -> zone entry (F4 churn filter)
PATTERN_HORIZON_DAYS = 600  # calendar days from T1 within which it must resolve
DEDUP_DAYS = 10             # candidate T1s within 10 days are the same trough

RULES_SUMMARY = (
    f"T1 = >={DRAWDOWN_MAX:.0%} drawdown trough below the {SMA_WINDOW}-month SMA; "
    f"bounce >={MIN_BOUNCE:.0%}; retest <={RETEST_ZONE:.0%} of T1 at least "
    f"{SEPARATION_DAYS} trading days later; lower low <{BREAK_LEVEL:.0%} of T1 "
    f"invalidates; confirmation >={MIN_RALLY:.0%} off T2 within {RALLY_WINDOW} "
    "trading days."
)

ABOVE_RULES_SUMMARY = (
    f"Identical walk with the T1 side flipped: T1 = >={DRAWDOWN_MAX:.0%} drawdown "
    f"trough while price is ABOVE the {SMA_WINDOW}-month SMA (uptrend pullback); "
    "every other rule unchanged."
)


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
    above: bool = False,
) -> dict:
    """Run the full detector on one ticker's data. Pure — no network.

    above=False (default): T1 must print BELOW the 50-month SMA (the
    confirmed distress rule).  above=True: T1 must print ABOVE it (the
    inverted uptrend-pullback scan).  Every later rule is identical.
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
        d1, c1, b1, _s1, ok = pts[k]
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
        if above:
            if c1 <= _s1:  # inverted: T1 strictly above the 50m SMA
                continue
        elif not b1:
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
                        ),
                    }
                )
            continue

        lm, c2 = retest
        d2 = pts[lm][0]
        rel = c2 / c1 - 1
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
        res = detect(daily, monthly)
        res["above"] = detect(daily, monthly, above=True)
        out[ticker] = res
    return out


def render(results: dict[str, dict]) -> str:
    """Markdown report in the user's confirmed column format."""
    lines: list[str] = []
    lines.append("# Stock double bottoms — 50-month SMA above price")
    lines.append("")
    lines.append(f"Generated: {date.today().isoformat()} | Universe: {len(STOCKS)} stocks")
    lines.append(f"Rules: {RULES_SUMMARY}")
    lines.append(
        "Month-end closes use the engine-safe build_monthly_series path "
        "(daily-derived month-ends win; per-ticker window validity enforced)."
    )
    lines.append("")

    passes = [
        (t, p) for t, r in sorted(results.items()) for p in r["passes"]
    ]
    lines.append(f"## ✅ Double bottoms confirmed ({len(passes)})")
    lines.append("")
    lines.append("Stock | T1 | Peak | T2 | T1→T2 | 50m SMA at T2 | Rally off T2")
    lines.append("--- | --- | --- | --- | --- | --- | ---")
    for t, p in sorted(passes, key=lambda x: (x[0], x[1]["t1"])):
        lines.append(
            f"{t} | {p['t1']} @ {p['t1_close']:.2f} "
            f"| {p['peak_date']} @ {p['peak']:.2f} (+{(p['peak'] / p['t1_close'] - 1) * 100:.0f}%) "
            f"| {p['t2']} @ {p['t2_close']:.2f} ({(p['t2_close'] / p['t1_close'] - 1) * 100:+.1f}%) "
            f"| {p['t1_t2_days']} days "
            f"| {p['sma_at_t2']:.2f} (price {(p['t2_close'] / p['sma_at_t2'] - 1) * 100:+.1f}%) "
            f"| +{p['rally'] * 100:.0f}%"
        )
    lines.append("")

    nears = [(t, m) for t, r in sorted(results.items()) for m in r["nears"]]
    lines.append(f"## ❌ Near-misses — retest came but broke a rule ({len(nears)})")
    lines.append("")
    lines.append("Stock | T1 | Peak | T2 | T1→T2 | 50m SMA at T2 | Failed at")
    lines.append("--- | --- | --- | --- | --- | --- | ---")
    for t, m in sorted(nears, key=lambda x: (x[0], x[1]["t1"])):
        if m["t2"] is None:
            lines.append(
                f"{t} | {m['t1']} @ {m['t1_close']:.2f} "
                f"| {m['peak_date']} @ {m['peak']:.2f} (+{(m['peak'] / m['t1_close'] - 1) * 100:.0f}%) "
                f"| - | - | - | {m['why']}"
            )
        else:
            lines.append(
                f"{t} | {m['t1']} @ {m['t1_close']:.2f} "
                f"| {m['peak_date']} @ {m['peak']:.2f} (+{(m['peak'] / m['t1_close'] - 1) * 100:.0f}%) "
                f"| {m['t2']} @ {m['t2_close']:.2f} ({(m['t2_close'] / m['t1_close'] - 1) * 100:+.1f}%) "
                f"| {m['t1_t2_days']}d | {m['sma_at_t2']:.2f} | {m['why']}"
            )
    lines.append("")

    # --- inverted scan: T1 printed ABOVE the 50-month SMA (uptrend pullback) ---
    apasses = [
        (t, p) for t, r in sorted(results.items()) for p in r["above"]["passes"]
    ]
    lines.append(
        f"## \u2705 Double bottoms confirmed \u2014 price ABOVE the 50m SMA at T1 "
        f"({len(apasses)})"
    )
    lines.append("")
    lines.append(f"Rules: {ABOVE_RULES_SUMMARY}")
    lines.append("")
    lines.append("Stock | T1 | Peak | T2 | T1\u2192T2 | 50m SMA at T2 | Rally off T2")
    lines.append("--- | --- | --- | --- | --- | --- | ---")
    for t, p in sorted(apasses, key=lambda x: (x[0], x[1]["t1"])):
        lines.append(
            f"{t} | {p['t1']} @ {p['t1_close']:.2f} "
            f"| {p['peak_date']} @ {p['peak']:.2f} (+{(p['peak'] / p['t1_close'] - 1) * 100:.0f}%) "
            f"| {p['t2']} @ {p['t2_close']:.2f} ({(p['t2_close'] / p['t1_close'] - 1) * 100:+.1f}%) "
            f"| {p['t1_t2_days']} days "
            f"| {p['sma_at_t2']:.2f} (price {(p['t2_close'] / p['sma_at_t2'] - 1) * 100:+.1f}%) "
            f"| +{p['rally'] * 100:.0f}%"
        )
    lines.append("")

    anears = [(t, m) for t, r in sorted(results.items()) for m in r["above"]["nears"]]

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

    modes = Counter(_mode(m["why"]) for _t, m in anears)
    per_stock = Counter(t for t, _m in anears)
    lines.append(
        f"### Above-SMA near-misses \u2014 summary ({len(anears)} candidates, "
        "full walk identical to the below-SMA rules)"
    )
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

    lines.append("## 👀 Live watch — price vs the 50-month SMA now")
    lines.append("")
    lines.append("Stock | Close | 50m SMA | Depth | Note")
    lines.append("--- | --- | --- | --- | ---")
    below = 0
    for t in STOCKS:
        r = results[t]
        pts = r["pts"]
        if not pts:
            lines.append(f"{t} | - | - | - | 50m SMA not definable yet ({r['kind']} feed, window incomplete)")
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
    n_passes = sum(len(r["passes"]) for r in results.values())
    n_above = sum(len(r["above"]["passes"]) for r in results.values())
    print(
        f"double_bottom_report: wrote {out_path} "
        f"({n_passes} confirmed below-SMA double bottoms, "
        f"{n_above} above-SMA, across {len(results)} stocks)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
