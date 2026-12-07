"""200x2w SMA state report — a slow secular line for the stock universe.

Definition (fixed, mechanical):
  * Bars: 10-trading-day buckets built from the validated Yahoo daily series
    (one bar = exactly 2 weeks; the bar's close is the last close in the bucket).
  * Line: SMA-200 of those bars = 2,000 trading days ~ 7.9 years.
  * Episode: a bucket close falls below the line after being at/above it the
    prior bucket. De-noise (mirrors the weekly 200w ledger rules):
    depth <= -1% OR below for 2+ bucket closes, AND calendar span >= 60 days.
    Ongoing episodes (never recovered) are always listed.
  * Insufficient history: fewer than 200 completed buckets -> line is
    "not yet defined" for that ticker (same convention as the 50m ledger's
    "< 51 monthly bars" rule).

This is a STATE report (above/below the secular line), not a signal engine.
It changes nothing in the double-bottom engine, the pass rule, or any
published ledger. Output: sma200x2w_report.md (repo root, generated fresh by
the Friday monitor workflow, attached to the ledger email and posted to the
tracking issue — same channel as double_bottom_report.md).

Fail-closed: degraded tickers are listed with their error and never guessed;
an all-degraded run exits non-zero.

Usage:
  python scripts/sma200x2w_report.py                 # write the report
  DRY_RUN=1 python scripts/sma200x2w_report.py       # print summary only
"""

from __future__ import annotations

import calendar
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from statistics import mean

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from sma_common import http_get_json, STOCKS, STOCK_NAMES  # noqa: E402

N_BUCKETS = 200
BUCKET_DAYS = 10
ANCHOR_FILE = "sma20m_stocks_episode_ledger.md"
OUT_PATH = REPO_ROOT / "sma200x2w_report.md"
WINDOW_START = date(2018, 1, 1)


def parse_joint_anchor(repo_root: Path = REPO_ROOT) -> date | None:
    """Recover the joint ETF 50m recovery anchor from the committed ledger.

    The anchor line is written by backtest_20sma.py, e.g.
    '- joint anchor = Fri 2025-08-29 (latest recovery across all 10 ETFs ...)'.
    Returns None (never raises) when the line is absent or malformed — the
    report then simply omits the anchor column.
    """
    path = repo_root / ANCHOR_FILE
    if not path.exists():
        return None
    m = re.search(r"joint anchor = \w+ (\d{4}-\d{2}-\d{2})", path.read_text())
    if not m:
        return None
    y, mo, d = map(int, m.group(1).split("-"))
    return date(y, mo, d)


def fetch_daily(ticker: str) -> list[tuple[date, float]]:
    """Daily closes from 2009-12-01 (enough buckets for a 2018 window)."""
    p1 = calendar.timegm(date(2009, 12, 1).timetuple())
    p2 = calendar.timegm(datetime.now(timezone.utc).date().timetuple())
    payload = http_get_json(
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?interval=1d&period1={p1}&period2={p2}",
        timeout=30,
    )
    r = payload["chart"]["result"][0]
    out: list[tuple[date, float]] = []
    for stamp, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
        if c is None:
            continue
        out.append((datetime.fromtimestamp(stamp, tz=timezone.utc).date(), float(c)))
    out.sort()
    if not out:
        raise ValueError("empty daily series")
    return out


def to_buckets(daily: list[tuple[date, float]], k: int = BUCKET_DAYS) -> list[tuple[date, float]]:
    """Group daily closes into k-trading-day buckets; bar = last close in bucket."""
    return [(daily[i + k - 1][0], daily[i + k - 1][1])
            for i in range(0, len(daily) - k + 1, k)]


def episode_list(bars: list[tuple[date, float]], n: int = N_BUCKETS) -> list[dict]:
    """Crossing episodes of the n-bucket SMA, de-noised.

    Kept episode: deepest depth <= -1% OR below for 2+ bucket closes,
    AND calendar span >= 60 days. Ongoing episodes are always kept.
    """
    closes = [c for _, c in bars]
    dates = [d for d, _ in bars]
    eps: list[dict] = []
    state: dict | None = None
    for i in range(n, len(bars)):
        sma = mean(closes[i - n:i])
        below = closes[i] < sma
        depth = closes[i] / sma - 1
        if state is None:
            if below:
                state = {"below": dates[i], "deepest": depth,
                         "deepest_date": dates[i], "n_below": 1}
        elif below:
            state["n_below"] += 1
            if depth < state["deepest"]:
                state["deepest"], state["deepest_date"] = depth, dates[i]
        else:
            st, state = state, None
            st["recovered"] = dates[i]
            if (st["deepest"] <= -0.01 or st["n_below"] >= 2) and \
                    (st["recovered"] - st["below"]).days >= 60:
                eps.append(st)
    if state is not None:
        eps.append(state)  # ongoing — listed even when shallow
    return eps


def evaluate(daily: list[tuple[date, float]],
             anchor: date | None,
             window_start: date = WINDOW_START,
             n: int = N_BUCKETS) -> dict:
    """Per-ticker state dict (pure — unit-tested without network)."""
    bars = to_buckets(daily)
    if len(bars) < n:
        return {"state": "not yet defined",
                "buckets": len(bars), "episodes": [], "error": None}
    sma_now = mean([c for _, c in bars[-n:]])
    last_date, last_close = bars[-1]
    eps = [e for e in episode_list(bars, n)
           if (e.get("recovered") or date.max) >= window_start
           or e["below"] >= window_start]
    ongoing = [e for e in eps if "recovered" not in e]
    if ongoing:
        st = "below"
    elif last_close < sma_now:
        st = "below"  # inside a sub-threshold dip: below, but not yet a verified episode
    else:
        st = "above"
    return {"state": st, "buckets": len(bars), "episodes": eps,
            "error": None, "last_date": last_date, "last_close": last_close,
            "sma_now": sma_now}


def render(results: dict, anchor: date | None, as_of: str) -> str:
    lines = [
        "# 200x2w SMA state report — secular line (200 x 10-trading-day buckets ~ 7.9 years)",
        "",
        f"Generated {as_of}. Bars: 10-trading-day buckets from the validated Yahoo daily series; "
        f"line: SMA-{N_BUCKETS} of those bars. Episode de-noise: depth <= -1% OR below 2+ bucket closes, "
        f"AND span >= 60 days (mirrors the 200w weekly ledger). Ongoing episodes always listed. "
        f"State report only — no signal engine, no engine change.",
        "",
    ]
    if anchor:
        lines += [f"Joint ETF 50m recovery anchor (from {ANCHOR_FILE}): **{anchor}** — "
                  f"episode recoveries on/after this date are flagged.", ""]
    lines += [
        "Ticker | 2w buckets | State | Episodes 2018-01-01 to date",
        "--- | --- | --- | ---",
    ]
    for t in STOCKS:
        r = results[t]
        name = STOCK_NAMES.get(t, "")
        if r["error"]:
            lines.append(f"{t} ({name}) | n/a | DEGRADED | {r['error']}")
            continue
        if r["state"] == "not yet defined":
            lines.append(f"{t} ({name}) | {r['buckets']} (< {N_BUCKETS}) | line not yet defined | "
                         "insufficient history for the 200-bucket SMA")
            continue
        eps_txt = []
        for e in r["episodes"]:
            rec = e.get("recovered")
            depth = f"{e['deepest']:+.1%} on {e['deepest_date']}"
            if rec is None:
                eps_txt.append(f"below {e['below']} -> ONGOING (deepest {depth})")
            else:
                star = " **[after anchor]**" if anchor and rec >= anchor else ""
                eps_txt.append(f"below {e['below']} -> {rec} (deepest {depth}){star}")
        body = "; ".join(eps_txt) if eps_txt else "no crossing of the line since 2018-01-01"
        state_txt = ("BELOW line (ongoing episode)" if r["state"] == "below"
                     else "above line")
        lines.append(f"{t} ({name}) | {r['buckets']} | {state_txt} | {body}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    dry = bool(os.environ.get("DRY_RUN"))
    anchor = parse_joint_anchor()
    results: dict[str, dict] = {}
    for t in STOCKS:
        try:
            results[t] = evaluate(fetch_daily(t), anchor)
        except Exception as exc:  # fail-closed: list, never guess
            results[t] = {"state": "degraded", "buckets": 0,
                          "episodes": [], "error": f"{type(exc).__name__}: {exc}"}
    as_of = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    report = render(results, anchor, as_of)
    degraded = [t for t in STOCKS if results[t]["error"]]
    if dry:
        print(report)
    else:
        OUT_PATH.write_text(report)
        print(f"sma200x2w_report: wrote {OUT_PATH} "
              f"({len(STOCKS) - len(degraded)}/{len(STOCKS)} tickers valid, "
              f"{len(degraded)} degraded, anchor={anchor})")
    if len(degraded) == len(STOCKS):
        print("sma200x2w_report: ALL tickers degraded — fail-closed exit", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
