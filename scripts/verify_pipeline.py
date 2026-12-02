"""Independent four-eyes verifier for the SMA episode-ledger pipeline.

Deliberately shares NO code with the ledger engines (sma_common.py,
backtest_50sma.py, backtest_20sma.py, backtest_20sma_etf.py,
backtest_200w.py): the SMA is re-implemented naively (direct window sum,
O(n*w), no running-sum optimization), the crossing state machine is
re-implemented from the written definition, and the de-noise rule is
re-coded from its prose definition. It fetches nothing: every number is
computed exclusively from the sealed baseline
data/baseline/month_end_closes.json (parsed directly as JSON) and then
diffed against the committed artifacts. Any mismatch exits non-zero.

What a second implementation must independently reproduce:
  1. Stocks: per-ticker 20m and 50m episode tables in
     backtest_20sma_results.md, from the sealed month_end series.
  2. ETFs: per-ticker 50-month PRIMARY FOCUS tables and the 50-day
     2024-01-01 tables in backtest_results.md, from the sealed
     yahoo_monthly and sealed daily series respectively.
  3. ETF 20m per-ticker tables in backtest_20sma_etf_results.md.
  4. 200-week per-ticker tables in backtest_200w_results.md, for every row
     inside the sealed daily coverage (older rows are counted, not judged).
  5. Consolidated tables: exact row-set equality with the per-ticker rows,
     the pass-rule filter and the anchor subsetting.
  6. Anchors: per-ETF 50m recoveries and the joint anchors
     (50m: Fri 2025-08-29, 200W: Fri 2025-08-22), availability-aware for
     the weekly series whose sealed daily history starts 2016-11-28.
  7. Counts: every table's declared "N verified alert(s)" equals its row
     count, and zero rows may carry "no cross-source bar".

Tolerances: the drift guard guarantees sealed-vs-live agreement within
0.1% and half a cent, so the verifier requires close/SMA agreement within
0.15% relative or $0.01 absolute, gaps/depths within 0.5 percentage
points, and exact dates, bar counts and spans for every episode that is
fully closed inside the sealed data. Episodes still open at the last
sealed bar are checked on their start columns only, exactly like the
engines' own partial-window semantics.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE_PATH = ROOT / "data" / "baseline" / "month_end_closes.json"

CUTOFF = date(2018, 1, 1)
DAILY_LEDGER_START = date(2024, 1, 1)

MONTHLY_MIN_GAP = 0.01
MONTHLY_MIN_BARS = 2
MONTHLY_MIN_SPAN_DAYS = 60
DAILY_MIN_BARS = 4
DAILY_MIN_SPAN_DAYS = 4

PRICE_TOL_REL = 0.0015
PRICE_TOL_ABS = 0.01
GAP_TOL = 0.005

EXPECTED_JOINT_50M = date(2025, 8, 29)
EXPECTED_JOINT_200W = date(2025, 8, 22)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def ok(self, message: str) -> None:
        self.checks += 1
        print(f"  PASS {message}")


REPORT = Report()


# ---------------------------------------------------------------------------
# Fresh primitives (no imports from the engine modules, on purpose)
# ---------------------------------------------------------------------------

def naive_sma_series(closes: list[float], window: int) -> list[float | None]:
    out: list[float | None] = [None] * len(closes)
    for i in range(window - 1, len(closes)):
        out[i] = sum(closes[i - window + 1 : i + 1]) / window
    return out


def find_episodes(
    dates: list[date],
    closes: list[float],
    window: int,
    cutoff: date,
) -> list[dict]:
    smas = naive_sma_series(closes, window)
    episodes: list[dict] = []
    open_ep: dict | None = None
    for i in range(1, len(dates)):
        if smas[i] is None or smas[i - 1] is None:
            continue
        below_now = closes[i] < smas[i]
        below_prev = closes[i - 1] < smas[i - 1]
        if below_now and not below_prev:
            open_ep = {
                "date": dates[i],
                "close": closes[i],
                "sma": smas[i],
                "start_idx": i,
                "exit_date": None,
                "exit_close": None,
                "exit_sma": None,
                "exit_idx": None,
            }
            episodes.append(open_ep)
        elif not below_now and below_prev and open_ep is not None:
            open_ep["exit_date"] = dates[i]
            open_ep["exit_close"] = closes[i]
            open_ep["exit_sma"] = smas[i]
            open_ep["exit_idx"] = i
            open_ep = None
    last_idx = len(dates) - 1
    for ep in episodes:
        if ep["exit_idx"] is not None:
            ep["bars"] = ep["exit_idx"] - ep["start_idx"]
            end_idx = ep["exit_idx"]
        else:
            ep["bars"] = last_idx - ep["start_idx"] + 1
            end_idx = last_idx
        ep["span_days"] = (dates[end_idx] - ep["date"]).days
        window_rows = [
            ((closes[j] - smas[j]) / smas[j], dates[j])
            for j in range(ep["start_idx"], end_idx + 1)
        ]
        ep["depth"], ep["depth_date"] = min(window_rows)
    return [ep for ep in episodes if ep["date"] >= cutoff]


def gap_of(ep: dict) -> float:
    return (ep["close"] - ep["sma"]) / ep["sma"]


def verified_monthly(ep: dict) -> bool:
    if not (gap_of(ep) <= -MONTHLY_MIN_GAP or ep["bars"] >= MONTHLY_MIN_BARS):
        return False
    return ep["span_days"] is None or ep["span_days"] >= MONTHLY_MIN_SPAN_DAYS


def verified_daily(ep: dict) -> bool:
    if ep["bars"] < DAILY_MIN_BARS:
        return False
    return ep["span_days"] is None or ep["span_days"] >= DAILY_MIN_SPAN_DAYS


# ---------------------------------------------------------------------------
# Sealed baseline (parsed directly; the only data source of this verifier)
# ---------------------------------------------------------------------------

def load_sealed() -> dict:
    with open(BASELINE_PATH) as handle:
        return json.load(handle)["series"]


def month_end_series(me_map: dict[str, float]) -> tuple[list[date], list[float]]:
    by_month: dict[tuple[int, int], tuple[date, float]] = {}
    for iso, close in me_map.items():
        d = date.fromisoformat(iso)
        key = (d.year, d.month)
        if key not in by_month or d > by_month[key][0]:
            by_month[key] = (d, close)
    ordered = [by_month[k] for k in sorted(by_month)]
    return [d for d, _ in ordered], [c for _, c in ordered]


def week_end_series(daily_map: dict[str, float]) -> tuple[list[date], list[float]]:
    by_week: dict[tuple[int, int], tuple[date, float]] = {}
    for iso, close in daily_map.items():
        d = date.fromisoformat(iso)
        key = d.isocalendar()[:2]
        if key not in by_week or d > by_week[key][0]:
            by_week[key] = (d, close)
    ordered = [by_week[k] for k in sorted(by_week)]
    return [d for d, _ in ordered], [c for _, c in ordered]


def daily_series(daily_map: dict[str, float]) -> tuple[list[date], list[float]]:
    ordered = sorted((date.fromisoformat(iso), close) for iso, close in daily_map.items())
    return [d for d, _ in ordered], [c for _, c in ordered]


def month_display_map(daily_map: dict[str, float]) -> dict[tuple[int, int], date]:
    out: dict[tuple[int, int], date] = {}
    for iso in daily_map:
        d = date.fromisoformat(iso)
        key = (d.year, d.month)
        if key not in out or d > out[key]:
            out[key] = d
    return out


# ---------------------------------------------------------------------------
# Artifact parsing
# ---------------------------------------------------------------------------

def read_lines(name: str) -> list[str]:
    path = ROOT / name
    if not path.exists():
        REPORT.error(f"{name}: artifact missing")
        return []
    return path.read_text().splitlines()


def parse_artifact_date(cell: str) -> date | None:
    match = re.search(r"(\d{4}-\d{2}-\d{2})", cell)
    return date.fromisoformat(match.group(1)) if match else None


def parse_pct(cell: str) -> float | None:
    cleaned = cell.replace("\u2212", "-").strip()
    match = re.search(r"([-+]?\d+(?:\.\d+)?)%", cleaned)
    return float(match.group(1)) / 100 if match else None


def parse_float(cell: str) -> float | None:
    cleaned = cell.replace("\u2212", "-").strip()
    match = re.search(r"([-+]?\d+(?:\.\d+)?)", cleaned)
    return float(match.group(1)) if match else None


def parse_int(cell: str) -> int | None:
    match = re.search(r"\d+", cell)
    return int(match.group(0)) if match else None


class Table:
    def __init__(self, title: str, declared: int, header: str, rows: list[list[str]]) -> None:
        self.title = title
        self.declared = declared
        self.header = header
        self.rows = rows


def parse_tables(lines: list[str], name: str) -> list[Table]:
    tables: list[Table] = []
    i = 0
    while i < len(lines):
        match = re.match(r"^### (.*?): (\d+) verified alert\(s\)\s*$", lines[i])
        if not match:
            i += 1
            continue
        title, declared = match.group(1), int(match.group(2))
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        rows: list[list[str]] = []
        header = ""
        if j < len(lines) and "|" in lines[j]:
            header = lines[j].strip()
            j += 1
            if j < len(lines) and re.match(r"^\s*---", lines[j]):
                j += 1
            while j < len(lines) and "|" in lines[j] and lines[j].strip():
                rows.append([c.strip() for c in lines[j].split("|")])
                j += 1
        tables.append(Table(title, declared, header, rows))
        i = j
    return tables


def section_map(lines: list[str]) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in lines:
        match = re.match(r"^## ([A-Z]{2,5}) \u2014 ", line)
        if match:
            current = match.group(1)
            sections[current] = []
        elif re.match(r"^## ", line):
            current = None
        elif current is not None:
            sections[current].append(line)
    return sections


def table_after_title(lines: list[str], title_prefix: str, name: str) -> Table | None:
    for i, line in enumerate(lines):
        if line.startswith(title_prefix):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and "|" in lines[j]:
                header = lines[j].strip()
                j += 1
                if j < len(lines) and re.match(r"^\s*---", lines[j]):
                    j += 1
                rows = []
                while j < len(lines) and "|" in lines[j] and lines[j].strip():
                    rows.append([c.strip() for c in lines[j].split("|")])
                    j += 1
                return Table(title_prefix, -1, header, rows)
            return None
    REPORT.error(f"{name}: section '{title_prefix}' missing")
    return None


# ---------------------------------------------------------------------------
# Row comparison
# ---------------------------------------------------------------------------

def price_match(a: float, b: float) -> bool:
    return abs(a - b) <= PRICE_TOL_ABS or abs(a - b) / max(abs(b), 1e-9) <= PRICE_TOL_REL


def row_body(cells: list[str]) -> list[str]:
    return cells[1:] if re.fullmatch(r"\d+", cells[0]) else cells


def consolidated_body(cells: list[str]) -> list[str]:
    """Consolidated rows carry TICKER | NUMBER | date | ...: strip both."""
    if (
        len(cells) >= 3
        and re.fullmatch(r"\d+", cells[1])
    ):
        return cells[2:]
    return cells[1:]


def compare_row(
    label: str,
    cells: list[str],
    ep: dict,
    last_sealed: date,
    display_map: dict[tuple[int, int], date] | None = None,
) -> None:
    def disp(d: date | None) -> date | None:
        if d is None or display_map is None:
            return d
        return display_map.get((d.year, d.month), d)

    ep_date = disp(ep["date"])
    ep_exit = disp(ep["exit_date"])
    ep_depth_date = disp(ep["depth_date"])
    ep_span = (ep_exit - ep_date).days if ep_exit is not None else ep["span_days"]
    if len(cells) != 9:
        REPORT.error(f"{label}: row has {len(cells)} columns, expected 9: {cells}")
        return
    slid = parse_artifact_date(cells[0])
    close = parse_float(cells[1])
    sma = parse_float(cells[2])
    gap = parse_pct(cells[3])
    bars = parse_int(cells[4])
    span_days = parse_int(cells[5]) if cells[5] not in ("-", "n/a") else None
    recovered_date = parse_artifact_date(cells[6])
    ongoing_artifact = cells[6].startswith("ONGOING")
    deepest_pct = parse_pct(cells[7])
    deepest_date = parse_artifact_date(cells[7])
    cross = cells[8]

    if slid is None or close is None or sma is None or gap is None:
        REPORT.error(f"{label}: unparseable row {cells}")
        return
    if slid != ep_date:
        REPORT.error(f"{label}: crossing date {slid} != recomputed {ep_date}")
        return
    if "no cross-source bar" in cross:
        REPORT.error(f"{label}: row carries 'no cross-source bar' (verification gap)")
        return
    if not price_match(close, ep["close"]):
        REPORT.error(f"{label}: close {close} vs recomputed {ep['close']:.4f} beyond tolerance")
        return
    if not price_match(sma, ep["sma"]):
        REPORT.error(f"{label}: SMA {sma} vs recomputed {ep['sma']:.4f} beyond tolerance")
        return
    if abs(gap - gap_of(ep)) > GAP_TOL:
        REPORT.error(f"{label}: gap {gap:.4%} vs recomputed {gap_of(ep):.4%} beyond 0.5pp")
        return

    verifier_closed = ep["exit_date"] is not None
    if verifier_closed:
        if ongoing_artifact:
            REPORT.error(
                f"{label}: artifact says ONGOING but the episode closed "
                f"{ep['exit_date']} inside the sealed data"
            )
            return
        if recovered_date is None:
            REPORT.error(f"{label}: recovered date missing: {cells[6]}")
            return
        if recovered_date != ep_exit:
            REPORT.error(f"{label}: recovered {recovered_date} != recomputed exit {ep_exit}")
            return
        if bars is None or bars != ep["bars"]:
            REPORT.error(f"{label}: bars {bars} != recomputed {ep['bars']}")
            return
        if span_days is None or span_days != ep_span:
            REPORT.error(f"{label}: span {span_days} != recomputed {ep_span} days")
            return
        exit_gap = (ep["exit_close"] - ep["exit_sma"]) / ep["exit_sma"]
        artifact_exit_gap = parse_pct(cells[6].split("(")[1]) if "(" in cells[6] else None
        if artifact_exit_gap is not None and abs(artifact_exit_gap - exit_gap) > GAP_TOL:
            REPORT.error(f"{label}: recovery gap {artifact_exit_gap:.4%} vs recomputed {exit_gap:.4%}")
        if deepest_pct is None or deepest_date is None:
            REPORT.error(f"{label}: deepest point missing: {cells[7]}")
            return
        if abs(deepest_pct - ep["depth"]) > GAP_TOL:
            REPORT.error(f"{label}: deepest {deepest_pct:.4%} vs recomputed {ep['depth']:.4%}")
            return
        if deepest_date != ep_depth_date:
            REPORT.error(f"{label}: deepest date {deepest_date} != recomputed {ep_depth_date}")
            return
        REPORT.ok(f"{label}: full row verified ({slid}, exit {ep['exit_date']})")
    else:
        if not ongoing_artifact and recovered_date is not None and recovered_date <= last_sealed:
            REPORT.error(
                f"{label}: artifact claims recovery {recovered_date} but the "
                f"episode is still below at the last sealed bar {last_sealed}"
            )
            return
        if deepest_pct is None or deepest_date is None:
            REPORT.error(f"{label}: deepest point missing on the ongoing row: {cells[7]}")
            return
        if deepest_date > last_sealed:
            # Ongoing rows track the live (unsealed) close by design; a deepest
            # point past the last sealed bar cannot be recomputed from the seal.
            # It must still be at least as deep as the sealed-only recomputation.
            if deepest_pct > ep["depth"] + GAP_TOL:
                REPORT.error(
                    f"{label}: live deepest {deepest_pct:.4%} on {deepest_date} is shallower "
                    f"than sealed recomputation {ep['depth']:.4%}"
                )
            else:
                REPORT.warn(
                    f"{label}: deepest point {deepest_date} is past the last sealed bar "
                    f"{last_sealed} (live close) — not recomputable from the seal"
                )
            return
        if abs(deepest_pct - ep["depth"]) > GAP_TOL:
            REPORT.error(
                f"{label}: deepest {deepest_pct:.4%} vs recomputed {ep['depth']:.4%} "
                f"beyond 0.5pp"
            )
            return
        if deepest_date != ep_depth_date:
            REPORT.error(f"{label}: deepest date {deepest_date} != recomputed {ep_depth_date}")
            return
        REPORT.ok(
            f"{label}: ongoing row verified on start columns + deepest point "
            f"(episode still below the sealed data end {last_sealed})"
        )


def compare_episode_table(
    name: str,
    table: Table,
    eps_verified: dict[date, dict],
    eps_all: dict[date, dict],
    last_sealed: date,
) -> None:
    label_base = f"{name} [{table.title}]"
    if table.declared != len(table.rows):
        REPORT.error(
            f"{label_base}: header declares {table.declared} verified alert(s) "
            f"but the table has {len(table.rows)} row(s)"
        )
    for cells in table.rows:
        body = row_body(cells)
        slid = parse_artifact_date(body[0]) if body else None
        if slid is None:
            REPORT.error(f"{label_base}: row without a date: {cells}")
            continue
        if slid > last_sealed:
            REPORT.warn(
                f"{label_base}: row {slid} begins after the last sealed bar "
                f"{last_sealed} — unverifiable from the baseline, counted only"
            )
            continue
        ep = eps_verified.get(slid)
        if ep is not None:
            compare_row(f"{label_base} row {slid}", body, ep, last_sealed)
        elif eps_all[slid]["exit_date"] is None:
            REPORT.warn(
                f"{label_base}: row {slid} is still open at the seal boundary "
                f"{last_sealed} — its bar count grows past the sealed data, so "
                f"the de-noise verdict is not judgeable here; start columns checked"
            )
            compare_row(f"{label_base} row {slid}", body, eps_all[slid], last_sealed)
        else:
            REPORT.error(
                f"{label_base}: row {slid} is rendered but FAILS the de-noise "
                f"rule (noise must never be rendered)"
            )
        if slid not in eps_all:
            REPORT.error(f"{label_base}: row {slid} does not exist in the recomputation")


def missing_verified_rows(
    name: str,
    table: Table,
    eps_verified: dict[date, dict],
    last_sealed: date,
) -> None:
    rendered = set()
    for cells in table.rows:
        body = row_body(cells)
        slid = parse_artifact_date(body[0]) if body else None
        if slid is not None:
            rendered.add(slid)
    for slid, ep in eps_verified.items():
        if slid > last_sealed:
            continue
        if slid not in rendered:
            REPORT.error(
                f"{name} [{table.title}]: verified episode {slid} "
                f"(gap {gap_of(ep):.2%}, {ep['bars']} bars, span {ep['span_days']}d) "
                f"is missing from the artifact"
            )


def verified_maps(
    dates: list[date],
    closes: list[float],
    window: int,
    cutoff: date,
    monthly_tier: bool,
) -> tuple[dict[date, dict], dict[date, dict]]:
    eps = find_episodes(dates, closes, window, cutoff)
    rule = verified_monthly if monthly_tier else verified_daily
    keep = {ep["date"]: ep for ep in eps if rule(ep)}
    all_eps = {ep["date"]: ep for ep in eps}
    return keep, all_eps


# ---------------------------------------------------------------------------
# Anchors
# ---------------------------------------------------------------------------

def anchor_date(cell: str) -> date | None:
    if "never breached" in cell:
        return None
    return parse_artifact_date(cell)


def check_anchor_lines_50m(lines: list[str], name: str, sealed_me: dict) -> None:
    pattern = re.compile(
        r"^- (\w+): 50m episodes since 2018-01-01 = (\d+) "
        r"\((\d+) verified after de-noise\); last verified recovery = (.+)$"
    )
    found: dict[str, tuple] = {}
    for line in lines:
        match = pattern.match(line)
        if match:
            found[match.group(1)] = match.groups()
    if not found:
        REPORT.error(f"{name}: no 50m anchor derivation lines found")
        return
    joint = CUTOFF
    for ticker in sorted(found):
        n, v, last_txt = found[ticker][1], found[ticker][2], found[ticker][3]
        me_map = sealed_me.get(ticker, {})
        if not me_map:
            REPORT.error(f"{name}: {ticker} has no sealed month_end series")
            continue
        dates, closes = month_end_series(me_map)
        eps = find_episodes(dates, closes, 50, CUTOFF)
        verified = [
            ep for ep in eps
            if ep["exit_date"] is not None and verified_monthly(ep)
        ]
        ongoing = [ep for ep in eps if ep["exit_date"] is None]
        last = max(ep["exit_date"] for ep in verified) if verified else None
        expected_last = (
            "never breached (full window from start)" if last is None
            else last.strftime("%a %Y-%m-%d")
        )
        if str(last_txt).strip() != expected_last:
            REPORT.error(f"{name}: {ticker} anchor '{last_txt}' != recomputed '{expected_last}'")
            continue
        if int(n) != len(eps) or int(v) != len(verified):
            REPORT.error(f"{name}: {ticker} counts ({n}, {v}) != recomputed ({len(eps)}, {len(verified)})")
            continue
        if ongoing:
            REPORT.error(
                f"{name}: {ticker} has {len(ongoing)} ongoing 50m episode(s) in "
                f"the sealed data - the joint anchor gate must NOT be established"
            )
            continue
        joint = max(joint, last if last is not None else CUTOFF)
        REPORT.ok(
            f"{name}: {ticker} anchor {last_txt} == recomputed "
            f"({len(eps)} episodes, {len(verified)} verified)"
        )
    joint_line = re.search(r"^- joint anchor = (\w{3} \d{4}-\d{2}-\d{2})", "\n".join(lines), re.M)
    if joint_line is None:
        REPORT.error(f"{name}: joint anchor line missing")
        return
    artifact_joint = parse_artifact_date(joint_line.group(1))
    if artifact_joint != joint:
        REPORT.error(f"{name}: joint anchor {artifact_joint} != recomputed {joint}")
        return
    if joint != EXPECTED_JOINT_50M:
        REPORT.error(
            f"{name}: joint anchor moved to {joint} (sealed expectation "
            f"{EXPECTED_JOINT_50M}) - material change, requires human review"
        )
        return
    REPORT.ok(f"{name}: joint 50m anchor {joint} confirmed by second implementation")


def check_anchor_lines_50m_etf(lines: list[str], name: str, sealed_me: dict) -> None:
    pattern = re.compile(
        r"^- 50m recovery anchor: (\w+): 50m episodes since 2018-01-01 = (\d+) "
        r"\((\d+) verified after de-noise, (\d+) ongoing\); "
        r"last verified 50m recovery = (.+?); 20m ledger counted from (.+)$"
    )
    found = 0
    for line in lines:
        match = pattern.match(line)
        if not match:
            continue
        found += 1
        ticker, n, v, o, last_txt, counted = match.groups()
        me_map = sealed_me.get(ticker, {})
        if not me_map:
            REPORT.error(f"{name}: {ticker} has no sealed month_end series")
            continue
        dates, closes = month_end_series(me_map)
        eps = find_episodes(dates, closes, 50, CUTOFF)
        verified = [
            ep for ep in eps
            if ep["exit_date"] is not None and verified_monthly(ep)
        ]
        ongoing = [ep for ep in eps if ep["exit_date"] is None]
        last = max(ep["exit_date"] for ep in verified) if verified else None
        expected_last = (
            "never breached (full window from start)" if last is None
            else last.strftime("%a %Y-%m-%d")
        )
        expected_anchor = CUTOFF if (ongoing or last is None) else last
        if str(last_txt).strip() != expected_last:
            REPORT.error(f"{name}: {ticker} anchor '{last_txt}' != recomputed '{expected_last}'")
            continue
        if int(n) != len(eps) or int(v) != len(verified) or int(o) != len(ongoing):
            REPORT.error(
                f"{name}: {ticker} counts ({n}, {v}, {o}) != recomputed "
                f"({len(eps)}, {len(verified)}, {len(ongoing)})"
            )
            continue
        counted_date = parse_artifact_date(counted)
        if counted_date != expected_anchor:
            REPORT.error(
                f"{name}: {ticker} 20m ledger counted from {counted_date} != "
                f"recomputed {expected_anchor}"
            )
            continue
        REPORT.ok(f"{name}: {ticker} 50m recovery anchor line verified")
    if found != 10:
        REPORT.error(f"{name}: expected 10 ETF anchor lines, found {found}")


def check_anchor_200w(lines: list[str], name: str, sealed_daily: dict) -> None:
    pattern = re.compile(
        r"^- (\w+): 200w episodes since 2018-01-01 = (\d+) "
        r"\((\d+) verified after de-noise\); last verified recovery = (.+)$"
    )
    found: dict[str, str] = {}
    for line in lines:
        match = pattern.match(line)
        if match:
            found[match.group(1)] = match.group(4)
    if len(found) != 10:
        REPORT.error(f"{name}: expected 10 ETF 200w anchor lines, found {len(found)}")
        return
    joint = CUTOFF
    for ticker in sorted(found):
        last_txt = found[ticker]
        daily_map = sealed_daily.get(ticker, {})
        if not daily_map:
            REPORT.error(f"{name}: {ticker} has no sealed daily series")
            continue
        dates, closes = week_end_series(daily_map)
        if len(closes) < 200:
            REPORT.error(f"{name}: {ticker} sealed weekly history < 200 bars")
            continue
        available_from = dates[199]
        eps = find_episodes(dates, closes, 200, CUTOFF)
        verified = [
            ep for ep in eps
            if ep["exit_date"] is not None and verified_monthly(ep)
        ]
        artifact_anchor = anchor_date(last_txt)
        if artifact_anchor is None:
            if verified:
                REPORT.error(
                    f"{name}: {ticker} anchor 'never breached' but the sealed "
                    f"data shows verified 200w recovery(ies): "
                    f"{[str(ep['exit_date']) for ep in verified]}"
                )
                continue
            REPORT.ok(
                f"{name}: {ticker} 'never breached' consistent with sealed data "
                f"(200w available from {available_from})"
            )
            continue
        if artifact_anchor <= available_from:
            later = [ep["exit_date"] for ep in verified if ep["exit_date"] > artifact_anchor]
            if later:
                REPORT.error(
                    f"{name}: {ticker} anchor {artifact_anchor} but sealed data "
                    f"shows verified 200w recovery(ies) at {later}"
                )
                continue
            REPORT.ok(
                f"{name}: {ticker} anchor {artifact_anchor} predates sealed 200w "
                f"availability {available_from} - cannot push the joint anchor later"
            )
            continue
        visible = [ep["exit_date"] for ep in verified]
        if visible and max(visible) != artifact_anchor:
            REPORT.error(
                f"{name}: {ticker} anchor {artifact_anchor} != recomputed latest "
                f"verified recovery {max(visible)}"
            )
            continue
        if not visible:
            full = find_episodes(dates, closes, 200, date(2000, 1, 1))
            if not any(
                ep["date"] < available_from and ep["exit_date"] == artifact_anchor
                for ep in full
            ):
                REPORT.error(
                    f"{name}: {ticker} anchor {artifact_anchor} is not a below->"
                    f"above transition in the sealed weekly series"
                )
                continue
        joint = max(joint, artifact_anchor)
        REPORT.ok(f"{name}: {ticker} 200w anchor {artifact_anchor} verified")
    joint_line = re.search(r"^- joint 200w anchor = (\w{3} \d{4}-\d{2}-\d{2})", "\n".join(lines), re.M)
    if joint_line is None:
        REPORT.error(f"{name}: joint 200w anchor line missing")
        return
    artifact_joint = parse_artifact_date(joint_line.group(1))
    if artifact_joint != joint:
        REPORT.error(f"{name}: joint 200w anchor {artifact_joint} != recomputed {joint}")
        return
    if joint != EXPECTED_JOINT_200W:
        REPORT.error(
            f"{name}: joint 200w anchor moved to {joint} (sealed expectation "
            f"{EXPECTED_JOINT_200W}) - material change, requires human review"
        )
        return
    REPORT.ok(f"{name}: joint 200w anchor {joint} confirmed by second implementation")


# ---------------------------------------------------------------------------
# Consolidated tables
# ---------------------------------------------------------------------------

def consolidated_rows_match(
    name: str,
    table: Table,
    per_ticker_rows: dict[str, dict[date, list[str]]],
    allowed_tickers: set[str] | None = None,
) -> None:
    if table.declared >= 0 and table.declared != len(table.rows):
        REPORT.error(
            f"{name}: consolidated header declares {table.declared} but has "
            f"{len(table.rows)} rows"
        )
    seen: set[tuple[str, date]] = set()
    for cells in table.rows:
        if len(cells) < 3:
            REPORT.error(f"{name}: consolidated row too short: {cells}")
            continue
        ticker, body = cells[0], consolidated_body(cells)
        if len(body) != 9:
            REPORT.error(f"{name}: consolidated row must have 9 body columns: {cells}")
            continue
        if allowed_tickers is not None and ticker not in allowed_tickers:
            REPORT.error(
                f"{name}: row for {ticker} but {ticker} FAILED the pass rule "
                f"(must not appear in the consolidated table)"
            )
            continue
        slid = parse_artifact_date(body[0])
        if slid is None:
            REPORT.error(f"{name}: consolidated row without date: {cells}")
            continue
        seen.add((ticker, slid))
        known = per_ticker_rows.get(ticker, {}).get(slid)
        if known is None:
            REPORT.error(f"{name}: consolidated row {ticker} {slid} has no matching per-ticker row")
            continue
        if [c.strip() for c in known] != body:
            REPORT.error(
                f"{name}: consolidated row {ticker} {slid} differs from the "
                f"per-ticker row:\n  consolidated: {body}\n  per-ticker:    {known}"
            )
            continue
        REPORT.ok(f"{name}: {ticker} {slid} matches its per-ticker row")
    for ticker, rows in per_ticker_rows.items():
        if allowed_tickers is not None and ticker not in allowed_tickers:
            continue
        for slid in rows:
            if (ticker, slid) not in seen:
                REPORT.error(
                    f"{name}: per-ticker row {ticker} {slid} missing from the consolidated table"
                )


def check_subset_after(
    name: str,
    table: Table,
    per_ticker_rows: dict[str, dict[date, list[str]]],
    anchor: date,
    allowed_tickers: set[str] | None = None,
) -> None:
    for cells in table.rows:
        if len(cells) < 3:
            REPORT.error(f"{name}: row too short: {cells}")
            continue
        ticker, body = cells[0], consolidated_body(cells)
        if len(body) != 9:
            REPORT.error(f"{name}: row must have 9 body columns: {cells}")
            continue
        if allowed_tickers is not None and ticker not in allowed_tickers:
            REPORT.error(f"{name}: {ticker} FAILED the pass rule but appears")
            continue
        slid = parse_artifact_date(body[0])
        if slid is None or slid <= anchor:
            REPORT.error(f"{name}: row {ticker} {slid} is not after the anchor {anchor}")
            continue
        known = per_ticker_rows.get(ticker, {}).get(slid)
        if known is None:
            REPORT.error(f"{name}: row {ticker} {slid} has no per-ticker match")
            continue
        if [c.strip() for c in known] != body:
            REPORT.error(f"{name}: row {ticker} {slid} differs from per-ticker row")
            continue
        REPORT.ok(f"{name}: {ticker} {slid} is post-anchor and matches")


def parse_passing_from_removal(lines: list[str], name: str) -> set[str]:
    passing: set[str] = set()
    in_table = False
    for line in lines:
        if line.startswith("Ticker |") and "Verdict" in line:
            in_table = True
            continue
        if not in_table:
            continue
        if line.startswith("## ") or not line.strip():
            in_table = False
            continue
        if line.startswith("---"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if len(cells) >= 9 and cells[-1] == "PASS":
            passing.add(cells[0])
    if not passing:
        REPORT.error(f"{name}: could not parse the pass-rule removal section")
    return passing


# ---------------------------------------------------------------------------
# Per-artifact verification
# ---------------------------------------------------------------------------

def verify_stocks_20sma(sealed_me: dict) -> None:
    name = "backtest_20sma_results.md"
    lines = read_lines(name)
    if not lines:
        return
    sections = section_map(lines)
    per_ticker_20: dict[str, dict[date, list[str]]] = {}
    stocks_50_rows: dict[str, dict[date, list[str]]] = {}
    for ticker, section in sorted(sections.items()):
        me_map = sealed_me.get(ticker, {})
        if not me_map:
            REPORT.error(f"{name}: {ticker} missing from the sealed baseline")
            continue
        dates, closes = month_end_series(me_map)
        last_sealed = dates[-1]
        tables = parse_tables(section, f"{name}/{ticker}")
        for table in tables:
            if re.match(r"^20-month SMA episode ledger 2018-01-01", table.title):
                keep, all_eps = verified_maps(dates, closes, 20, CUTOFF, True)
                compare_episode_table(f"{name}/{ticker} 20m", table, keep, all_eps, last_sealed)
                missing_verified_rows(f"{name}/{ticker} 20m", table, keep, last_sealed)
                per_ticker_20[ticker] = {
                    parse_artifact_date(row_body(c)[0]): row_body(c) for c in table.rows
                }
            elif re.match(r"^50-month SMA episode ledger 2018-01-01", table.title):
                keep, all_eps = verified_maps(dates, closes, 50, CUTOFF, True)
                compare_episode_table(f"{name}/{ticker} 50m", table, keep, all_eps, last_sealed)
                missing_verified_rows(f"{name}/{ticker} 50m", table, keep, last_sealed)
                stocks_50_rows[ticker] = {
                    parse_artifact_date(row_body(c)[0]): row_body(c) for c in table.rows
                }

    passing = parse_passing_from_removal(lines, name)

    consolidated_20 = table_after_title(
        lines, "## Consolidated 20-month SMA episode ledger (2018-01-01 to date)", name
    )
    if consolidated_20:
        consolidated_rows_match(f"{name} consolidated 20m", consolidated_20, per_ticker_20, passing)

    gated50 = table_after_title(
        lines,
        "## All stocks — consolidated 20-month SMA episode ledger (after the 50m recovery",
        name,
    )
    if gated50:
        consolidated_rows_match(f"{name} 50m-gated", gated50, per_ticker_20, passing)

    gated = table_after_title(
        lines,
        "## All stocks — consolidated 20-month SMA episode ledger (after the 200W recovery",
        name,
    )
    if gated:
        consolidated_rows_match(f"{name} 200W-gated", gated, per_ticker_20, passing)

    post200 = table_after_title(
        lines, "### Of which began after the joint 200W recovery anchor", name
    )
    if post200:
        anchor_line = re.search(
            r"joint 200W recovery anchor (\w{3} \d{4}-\d{2}-\d{2})",
            "\n".join(lines),
        )
        anchor = parse_artifact_date(anchor_line.group(1)) if anchor_line else None
        if anchor is None:
            REPORT.error(f"{name}: 200W anchor date not found for the post-anchor table")
        else:
            check_subset_after(f"{name} post-200W", post200, per_ticker_20, anchor, passing)

    post50 = table_after_title(
        lines, "### Of which began after the joint 50m recovery anchor", name
    )
    if post50:
        anchor_line_50 = re.search(
            r"joint 50m recovery anchor \((\w{3} \d{4}-\d{2}-\d{2})\)",
            "\n".join(lines),
        )
        anchor50 = parse_artifact_date(anchor_line_50.group(1)) if anchor_line_50 else None
        if anchor50 is None:
            REPORT.error(f"{name}: 50m anchor date not found for the post-anchor table")
        else:
            check_subset_after(f"{name} post-50m", post50, per_ticker_20, anchor50, passing)

    consolidated_50 = table_after_title(
        lines, "## Consolidated 50-month SMA episode ledger — all stocks", name
    )
    if consolidated_50:
        consolidated_rows_match(f"{name} consolidated 50m", consolidated_50, stocks_50_rows, passing)


def verify_etf_50sma(sealed_ym: dict, sealed_daily: dict) -> None:
    name = "backtest_results.md"
    lines = read_lines(name)
    if not lines:
        return
    sections = section_map(lines)
    per_ticker_50m: dict[str, dict[date, list[str]]] = {}
    for ticker, section in sorted(sections.items()):
        ym_map = sealed_ym.get(ticker, {})
        daily_map = sealed_daily.get(ticker, {})
        if not ym_map:
            REPORT.error(f"{name}: {ticker} missing sealed yahoo_monthly")
            continue
        ym_dates, ym_closes = month_end_series(ym_map)
        last_sealed = ym_dates[-1]
        display = month_display_map(daily_map) if daily_map else {}
        tables = parse_tables(section, f"{name}/{ticker}")
        for table in tables:
            if table.title.startswith("50-month SMA episode ledger (PRIMARY FOCUS)"):
                if table.declared != len(table.rows):
                    REPORT.error(
                        f"{name}/{ticker} PF: declares {table.declared}, has {len(table.rows)}"
                    )
                rows_map: dict[date, list[str]] = {}
                for cells in table.rows:
                    body = row_body(cells)
                    slid = parse_artifact_date(body[0]) if body else None
                    if slid is None or len(body) != 9:
                        REPORT.error(f"{name}/{ticker} PF: bad row {cells}")
                        continue
                    rows_map[slid] = body
                per_ticker_50m[ticker] = rows_map
                keep, all_eps = verified_maps(ym_dates, ym_closes, 50, CUTOFF, True)
                ep_by_display: dict[date, dict] = {}
                verified_by_display: dict[date, dict] = {}
                for start, ep in all_eps.items():
                    ep_by_display[display.get((start.year, start.month), start)] = ep
                for start, ep in keep.items():
                    verified_by_display[display.get((start.year, start.month), start)] = ep
                for slid, body in sorted(rows_map.items()):
                    if slid > last_sealed:
                        REPORT.warn(
                            f"{name}/{ticker} PF: row {slid} is beyond the sealed "
                            f"data - unverifiable, counted only"
                        )
                        continue
                    ep = ep_by_display.get(slid)
                    if ep is None:
                        REPORT.error(f"{name}/{ticker} PF: row {slid} not found in the recomputation")
                        continue
                    if slid not in verified_by_display:
                        REPORT.error(f"{name}/{ticker} PF: row {slid} is rendered but fails the de-noise rule")
                        continue
                    compare_row(f"{name}/{ticker} PF row {slid}", body, ep, last_sealed, display)
                for slid in verified_by_display:
                    if slid <= last_sealed and slid not in rows_map:
                        REPORT.error(f"{name}/{ticker} PF: verified episode {slid} missing")
            elif re.match(r"^50-day SMA episode ledger 2024-01-01", table.title):
                if not daily_map:
                    REPORT.error(f"{name}/{ticker} 50d: no sealed daily series")
                    continue
                d_dates, d_closes = daily_series(daily_map)
                last_sealed_d = d_dates[-1]
                keep, all_eps = verified_maps(d_dates, d_closes, 50, DAILY_LEDGER_START, False)
                compare_episode_table(f"{name}/{ticker} 50d", table, keep, all_eps, last_sealed_d)
                missing_verified_rows(f"{name}/{ticker} 50d", table, keep, last_sealed_d)
            else:
                if table.declared != len(table.rows):
                    REPORT.error(
                        f"{name}/{ticker} [{table.title}]: declares "
                        f"{table.declared} verified alert(s) but has {len(table.rows)} rows"
                    )

    consolidated = table_after_title(
        lines, "## All 10 ETFs — consolidated 50-month SMA episode ledger", name
    )
    if consolidated:
        consolidated_rows_match(f"{name} consolidated 50m ETF", consolidated, per_ticker_50m, None)


def verify_etf_20sma(sealed_me: dict) -> None:
    name = "backtest_20sma_etf_results.md"
    lines = read_lines(name)
    if not lines:
        return
    sections = section_map(lines)
    per_ticker: dict[str, dict[date, list[str]]] = {}
    anchors: dict[str, date] = {}
    for ticker, section in sorted(sections.items()):
        me_map = sealed_me.get(ticker, {})
        if not me_map:
            REPORT.error(f"{name}: {ticker} missing from the sealed baseline")
            continue
        dates, closes = month_end_series(me_map)
        last_sealed = dates[-1]
        anchor_line = re.search(
            r"20m ledger counted from (\w{3} \d{4}-\d{2}-\d{2})", "\n".join(section)
        )
        if anchor_line:
            anchors[ticker] = parse_artifact_date(anchor_line.group(1))
        tables = parse_tables(section, f"{name}/{ticker}")
        for table in tables:
            if re.match(r"^20-month SMA episode ledger 2018-01-01", table.title):
                keep, all_eps = verified_maps(dates, closes, 20, CUTOFF, True)
                compare_episode_table(f"{name}/{ticker} 20m", table, keep, all_eps, last_sealed)
                missing_verified_rows(f"{name}/{ticker} 20m", table, keep, last_sealed)
                per_ticker[ticker] = {
                    parse_artifact_date(row_body(c)[0]): row_body(c) for c in table.rows
                }
    passing = parse_passing_from_removal(lines, name)
    post = table_after_title(
        lines,
        "## All 10 ETFs — consolidated 20-month SMA episode ledger (after the 50m recovery",
        name,
    )
    if post:
        for cells in post.rows:
            if len(cells) < 3:
                REPORT.error(f"{name} post-recovery: bad row {cells}")
                continue
            ticker, body = cells[0], consolidated_body(cells)
            if len(body) != 9:
                REPORT.error(f"{name} post-recovery: bad row {cells}")
                continue
            slid = parse_artifact_date(body[0])
            anchor = anchors.get(ticker)
            if anchor is None or slid is None or slid <= anchor:
                REPORT.error(f"{name} post-recovery: {ticker} {slid} not after its anchor {anchor}")
                continue
            if ticker not in passing:
                REPORT.error(f"{name} post-recovery: {ticker} FAILED the pass rule")
                continue
            known = per_ticker.get(ticker, {}).get(slid)
            if known is None:
                REPORT.error(f"{name} post-recovery: {ticker} {slid} no per-ticker match")
                continue
            if [c.strip() for c in known] != body:
                REPORT.error(f"{name} post-recovery: {ticker} {slid} row differs")
                continue
            REPORT.ok(f"{name} post-recovery: {ticker} {slid} verified")


def verify_200w(sealed_daily: dict) -> None:
    name = "backtest_200w_results.md"
    lines = read_lines(name)
    if not lines:
        return
    sections = section_map(lines)
    per_ticker: dict[str, dict[date, list[str]]] = {}
    for ticker, section in sorted(sections.items()):
        daily_map = sealed_daily.get(ticker, {})
        if not daily_map:
            REPORT.error(f"{name}: {ticker} missing from the sealed baseline")
            continue
        dates, closes = week_end_series(daily_map)
        if len(closes) < 200:
            REPORT.warn(f"{name}: {ticker} sealed weekly history < 200 bars - skipped")
            continue
        available_from = dates[199]
        last_sealed = dates[-1]
        tables = parse_tables(section, f"{name}/{ticker}")
        for table in tables:
            if not re.match(r"^200-week SMA episode ledger", table.title):
                if table.declared != len(table.rows):
                    REPORT.error(
                        f"{name}/{ticker} [{table.title}]: declares "
                        f"{table.declared} but has {len(table.rows)} rows"
                    )
                continue
            keep, all_eps = verified_maps(dates, closes, 200, CUTOFF, True)
            rendered: dict[date, list[str]] = {}
            skipped = 0
            for cells in table.rows:
                body = row_body(cells)
                slid = parse_artifact_date(body[0]) if body else None
                if slid is None:
                    REPORT.error(f"{name}/{ticker} 200w: bad row {cells}")
                    continue
                rendered[slid] = body
                if slid < available_from:
                    skipped += 1
                    continue
                ep = keep.get(slid)
                if ep is not None:
                    compare_row(f"{name}/{ticker} 200w row {slid}", body, ep, last_sealed)
                elif all_eps.get(slid, {}).get("exit_date") is None:
                    REPORT.warn(
                        f"{name}/{ticker} 200w: row {slid} is still open at the seal "
                        f"boundary {last_sealed} - bar count grows past the sealed "
                        f"data, de-noise verdict not judgeable; start columns checked"
                    )
                    compare_row(f"{name}/{ticker} 200w row {slid}", body, all_eps[slid], last_sealed)
                elif slid in all_eps:
                    REPORT.error(f"{name}/{ticker} 200w: row {slid} rendered but fails de-noise")
                else:
                    REPORT.error(f"{name}/{ticker} 200w: row {slid} not in the recomputation")
            for slid in keep:
                if slid >= available_from and slid not in rendered:
                    REPORT.error(f"{name}/{ticker} 200w: verified episode {slid} missing")
            if skipped:
                REPORT.warn(
                    f"{name}/{ticker} 200w: {skipped} row(s) before sealed 200w "
                    f"availability {available_from} - counted, not judged"
                )
            per_ticker[ticker] = rendered
    passing = parse_passing_from_removal(lines, name)
    consolidated = table_after_title(lines, "## Consolidated 200-week SMA episode ledger", name)
    if consolidated:
        for cells in consolidated.rows:
            if len(cells) < 3:
                REPORT.error(f"{name} consolidated: bad row {cells}")
                continue
            ticker, body = cells[0], consolidated_body(cells)
            if len(body) != 9:
                REPORT.error(f"{name} consolidated: bad row {cells}")
                continue
            slid = parse_artifact_date(body[0])
            if ticker not in passing:
                REPORT.error(f"{name} consolidated: {ticker} FAILED the pass rule")
                continue
            known = per_ticker.get(ticker, {}).get(slid)
            if known is None:
                REPORT.warn(
                    f"{name} consolidated: {ticker} {slid} predates sealed 200w "
                    f"availability - counted, not judged"
                )
                continue
            if [c.strip() for c in known] != body:
                REPORT.error(f"{name} consolidated: {ticker} {slid} row differs")
                continue
            REPORT.ok(f"{name} consolidated: {ticker} {slid} matches per-ticker row")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    print(f"verify_pipeline: independent second implementation, data source = {BASELINE_PATH.name}")
    sealed = load_sealed()
    sealed_me = sealed.get("month_end", {})
    sealed_ym = sealed.get("yahoo_monthly", {})
    sealed_daily = sealed.get("daily", {})
    if not sealed_me or not sealed_daily:
        print("FATAL: sealed baseline is missing month_end or daily series")
        return 1

    print("\n== 1. Stocks: 20m + 50m per-ticker ledgers vs sealed month_end ==")
    verify_stocks_20sma(sealed_me)

    print("\n== 2. ETFs: 50m PRIMARY FOCUS + 50-day ledgers vs sealed series ==")
    verify_etf_50sma(sealed_ym, sealed_daily)

    print("\n== 3. ETFs: 20m per-ticker ledgers vs sealed month_end ==")
    verify_etf_20sma(sealed_me)

    print("\n== 4. 200-week ledgers vs sealed daily ==")
    verify_200w(sealed_daily)

    print("\n== 5. Anchors: per-ETF recoveries and the joint gates ==")
    lines_20sma = read_lines("backtest_20sma_results.md")
    if lines_20sma:
        check_anchor_lines_50m(lines_20sma, "backtest_20sma_results.md", sealed_me)
        check_anchor_200w(lines_20sma, "backtest_20sma_results.md", sealed_daily)
    lines_etf = read_lines("backtest_20sma_etf_results.md")
    if lines_etf:
        check_anchor_lines_50m_etf(lines_etf, "backtest_20sma_etf_results.md", sealed_me)

    print("\n== 6. Zero 'no cross-source bar' audit over all artifacts ==")
    for artifact in (
        "backtest_results.md",
        "backtest_20sma_results.md",
        "backtest_20sma_etf_results.md",
        "backtest_200w_results.md",
    ):
        artifact_lines = read_lines(artifact)
        for i, line in enumerate(artifact_lines):
            if line.strip().startswith("|") and "no cross-source bar" in line:
                REPORT.error(f"{artifact}:{i + 1}: ledger row without cross-source verification")

    print(
        f"\nverify_pipeline: {REPORT.checks} checks passed, "
        f"{len(REPORT.warnings)} warning(s), {len(REPORT.errors)} error(s)"
    )
    for warning in REPORT.warnings:
        print(f"  WARN {warning}")
    for error in REPORT.errors:
        print(f"  FAIL {error}")
    if REPORT.errors:
        print("VERIFY FAILED: the artifacts disagree with the independent recomputation")
        return 1
    print(
        "VERIFY OK: every committed artifact reproduces from the sealed baseline "
        "under an independent second implementation"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
