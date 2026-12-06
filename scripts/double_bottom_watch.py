"""Live double-bottom watch — W4/W5 early-risk alerts (loss-prevention slice).

Background: the Friday double-bottom report (double_bottom_report.py) is a
BACKTEST artifact — it classifies patterns after the fact. This watch is the
LIVE complement: it fires the only two ladder stages that map to a money
decision, on the evening the decision bar closes:

  W4  F6 FLOOR VIOLATION — during an active retest attempt a close sinks
      below T2_QUALITY_FLOOR (95%) of T1. The engine will publish this as an
      F6 reject; the base has failed -> STAND DOWN (never enter).
  W5  BREAK — a close sinks below BREAK_LEVEL (97%) of T1 while the attempt
      low still held the 95% floor. The engine will publish this as BROKE ->
      EXIT (pattern invalidated).

W4 takes precedence when one bar violates both (close < 95% implies
close < 97%), mirroring the engine's classification order (F6 before BROKE).

The walk reuses the confirmed engine constants and month_points() feed
safety verbatim — nothing new to trust:
  T1 scan   identical to double_bottom_report.detect (drawdown vs the prior
            60-day high, 10-day local minimum, strictly above the 50m SMA,
            10-day candidate dedup).
  Attempt   the first close back into the 3% zone at least SEPARATION_DAYS
            after T1, with bounce >= MIN_BOUNCE (a weaker bounce is a dead
            candidate — the report already labels it 'bounce < 10%'; no
            risk alert, no noise).
  Walk      the close-only low ratchets down; a close back above 1.03 * T1
            resolves the attempt (watch over — confirmation territory
            belongs to the Friday report, not to risk alerts);
            PATTERN_HORIZON_DAYS caps the candidate.

Stateless freshness (the same rule the SMA monitor uses for recovery
alerts): an alert fires ONLY when the violating close is the LATEST
completed bar. On the first run after deployment every historical
violation is therefore grandfathered silently — only NEW transitions
alert. Exactly-once delivery is deduped by WATCH-KEY lines logged on the
dedicated watch issue ("Double-bottom watch — W4/W5 alerts"); each event
also opens a title-deduped ALERT: issue so it cannot be missed.

Fail-closed: a ticker whose 50-month window is not valid is skipped and
listed as DEGRADED (never guessed at); fetch errors abort the run; if
EVERY ticker is degraded the run exits non-zero so the workflow's
Alert-on-failure step opens an issue. No alert is ever derived from
questionable data.

Usage:
  python scripts/double_bottom_watch.py              # evaluate + deliver
  DRY_RUN=1 python scripts/double_bottom_watch.py    # print, post nothing
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from double_bottom_report import (  # noqa: E402
    BREAK_LEVEL,
    DEDUP_DAYS,
    DRAWDOWN_MAX,
    LOCAL_MIN_RADIUS,
    LOOKBACK_HIGH_DAYS,
    MIN_BOUNCE,
    PATTERN_HORIZON_DAYS,
    RETEST_ZONE,
    SEPARATION_DAYS,
    START,
    T2_QUALITY_FLOOR,
    month_points,
)
from sma_common import STOCKS, fetch_yahoo_closes  # noqa: E402

WATCH_ISSUE_TITLE = "Double-bottom watch — W4/W5 alerts"
WATCH_KEY_PREFIX = "WATCH-KEY: "
ALERT_SUBJECT = "double-bottom W4/W5"

ACTIONS = {
    "W4": "STAND DOWN — failed base (T2 lost the 95% quality floor)",
    "W5": "EXIT — pattern invalidated (lower low below T1)",
}


# ---------------------------------------------------------------------------
# Candidate scan — MUST mirror double_bottom_report.detect verbatim
# (same T1 filters, same order). A reconciliation selftest in
# selftest_gates.py cross-checks both on shared synthetic fixtures.
# ---------------------------------------------------------------------------
def t1_candidates(pts: list[tuple]) -> list[tuple[int, date, float]]:
    """Deduped T1 candidates: (index, date, close). Mirrors detect()."""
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
            c
            for _d, c, _b, _s, _o in pts[
                max(0, k - LOCAL_MIN_RADIUS) : min(n, k + LOCAL_MIN_RADIUS + 1)
            ]
        )
        if c1 > lo:
            continue
        if c1 <= _s1:  # T1 strictly above the 50m SMA (uptrend pullback)
            continue
        cands.append((k, d1, c1))
    seen: list[date] = []
    out: list[tuple[int, date, float]] = []
    for k, d1, c1 in cands:
        if any(abs((d1 - sd).days) <= DEDUP_DAYS for sd in seen):
            continue
        seen.append(d1)
        out.append((k, d1, c1))
    return out


# ---------------------------------------------------------------------------
# Attempt walk — the live mirror of the engine's zone/break/F6 logic
# ---------------------------------------------------------------------------
def attempt_stage_events(
    pts: list[tuple], k: int, d1: date, c1: float, ticker: str
) -> list[dict]:
    """W4/W5 events whose violating close is the LATEST completed bar.

    Pure — no network, no clock. Freshness is stateless: a violation that
    happened on an older bar was already known at the previous run (or predates
    deployment) and is never re-alerted; the WATCH-KEY log dedupes re-runs
    while the same bar is the latest.
    """
    if not pts:
        return []
    last_date = pts[-1][0]
    n = len(pts)
    horizon = d1 + timedelta(days=PATTERN_HORIZON_DAYS)
    peak, jp = c1, k
    m = k + 1
    while m < n and pts[m][0] <= horizon:
        dm, cm, _bm, _sm, _ok = pts[m]
        if cm > peak:
            peak, jp = cm, m
        if cm <= c1 * RETEST_ZONE and (m - k) >= SEPARATION_DAYS:  # F4 churn
            bounce = peak / c1 - 1
            if bounce < MIN_BOUNCE:
                return []  # dead candidate — the report labels it, we stay quiet
            low = cm
            j = m
            while j < n and pts[j][0] <= horizon:
                dj, cj, _bj, _sj, _oj = pts[j]
                if cj > c1 * RETEST_ZONE:
                    return []  # attempt resolved above the zone — watch over
                if cj < low:
                    low = cj
                if cj < c1 * T2_QUALITY_FLOOR:  # W4 (implies < 97% too)
                    stage = "W4"
                elif cj < c1 * BREAK_LEVEL:  # W5 — broke while the floor held
                    stage = "W5"
                else:
                    j += 1
                    continue
                if dj != last_date:
                    return []  # not fresh — grandfathered by stateless rule
                return [
                    {
                        "stage": stage,
                        "ticker": ticker,
                        "t1": d1,
                        "t1_close": c1,
                        "peak_date": pts[jp][0],
                        "peak": peak,
                        "trigger_date": dj,
                        "trigger_close": cj,
                        "vs_t1": cj / c1 - 1,
                        "sma_at_t1": pts[k][3],
                        "attempt_low": low,
                        "t1_trigger_days": (dj - d1).days,
                        "action": ACTIONS[stage],
                        "key": f"{stage}|{ticker}|{d1.isoformat()}|{dj.isoformat()}",
                    }
                ]
            return []
        m += 1
    return []


def scan(pts_by_ticker: dict[str, list[tuple]]) -> list[dict]:
    """Run the watch over every valid ticker; events sorted W4 first."""
    events: list[dict] = []
    for ticker, pts in pts_by_ticker.items():
        for k, d1, c1 in t1_candidates(pts):
            events.extend(attempt_stage_events(pts, k, d1, c1, ticker))
    events.sort(key=lambda e: (e["stage"], e["ticker"], e["t1"]))
    return events


# ---------------------------------------------------------------------------
# Rendering — the detail head (12 dimensions) per event
# ---------------------------------------------------------------------------
def event_section(e: dict) -> list[str]:
    stage = e["stage"]
    head = (
        "## \U0001F534 W4 — F6 floor violation"
        if stage == "W4"
        else "## \U0001F534 W5 — break below T1"
    )
    lines = [
        f"{head}: **{e['ticker']}**",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| Ticker | {e['ticker']} |",
        f"| T1 (trough date) | {e['t1'].isoformat()} |",
        f"| T1 close | {e['t1_close']:.2f} |",
        f"| Peak (bounce) | {e['peak']:.2f} on {e['peak_date'].isoformat()} |",
        f"| Trigger date | {e['trigger_date'].isoformat()} |",
        f"| Trigger close | {e['trigger_close']:.2f} |",
        f"| Trigger vs T1 | {e['vs_t1']:+.1%} |",
        f"| 50m SMA at T1 | {e['sma_at_t1']:.2f} |",
        f"| T1 → trigger days | {e['t1_trigger_days']} |",
        f"| Attempt low | {e['attempt_low']:.2f} |",
        f"| Action | **{e['action']}** |",
        f"| One-shot key | `{WATCH_KEY_PREFIX}{e['key']}` |",
        "",
    ]
    return lines


def alert_body(events: list[dict], degraded: list[str]) -> str:
    lines = [
        f"Double-bottom watch — {len(events)} new event(s), "
        f"{len(degraded)} degraded ticker(s). "
        "W4 = F6 floor violation (stand down); W5 = break below T1 (exit). "
        "Each event fired on the latest completed bar; keys below dedupe "
        "re-runs (exactly-once delivery).",
        "",
    ]
    for e in events:
        lines.extend(event_section(e))
    if degraded:
        lines.append("### Degraded tickers (skipped, fail-closed)")
        lines.append("")
        lines.append(", ".join(degraded))
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Delivery — gh CLI, dedicated watch issue, WATCH-KEY dedupe log
# ---------------------------------------------------------------------------
def _gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["gh", *args], capture_output=True, text=True, check=check
    )


def find_watch_issue(repo: str) -> str | None:
    r = _gh(
        "issue", "list", "--repo", repo, "--state", "open",
        "--search", f"in:title {WATCH_ISSUE_TITLE}",
        "--json", "number,title",
    )
    try:
        issues = json.loads(r.stdout or "[]")
    except json.JSONDecodeError:
        issues = []
    for i in issues:
        if i.get("title") == WATCH_ISSUE_TITLE:
            return str(i["number"])
    return None


def ensure_watch_issue(repo: str) -> str:
    num = find_watch_issue(repo)
    if num:
        return num
    r = _gh(
        "issue", "create", "--repo", repo, "--title", WATCH_ISSUE_TITLE,
        "--body", "Live double-bottom W4/W5 alert log (one-shot WATCH-KEYs).",
    )
    return r.stdout.strip().rsplit("/", 1)[-1]


def alerted_keys(repo: str, number: str) -> set[str]:
    keys: set[str] = set()
    page = 1
    while True:
        r = _gh(
            "api",
            f"repos/{repo}/issues/{number}/comments?per_page=100&page={page}",
        )
        try:
            comments = json.loads(r.stdout or "[]")
        except json.JSONDecodeError:
            comments = []
        for c in comments:
            for line in c.get("body", "").splitlines():
                if line.startswith(WATCH_KEY_PREFIX):
                    keys.add(line[len(WATCH_KEY_PREFIX) :].strip())
        if len(comments) < 100:
            return keys
        page += 1


def _post_comment(repo: str, number: str, body: str) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(body)
        path = f.name
    try:
        _gh("issue", "comment", number, "--repo", repo, "--body-file", path)
    finally:
        os.unlink(path)


def _open_alert_issue(repo: str, title: str, body: str) -> None:
    r = _gh(
        "issue", "list", "--repo", repo, "--state", "open",
        "--search", f"in:title {title}", "--json", "number,title",
    )
    try:
        existing = {i.get("title") for i in json.loads(r.stdout or "[]")}
    except json.JSONDecodeError:
        existing = set()
    if title in existing:
        return
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(body)
        path = f.name
    try:
        _gh("issue", "create", "--repo", repo, "--title", title, "--body-file", path)
    finally:
        os.unlink(path)


def deliver(events: list[dict], degraded: list[str], repo: str) -> None:
    number = ensure_watch_issue(repo)
    seen = alerted_keys(repo, number)
    pending = [e for e in events if e["key"] not in seen]
    if not pending:
        print("double-bottom watch: no new events (already alerted)")
        return
    body = alert_body(pending, degraded)
    _post_comment(repo, number, body)
    print(f"posted {len(pending)} event(s) to watch issue #{number}")
    title = (
        "ALERT: " + ALERT_SUBJECT + ": "
        + ", ".join(f"{e['ticker']} [{e['stage']}]" for e in pending)
    )
    _open_alert_issue(repo, title, body)
    print(f"alert issue: {title}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def collect() -> tuple[dict[str, list[tuple]], list[str]]:
    """Fetch live data per ticker. Returns (valid_pts, degraded_tickers)."""
    valid: dict[str, list[tuple]] = {}
    degraded: list[str] = []
    for ticker in STOCKS:
        monthly = fetch_yahoo_closes(ticker, "1mo", "max")
        daily = fetch_yahoo_closes(ticker, "1d", "10y")  # F3: Yahoo caps at 10y
        pts, _kind, _autopsy = month_points(daily, monthly)
        if bool(pts) and any(p[4] for p in pts):
            valid[ticker] = pts
        else:
            degraded.append(ticker)
    return valid, degraded


def main() -> int:
    dry_run = os.environ.get("DRY_RUN") == "1"
    repo = os.environ.get("GITHUB_REPOSITORY", "yerinabena/Stock-Options")
    valid, degraded = collect()
    events = scan(valid)

    last_bar = max(
        (pts[-1][0] for pts in valid.values()), default=None
    )
    print(
        f"double-bottom watch: {len(valid)} tickers evaluated, "
        f"{len(degraded)} degraded, last completed bar {last_bar}"
    )
    if degraded:
        print("DEGRADED (skipped, fail-closed): " + ", ".join(degraded))
    if not valid:
        print("FAIL-CLOSED: every ticker degraded — aborting, no alerts derived.")
        return 1
    for e in events:
        print(
            f"  {e['stage']} {e['ticker']}: T1 {e['t1']} close {e['t1_close']:.2f}"
            f" -> trigger {e['trigger_date']} close {e['trigger_close']:.2f}"
            f" ({e['vs_t1']:+.1%} vs T1) — {e['action']}"
        )
    if not events:
        print("double-bottom watch: no W4/W5 transitions on the latest bar")
        return 0
    if dry_run:
        print("DRY_RUN: would deliver:\n" + alert_body(events, degraded))
        return 0
    deliver(events, degraded, repo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
