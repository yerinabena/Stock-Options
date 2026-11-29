"""Sealed baseline drift guard — the permanent anti-drift mechanism.

Problem (autopsied): the external cross-source (stockanalysis.com) silently
shrank from multi-year history to ~1 year of coverage, so 261 ledger rows lost
their independent verification ("no cross-source bar") and any value mutation
on the primary source (Yahoo) would pass undetected. That silent degradation
was the drift channel.

Mechanism (fail-closed, append-only):
  1. The validated month-end close series (and the raw Yahoo monthly bars used
     by the 50-month ledger) are SEALED into a committed snapshot:
     data/baseline/month_end_closes.json.
  2. Every run must reproduce every sealed bar within DRIFT_TOLERANCE. A
     missing sealed bar (coverage loss) or a changed value is a DRIFT ALARM:
     the report is flagged, the run exits non-zero and no alert fires.
  3. Sealed values are immutable: scripts/seal_baseline.py only APPENDS new
     bars; it refuses to alter an existing sealed value unless the operator
     passes --reseal explicitly, and every reseal is recorded in the snapshot
     metadata.
  4. When the external cross-source has no bar for a date, the sealed value
     serves as the verification reference, tagged "sealed" — so no row ever
     silently loses its verification again.
"""

import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

BASELINE_PATH = Path(__file__).resolve().parents[1] / "data" / "baseline" / "month_end_closes.json"
DRIFT_TOLERANCE = 0.001
DRIFT_ABS_TOLERANCE = 0.005  # half a cent — sub-cent float noise on tiny adjusted prices is not drift


def load() -> dict:
    """Return {kind: {ticker: {iso_date: close}}} from the sealed snapshot."""
    try:
        with open(BASELINE_PATH) as handle:
            payload = json.load(handle)
    except FileNotFoundError:
        return {}
    return payload.get("series", {})


def completed_months(series: list[tuple[date, float]]) -> list[tuple[date, float]]:
    """Drop the live (partial) month — its close changes daily and must never be sealed.

    UTC 'today' pins the month boundary so a run just after midnight UTC can
    never flip a month's completeness relative to any other run.
    """
    first_of_current = datetime.now(timezone.utc).date().replace(day=1)
    return [(d, c) for d, c in series if d < first_of_current]


def drift_alarms(
    ticker: str,
    series: list[tuple[date, float]],
    sealed_map: dict,
    flag_missing: bool = True,
    window_start: date | None = None,
) -> list[str]:
    """Compare the live series against the sealed bars; return alarm strings.

    flag_missing=False for series fetched over a rolling window shorter than
    the sealed history (e.g. 2y/10y daily): bars legitimately leaving the
    window are not alarms, value changes still are. window_start skips sealed
    bars older than the fetched window entirely (they cannot be observed by
    this fetch, so neither their absence nor their value can be judged).
    """
    if not sealed_map:
        return []
    live = {d.isoformat(): c for d, c in series}
    alarms: list[str] = []
    for iso, sealed in sorted(sealed_map.items()):
        if window_start is not None and date.fromisoformat(iso) < window_start:
            continue
        if iso not in live:
            if not flag_missing:
                continue
            alarms.append(
                f"{ticker} {iso}: sealed close {sealed} missing from live fetch (coverage loss)"
            )
            continue
        deviation = abs(live[iso] - sealed) / sealed
        if deviation > DRIFT_TOLERANCE and abs(live[iso] - sealed) > DRIFT_ABS_TOLERANCE:
            alarms.append(
                f"{ticker} {iso}: DRIFT — sealed {sealed} vs live {live[iso]:.4f} "
                f"({deviation:.2%} > {DRIFT_TOLERANCE:.2%})"
            )
    return alarms


def new_bars(series: list[tuple[date, float]], sealed_map: dict) -> list[tuple[date, float]]:
    """Bars not yet sealed (candidates for the append-only seal step)."""
    return [(d, c) for d, c in series if d.isoformat() not in sealed_map]


def verify_ref(event_date: date, close: float, refs: dict, sealed_map: dict) -> str:
    """Cross-source verification with sealed-baseline fallback.

    External ref (stockanalysis) wins when a bar exists; otherwise the sealed
    baseline value is the reference, tagged 'sealed' so the provenance stays
    explicit. Deviations beyond MAX_CROSS_SOURCE_DEVIATION-equivalent are
    MISMATCHes; absence of both is reported as unverified, never as OK.
    """
    from sma_common import MAX_CROSS_SOURCE_DEVIATION

    ref = refs.get(event_date)
    tag = ""
    if ref is None:
        sealed = sealed_map.get(event_date.isoformat())
        if sealed is not None:
            ref, tag = sealed, " (sealed)"
    if ref is None:
        return "no cross-source bar"
    deviation = abs(close - ref) / ref
    flag = " OK" if deviation <= MAX_CROSS_SOURCE_DEVIATION else f" MISMATCH {deviation:.2%}"
    return f"ref {ref:.2f}{flag}{tag}"


def seal_series(kind: str, ticker: str, series: list[tuple[date, float]], reseal: bool = False) -> list[str]:
    """Append-only seal of one ticker series into the snapshot.

    Existing sealed values are immutable: a differing live value is refused
    unless reseal=True, and every change is recorded in the snapshot metadata.
    Returns the change notes.
    """
    payload: dict = {}
    try:
        with open(BASELINE_PATH) as handle:
            payload = json.load(handle)
    except FileNotFoundError:
        payload = {"meta": {}, "series": {}}
    payload.setdefault("meta", {})
    payload.setdefault("series", {}).setdefault(kind, {}).setdefault(ticker, {})
    bucket = payload["series"][kind][ticker]
    notes: list[str] = []
    for d, close in sorted(series):
        iso = d.isoformat()
        if iso in bucket:
            if abs(bucket[iso] - close) / bucket[iso] > DRIFT_TOLERANCE:
                if reseal:
                    old = bucket[iso]
                    bucket[iso] = round(close, 4)
                    notes.append(
                        f"{kind}/{ticker} {iso}: resealed {old} -> {close:.4f}"
                    )
                    payload["meta"].setdefault("reseals", []).append(
                        f"{date.today().isoformat()} {kind}/{ticker} {iso}: "
                        f"{old} -> {close:.4f}"
                    )
                else:
                    notes.append(
                        f"{kind}/{ticker} {iso}: SEALED VALUE DIFFERS ({bucket[iso]} vs "
                        f"{close:.4f}) — refused; pass --reseal to override explicitly"
                    )
        else:
            bucket[iso] = round(close, 4)
    payload["meta"]["last_seal"] = date.today().isoformat()
    payload["meta"].setdefault("seals", []).append(
        f"{date.today().isoformat()} {kind}/{ticker}: {len(series)} bars"
    )
    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(BASELINE_PATH, "w") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")
    return notes


def main() -> int:
    """Drift-guard CLI over the committed snapshot: report, never fetch."""
    sealed = load()
    if not sealed:
        print("no baseline sealed yet — run scripts/seal_baseline.py first")
        return 1
    for kind, tickers in sorted(sealed.items()):
        for ticker, bucket in sorted(tickers.items()):
            dates = sorted(bucket)
            if dates:
                print(f"{kind}/{ticker}: {len(dates)} sealed bars, {dates[0]} to {dates[-1]}")
    print(f"snapshot: {BASELINE_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
