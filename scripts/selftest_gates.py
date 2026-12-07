"""Gate-level selftests for the pass rule, de-noise filters and the drift guard.

Runs fully offline on synthetic fixtures and an isolated temporary baseline
copy, so it is safe to wire into CI. Exit code 0 means every gate behaves as
specified; any assertion failure fails the workflow run.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(__file__))

import drift_guard
import double_bottom_report
import email_report
from double_bottom_report import (
    failure_cost_row,
    failure_cost_summary,
)
from backtest_50sma import WINDOW, crossings, qualifies, sma_series
from drift_guard import (
    completed_months,
    drift_alarms,
    merged_with_seal,
    new_bars,
    seal_series,
    verify_ref,
)
from sma_common import (
    DENOISE_MIN_BARS_BELOW,
    DENOISE_MIN_BARS_BELOW_DAILY,
    DENOISE_MIN_GAP,
    DENOISE_MIN_SPAN_DAYS,
    build_monthly_series,
    month_end_map,
    monthly_sma20_completed,
    monthly_sma_completed,
    monthly_sma_completed_window,
    rising_check,
    rule_gate,
    smtp_send_with_retry,
    sma_series as shared_sma_series,
)


def test_rule_gate() -> None:
    assert rule_gate(110.0, 100.0, 90.0, 120.0) == ([], [], False)
    below20 = rule_gate(110.0, 100.0, 90.0, 105.0)
    assert below20[0] == ["price below 20m SMA"] and not below20[2]
    below50 = rule_gate(110.0, 100.0, 90.0, 95.0)
    assert "price below 50m SMA" in below50[0]
    below200 = rule_gate(110.0, 100.0, 90.0, 85.0)
    assert "price below 200m SMA" in below200[0]
    caveat = rule_gate(110.0, 100.0, None, 120.0)
    assert caveat[2] and "price below" not in caveat[0]
    disorder = rule_gate(90.0, 100.0, 95.0, 120.0)
    assert not disorder[2], disorder
    assert "20m SMA below 50m SMA" in disorder[0] and "20m SMA below 200m SMA" in disorder[0], disorder
    assert disorder[1] == [], "ordering violations are failures, not warnings"
    clean_stack = rule_gate(120.0, 100.0, 95.0, 130.0)
    assert clean_stack == ([], [], False), clean_stack
    not_green = rule_gate(110.0, 100.0, 90.0, 120.0, False, "last 2 monthly bars not both green")
    assert any("green" in f for f in not_green[0])
    insufficient = rule_gate(None, None, None, 100.0)
    assert insufficient[0] == ["insufficient history (< 21 monthly bars)"]
    insufficient50 = rule_gate(110.0, None, None, 120.0)
    assert any("50m SMA" in f for f in insufficient50[0]) and insufficient50[2]


def test_rising_check() -> None:
    utc_today = datetime.now(timezone.utc).date()
    green = [
        (utc_today - timedelta(days=30 * (60 - i)), 40.0 + i)
        for i in range(60)
    ] + [(utc_today, 101.0)]
    rising2, note = rising_check(green)
    assert rising2 is True, note
    red = green[:-3] + [
        (utc_today - timedelta(days=60), 102.0),
        (utc_today - timedelta(days=30), 101.0),
        (utc_today, 101.5),
    ]
    rising2_red, _ = rising_check(red)
    assert rising2_red is False
    short = [(utc_today - timedelta(days=30), 40.0), (utc_today, 41.0)]
    rising2_short, note_short = rising_check(short)
    assert rising2_short is None and "insufficient" in note_short


def test_rising_changes() -> None:
    from sma_common import rising_changes

    utc_today = datetime.now(timezone.utc).date()
    series = [
        (utc_today - timedelta(days=30 * (4 - i)), 40.0 + 10.0 * i)
        for i in range(4)
    ] + [(utc_today, 100.0)]
    comp = completed_months(series)
    cc = [c for _, c in comp]
    expected = ((cc[-2] - cc[-3]) / cc[-3], (cc[-1] - cc[-2]) / cc[-2])
    changes = rising_changes(series)
    assert changes == expected, (changes, expected)
    assert rising_changes([(utc_today - timedelta(days=30), 1.0), (utc_today, 1.1)]) is None


def test_sma_conventions() -> None:
    assert monthly_sma_completed_window([float(i) for i in range(60)], 50) == 33.5
    assert monthly_sma_completed([float(i) for i in range(60)]) == 33.5
    assert monthly_sma20_completed([float(i) for i in range(60)]) == 48.5
    assert monthly_sma_completed([1.0] * 50) is None
    assert monthly_sma_completed_window([1.0] * 200, 200) is None
    assert monthly_sma20_completed([1.0] * 20) is None
    daily = [(date(2024, 1, 1) + timedelta(days=i), 10.0 + i) for i in range(70)]
    assert sma_series([float(i) for i in range(60)]) == shared_sma_series([float(i) for i in range(60)])
    month_ends = month_end_map(daily)
    assert len(month_ends) == 3
    assert month_ends[(2024, 1)][0] == date(2024, 1, 31)
    expected_daily_dates = sorted(d for d, _ in month_ends.values())
    monthly = [(date(2023, m, 28), float(m)) for m in range(1, 13)]
    series, autopsy = build_monthly_series(daily, monthly)
    assert [d for d, _ in series if d.year == 2023] == [d for d, _ in monthly]
    assert [d for d, _ in series if d.year == 2024] == expected_daily_dates
    assert autopsy == []
    dup = monthly + [(date(2023, 12, 29), 13.0)]
    _, autopsy_dup = build_monthly_series(daily, dup)
    assert any("extra bar" in line for line in autopsy_dup)


def test_completed_months() -> None:
    utc_today = datetime.now(timezone.utc).date()
    first_of_month = utc_today.replace(day=1)
    series = [
        (first_of_month - timedelta(days=60), 10.0),
        (first_of_month - timedelta(days=30), 11.0),
        (utc_today, 12.0),
    ]
    comp = completed_months(series)
    assert all(d < first_of_month for d, _ in comp)
    assert len(comp) == 2


def test_crossings_and_denoise() -> None:
    dates = [date(2024, 1, 1) + timedelta(days=i) for i in range(70)]
    closes = [100.0] * 58 + [95.0, 94.0, 93.0, 92.0, 91.0, 90.0]
    events = crossings(dates, closes, date(2018, 1, 1), last_index=len(closes) - 1)
    assert len(events) == 1
    event = events[0]
    bars_elapsed = event["below_days"] or 0
    assert qualifies(event, bars_elapsed, event["span_days"]) is True

    wiggle = [100.0] * 68 + [99.9, 100.1]
    wiggle_events = crossings(dates, wiggle, date(2018, 1, 1), last_index=len(dates) - 1)
    assert all(
        not qualifies(e, e["below_days"], e.get("span_days")) for e in wiggle_events
    ), "one-bar wiggles must never qualify"

    shallow_daily = [100.0] * 66 + [99.9, 99.8, 99.7, 99.6]
    events_daily = crossings(dates, shallow_daily, date(2018, 1, 1), last_index=len(dates) - 1)
    assert len(events_daily) == 1
    span_days = (dates[-1] - events_daily[0]["date"]).days
    assert not qualifies(events_daily[0], 4, span_days), "4 bars over a 3-day span is noise"

    assert DENOISE_MIN_BARS_BELOW == 2 and DENOISE_MIN_BARS_BELOW_DAILY == 4
    assert DENOISE_MIN_GAP == 0.01 and DENOISE_MIN_SPAN_DAYS == 4
    assert WINDOW == 50


def test_denoise_boundaries() -> None:
    """Exact boundary semantics of the de-noise filters (no off-by-one drift)."""
    deep = {"close": 99.0, "sma": 100.0}
    assert (deep["close"] - deep["sma"]) / deep["sma"] == -DENOISE_MIN_GAP
    assert qualifies(deep, 1, 60, monthly=True) is True, "gap exactly -1% with span exactly 60d is verified"
    assert qualifies(deep, 1, 59, monthly=True) is False, "span 59d is noise on the monthly tier"
    shallow_span_ok = {"close": 99.99, "sma": 100.0}
    assert qualifies(shallow_span_ok, 2, 60, monthly=True) is True, "2+ bars leg with span exactly 60d"
    assert qualifies(shallow_span_ok, 1, 60, monthly=True) is False, "1 bar, shallow gap, is noise"
    daily_edge = {"close": 99.0, "sma": 100.0}
    assert qualifies(daily_edge, 4, 4) is True, "daily tier: 4 bars and 4-day span is the alert boundary"
    assert qualifies(daily_edge, 3, 30) is False, "3 bars is noise on the daily tier"
    assert qualifies(daily_edge, 4, 3) is False, "3-day span is noise on the daily tier"


def test_close_equal_sma_not_below() -> None:
    """A close exactly AT the SMA is a recovery, not a continuation below."""
    dates = [date(2024, 1, 1) + timedelta(days=i) for i in range(5)]
    closes = [100.0, 100.0, 95.0, 95.0, 100.0]
    events = crossings(dates, closes, date(2018, 1, 1), last_index=len(closes) - 1, window=2)
    assert len(events) == 1, events
    event = events[0]
    assert event["date"] == dates[2], "crossing starts on the first close below"
    assert event["exit_date"] == dates[3], "close == SMA exits the episode on the equal bar"
    assert event["exit_close"] == event["exit_sma"]


def test_merged_with_seal() -> None:
    """Sealed history wins; live fills only unknown bars; monthly collapse dedupes."""
    sealed = {"2016-11-01": 50.58, "2016-11-30": 50.58, "2016-12-30": 51.71}
    fresh = [
        (date(2016, 11, 1), 50.58),
        (date(2016, 12, 30), 51.71),
        (date(2017, 1, 31), 55.0),
    ]
    merged = merged_with_seal(sealed, fresh, monthly=True)
    assert merged == [
        (date(2016, 11, 30), 50.58),
        (date(2016, 12, 30), 51.71),
        (date(2017, 1, 31), 55.0),
    ], "one bar per month, sealed wins, latest sealed date represents the month"
    merged_dates = merged_with_seal(sealed, fresh)
    assert [d for d, _ in merged_dates] == [
        date(2016, 11, 1),
        date(2016, 11, 30),
        date(2016, 12, 30),
        date(2017, 1, 31),
    ], "date-keyed mode keeps every sealed bar (daily kind)"
    tampered_fresh = [(date(2016, 12, 30), 99.0), (date(2017, 1, 31), 55.0)]
    guarded = merged_with_seal(sealed, tampered_fresh, monthly=True)
    assert guarded[1] == (date(2016, 12, 30), 51.71), "a drifted live bar must not enter the computation"
    assert merged_with_seal({}, fresh) == fresh, "no seal yet: live series used as-is"


def test_drift_alarms() -> None:
    ticker = "TEST"
    series = [(date(2024, 1, 31), 100.0), (date(2024, 2, 29), 101.0)]
    sealed = {"2024-01-31": 100.0, "2024-02-29": 101.0}
    assert drift_alarms(ticker, series, sealed) == []
    tampered = [(date(2024, 1, 31), 105.0), (date(2024, 2, 29), 101.0)]
    alarms = drift_alarms(ticker, tampered, sealed)
    assert len(alarms) == 1 and "DRIFT" in alarms[0]
    missing = [(date(2024, 1, 31), 100.0)]
    alarms_missing = drift_alarms(ticker, missing, sealed)
    assert len(alarms_missing) == 1 and "missing" in alarms_missing[0]
    assert drift_alarms(ticker, missing, sealed, flag_missing=False) == []
    assert drift_alarms(ticker, series, {}) == []
    edge = drift_alarms(
        ticker,
        [(date(2024, 2, 29), 101.0)],
        sealed,
        window_start=date(2024, 2, 1),
    )
    assert edge == [], "sealed bars older than the fetch window must be skipped"
    in_window = drift_alarms(
        ticker,
        [(date(2024, 2, 29), 101.0)],
        sealed,
        window_start=date(2024, 1, 1),
    )
    assert len(in_window) == 1 and "missing" in in_window[0]
    tiny = [(date(2024, 1, 31), 100.0004)]
    assert drift_alarms(ticker, tiny, {"2024-01-31": 100.0}) == []
    assert new_bars(series, sealed) == []
    assert new_bars(series + [(date(2024, 3, 28), 102.0)], sealed) == [(date(2024, 3, 28), 102.0)]
    # Yahoo stamp reshuffle (autopsied: TXN 2026-12): November's monthly close
    # reappearing at an older stamp while its own stamp vanishes is NOT drift.
    notes: list[str] = []
    reshuffled = [(date(2024, 1, 31), 101.0)]  # Feb's value now sits at Jan's stamp
    assert drift_alarms(ticker, reshuffled, sealed, notes=notes) == [], (
        "an exact value relocation must not raise a DRIFT alarm"
    )
    assert len(notes) == 2 and all("reshuffle" in n for n in notes), (
        "both the moved-value stamp and the vanished stamp must be noted"
    )
    # Genuine value change (no relocation anywhere) stays fatal.
    notes2: list[str] = []
    alarms_changed = drift_alarms(ticker, [(date(2024, 1, 31), 105.0), (date(2024, 2, 29), 101.0)], sealed, notes=notes2)
    assert len(alarms_changed) == 1 and "DRIFT" in alarms_changed[0] and not notes2
    # Missing sealed bar whose value relocated -> note, not coverage loss
    # (isolated: only the relocated bar is sealed, so no unrelated bar alarms).
    notes3: list[str] = []
    moved = [(date(2024, 3, 28), 101.0)]  # Feb's value at a brand-new stamp
    assert drift_alarms(ticker, moved, {"2024-02-29": 101.0}, notes=notes3) == []
    assert len(notes3) == 1 and "reappeared" in notes3[0]


def test_verify_ref() -> None:
    event_date = date(2024, 1, 31)
    assert " OK" in verify_ref(event_date, 100.04, {event_date: 100.0}, {})
    assert "MISMATCH" in verify_ref(event_date, 101.0, {event_date: 100.0}, {})
    assert "sealed" in verify_ref(event_date, 100.04, {}, {"2024-01-31": 100.0})
    assert verify_ref(event_date, 100.0, {}, {}) == "no cross-source bar"
    assert " OK" in verify_ref(event_date, 100.04, {event_date: 100.0}, {"2024-01-31": 99.0})


def test_seal_series_append_only() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        original = drift_guard.BASELINE_PATH
        drift_guard.BASELINE_PATH = Path(tmp) / "data" / "baseline.json"
        try:
            series = [(date(2024, 1, 31), 100.0), (date(2024, 2, 29), 101.0)]
            assert seal_series("month_end", "TEST", series) == []
            with open(drift_guard.BASELINE_PATH) as handle:
                payload = json.load(handle)
            assert payload["series"]["month_end"]["TEST"]["2024-01-31"] == 100.0
            assert seal_series("month_end", "TEST", series) == []
            conflict = [(date(2024, 1, 31), 105.0), (date(2024, 2, 29), 101.0)]
            notes = seal_series("month_end", "TEST", conflict)
            assert len(notes) == 1 and "refused" in notes[0]
            with open(drift_guard.BASELINE_PATH) as handle:
                payload = json.load(handle)
            assert payload["series"]["month_end"]["TEST"]["2024-01-31"] == 100.0
            assert "reseals" not in payload["meta"]
            notes = seal_series("month_end", "TEST", conflict, reseal=True)
            assert len(notes) == 1 and "resealed" in notes[0]
            with open(drift_guard.BASELINE_PATH) as handle:
                payload = json.load(handle)
            assert payload["series"]["month_end"]["TEST"]["2024-01-31"] == 105.0
            assert len(payload["meta"]["reseals"]) == 1
            added = [(date(2024, 3, 28), 102.0)]
            assert seal_series("month_end", "TEST", added) == []
            with open(drift_guard.BASELINE_PATH) as handle:
                payload = json.load(handle)
            assert payload["series"]["month_end"]["TEST"]["2024-03-28"] == 102.0
            assert payload["series"]["month_end"]["TEST"]["2024-01-31"] == 105.0
        finally:
            drift_guard.BASELINE_PATH = original


def test_weekly_series() -> None:
    from sma_common import build_weekly_series, completed_weeks, week_end_map

    daily = [
        (date(2026, 11, 23), 100.0),
        (date(2026, 11, 24), 101.0),
        (date(2026, 11, 27), 105.0),
        (date(2026, 11, 30), 106.0),
    ]
    we = week_end_map(daily)
    assert len(we) == 2
    assert we[(2026, 48)] == (date(2026, 11, 27), 105.0)
    assert we[(2026, 49)] == (date(2026, 11, 30), 106.0)
    yahoo_weekly = [
        (date(2026, 11, 23), 105.0),
        (date(2026, 11, 30), 106.0),
        (date(2026, 11, 23), 999.0),
    ]
    series, autopsy = build_weekly_series(daily, yahoo_weekly)
    assert series == [(date(2026, 11, 27), 105.0), (date(2026, 11, 30), 106.0)]
    assert any("extra bar" in a for a in autopsy)
    drifted, autopsy2 = build_weekly_series(
        daily, [(date(2026, 11, 23), 200.0), (date(2026, 11, 30), 106.0)]
    )
    assert any("deviate >" in a for a in autopsy2)

    utc_today = datetime.now(timezone.utc).date()
    prev_week = utc_today - timedelta(days=7)
    comp = completed_weeks([(prev_week, 100.0), (utc_today, 101.0)])
    assert comp == [(prev_week, 100.0)]


def test_weekly_crossings_denoise() -> None:
    dates = [date(2018, 1, 5) + timedelta(weeks=i) for i in range(224)]
    closes = [100.0] * 206 + [
        99.8, 101.0, 95.0, 95.0, 95.0, 95.0, 95.0, 95.0, 95.0, 95.0,
        95.0, 95.0, 101.0, 101.0, 101.0, 101.0, 101.0, 101.0,
    ]
    events = crossings(
        dates, closes, date(2018, 1, 5), last_index=len(closes) - 1, window=200
    )
    assert len(events) == 2, events
    shallow, deep = events
    assert shallow["below_days"] == 1
    assert qualifies(shallow, 1, monthly=True) is False
    assert deep["below_days"] == 10
    assert (deep["close"] - deep["sma"]) / deep["sma"] <= -0.01
    assert deep["span_days"] >= 60
    assert qualifies(deep, deep["below_days"], deep.get("span_days"), monthly=True) is True
    short_deep = dict(deep)
    short_deep["span_days"] = 7
    assert (
        qualifies(short_deep, 1, 7, monthly=True) is False
    ), "deep episode with span < 60 days must be noise"


def _weekdays(start: date, end: date) -> list[date]:
    days = []
    d = start
    while d <= end:
        if d.weekday() < 5:
            days.append(d)
        d += timedelta(days=1)
    return days


def test_double_bottom_detector():
    """Synthetic fixtures for the v5 rule set (F1-F5), above-SMA orientation."""
    days = _weekdays(date(2015, 1, 1), date(2026, 6, 30))
    idx = {d: i for i, d in enumerate(days)}

    def daily_from(path: list[tuple[int, float]]) -> list[tuple[date, float]]:
        """piecewise (day_index, close) anchor path, linearly interpolated."""
        anchors = sorted(path)
        out = []
        for i, d in enumerate(days):
            lo = max(a for a, _ in anchors if a <= i)
            hi = min(a for a, _ in anchors if a >= i)
            clo = dict(anchors)[lo]
            chi = dict(anchors)[hi]
            c = clo if hi == lo else clo + (chi - clo) * (i - lo) / (hi - lo)
            out.append((d, c))
        return out

    def base_path(t1: float, peak: float, retest: float, tail: float) -> list:
        """Flat 100 (SMA ~100) -> run-up 140 -> trough at t1 (still ABOVE the
        SMA) -> bounce to peak -> retest -> tail.  Every scenario reuses it."""
        return [
            (0, 100.0),
            (idx[date(2024, 6, 3)], 100.0),
            (idx[date(2025, 1, 2)], 140.0),
            (idx[date(2025, 2, 3)], t1),
            (idx[date(2025, 2, 10)], t1),
            (idx[date(2025, 3, 14)], peak),
            (idx[date(2025, 4, 15)], retest),
            (idx[date(2025, 4, 22)], retest),
            (idx[date(2025, 6, 30)], tail),
            (len(days) - 1, tail),
        ]

    # --- scenario 1: full pass.  T1 117 (above the ~100 SMA, -16.4% off the
    # 140 lookback high), bounce 137 (+17%), retest 119 (<= 1.03*117),
    # rally 132 (+11% off T2).
    daily = daily_from(base_path(117.0, 137.0, 119.0, 132.0))
    r = double_bottom_report.detect(daily, [])
    assert r["valid"], "synthetic daily coverage must make the window valid"
    assert len(r["passes"]) == 1, r["nears"]
    p = r["passes"][0]
    assert p["t1_close"] == 117.0 and p["t2_close"] == 119.0, p
    assert p["rally"] >= 0.10
    for key in ("kind", "valid", "passes", "nears", "pts"):
        assert key in r, key

    # --- scenario 2: lower-low break (F5).  Same shape but the retest sinks
    # to 112 (< 0.97 * 117 = 113.49).
    daily = daily_from(base_path(117.0, 137.0, 119.0, 132.0)[:6]
                       + [(idx[date(2025, 4, 29)], 112.0)]
                       + base_path(117.0, 137.0, 119.0, 132.0)[7:])
    r = double_bottom_report.detect(daily, [])
    assert not r["passes"]
    assert any("BROKE below T1" in m["why"] for m in r["nears"]), r["nears"]

    # --- scenario 2b (F6 quality gate): the retest sinks MORE than 5% below
    # T1 (105 = -10.3% vs 117, below the 0.95 floor) and never confirms.
    # The row must be labeled F6 (not plain BROKE), carry the F5-later flag
    # and the would-have-confirmed counterfactual.
    daily = daily_from(base_path(117.0, 137.0, 119.0, 132.0)[:6]
                       + [(idx[date(2025, 4, 29)], 105.0)]
                       + base_path(117.0, 137.0, 119.0, 132.0)[7:])
    r = double_bottom_report.detect(daily, [])
    assert not r["passes"]
    f6m = [m for m in r["nears"] if m.get("f6")]
    assert len(f6m) == 1 and "F6 quality gate" in f6m[0]["why"], r["nears"]
    assert f6m[0]["f5_later"] is True, f6m[0]     # 105 < 0.97*117 = 113.49
    assert isinstance(f6m[0]["would_rally"], float), f6m[0]

    # --- scenario 2c (F6 boundary): a T2 sitting exactly AT the 5% floor
    # (111.15 -> use 112.0 = -4.27%, inside the floor) must NOT be gated:
    # it stays a plain F5 BROKE when it breaks, proving F6 only fires past
    # the floor (scenario 2 already exercises the -4.3% path; this asserts
    # the flag is absent there).
    daily = daily_from(base_path(117.0, 137.0, 119.0, 132.0)[:6]
                       + [(idx[date(2025, 4, 29)], 112.0)]
                       + base_path(117.0, 137.0, 119.0, 132.0)[7:])
    r = double_bottom_report.detect(daily, [])
    assert not any(m.get("f6") for m in r["nears"]), r["nears"]
    assert any("BROKE below T1" in m["why"] for m in r["nears"]), r["nears"]

    # --- scenario 3: bounce never reaches +10% (peak 126 = +7.7% off 117).
    daily = daily_from(base_path(117.0, 126.0, 119.5, 128.0))
    r = double_bottom_report.detect(daily, [])
    assert not r["passes"]
    assert len(r["nears"]) == 1 and "bounce" in r["nears"][0]["why"], r["nears"]

    # --- scenario 4 (F4 churn): only zone entries < 15 trading days after T1,
    # then the price runs away - no retest, near-miss with 'never entered'.
    path = base_path(117.0, 138.0, 119.0, 138.0)
    path[5] = (idx[date(2025, 2, 6)], 118.9)   # zone entry at T1+3: churn
    path[6] = (idx[date(2025, 3, 14)], 138.0)  # +18% bounce, never re-enters
    path[7] = (idx[date(2025, 6, 30)], 138.0)
    daily = daily_from(path)
    r = double_bottom_report.detect(daily, [])
    assert not r["passes"]
    assert len(r["nears"]) == 1 and "never entered" in r["nears"][0]["why"], r["nears"]

    # --- scenario 5 (E1/E2 hardening): a T1 with a valid bounce that runs
    # into the FINAL data day.  The candidate must surface as an explicit
    # unresolved near row (never silently dropped), and its 600-day horizon
    # must be flagged as still open at data end.
    path = [
        (0, 100.0),
        (idx[date(2025, 5, 20)], 100.0),
        (idx[date(2026, 5, 20)], 140.0),  # lookback high, price above the SMA
        (idx[date(2026, 6, 8)], 117.0),   # sharp -16.4% drop into the T1 zone
        (idx[date(2026, 6, 12)], 117.0),  # 5-day zone: one deduped candidate
        (len(days) - 1, 132.0),           # +12.8% bounce, peaks on the FINAL day
    ]
    daily = daily_from(path)
    r = double_bottom_report.detect(daily, [])
    assert not r["passes"]
    assert len(r["nears"]) == 1, r["nears"]
    assert "unresolved" in r["nears"][0]["why"], r["nears"]
    assert "horizon still open" in r["nears"][0]["why"], r["nears"]


def test_double_bottom_watch():
    """Live W4/W5 watch: fresh transitions fire on the latest bar, stale
    violations are grandfathered, dead candidates never alert, and the
    watch's verdicts reconcile exactly with the engine's classification
    (W4 <-> F6 row, W5 <-> BROKE row)."""
    import double_bottom_watch

    days = _weekdays(date(2015, 1, 1), date(2026, 6, 30))
    idx = {d: i for i, d in enumerate(days)}

    def daily_from(path: list[tuple[int, float]]) -> list[tuple[date, float]]:
        """piecewise (day_index, close) anchor path, linearly interpolated."""
        anchors = sorted(path)
        amap = dict(anchors)
        out = []
        for i, d in enumerate(days):
            lo = max(a for a, _ in anchors if a <= i)
            hi = min(a for a, _ in anchors if a >= i)
            clo, chi = amap[lo], amap[hi]
            c = clo if hi == lo else clo + (chi - clo) * (i - lo) / (hi - lo)
            out.append((d, c))
        return out

    def base_path(tail_anchors: list[tuple[int, float]], tail: float) -> list:
        """Flat 100 (SMA ~100) -> run-up 140 -> T1 117 -> bounce 137 ->
        retest drift 119 (inside the zone, above both floors) -> flat, then
        the scenario's TRIGGER close lands on the FINAL bar (freshness
        requires the violating close to be the latest completed bar)."""
        return (
            [(0, 100.0), (idx[date(2024, 6, 3)], 100.0),
             (idx[date(2025, 1, 2)], 140.0),
             (idx[date(2025, 2, 3)], 117.0),
             (idx[date(2025, 2, 10)], 117.0),
             (idx[date(2025, 3, 14)], 137.0),
             (idx[date(2025, 4, 15)], 119.0),
             (len(days) - 2, 119.0)]
            + tail_anchors
            + [(len(days) - 1, tail)]
        )

    # --- scenario W4 (fresh): the attempt sinks below the 95% floor
    # (105 = -10.3% vs 117) and the LAST completed bar is the violating bar.
    # The engine must classify the same candidate as an F6 row.
    daily = daily_from(base_path([], 105.0))
    r = double_bottom_report.detect(daily, [])
    f6m = [m for m in r["nears"] if m.get("f6")]
    assert len(f6m) == 1, r["nears"]
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert len(events) == 1, events
    e = events[0]
    assert e["stage"] == "W4", e
    assert e["trigger_date"] == days[-1], e
    assert e["t1"] == f6m[0]["t1"] and e["t1_close"] == 117.0, e
    assert abs(e["vs_t1"] - (105.0 / 117.0 - 1)) < 1e-9, e
    assert e["key"] == f"W4|TEST|{e['t1'].isoformat()}|{days[-1].isoformat()}", e

    # --- scenario W5 (fresh): the low holds the 95% floor (112 = -4.27%)
    # but the close breaks 97% on the LAST bar. The engine must classify
    # the same candidate as a plain BROKE row (no F6 flag).
    daily = daily_from(base_path([], 112.0))
    r = double_bottom_report.detect(daily, [])
    assert not any(m.get("f6") for m in r["nears"]), r["nears"]
    assert any("BROKE below T1" in m["why"] for m in r["nears"]), r["nears"]
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert len(events) == 1 and events[0]["stage"] == "W5", events
    assert events[0]["trigger_date"] == days[-1], events

    # --- W4 precedence: a single bar below BOTH floors must emit exactly
    # one event and it must be W4 (F6 before BROKE, engine order).
    daily = daily_from(base_path([], 100.0))
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert len(events) == 1 and events[0]["stage"] == "W4", events

    # --- stale violation: the floor was lost mid-attempt but the LAST bar
    # recovered above the 1.03 zone -> grandfathered, no alert.
    daily = daily_from(base_path([(idx[date(2025, 5, 15)], 105.0)], 132.0))
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert events == [], events

    # --- dead candidate: bounce never reached +10% (peak 126 = +7.7%)
    # even though the retest broke every floor -> no risk alert.
    path = base_path([], 105.0)
    path[5] = (idx[date(2025, 3, 14)], 126.0)
    daily = daily_from(path)
    r = double_bottom_report.detect(daily, [])
    assert any("bounce" in m["why"] for m in r["nears"]), r["nears"]
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert events == [], events

    # --- boundaries: exactly AT the floors does not fire W4 (>= 95% holds)
    # and exactly AT the break level does not fire W5 (strict lower low).
    daily = daily_from(base_path([], 111.15))
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert len(events) == 1 and events[0]["stage"] == "W5", events  # 111.15 < 113.49 but not < 111.15
    daily = daily_from(base_path([], 113.49))
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    assert events == [], events

    # --- rendering: the detail head carries all 12 dimensions + the key
    daily = daily_from(base_path([], 105.0))
    events = double_bottom_watch.scan({"TEST": double_bottom_report.month_points(daily, [])[0]})
    body = double_bottom_watch.alert_body(events, ["BAD"])
    for field in ("Ticker", "T1 (trough date)", "T1 close", "Peak (bounce)",
                  "Trigger date", "Trigger close", "Trigger vs T1",
                  "50m SMA at T1", "T1 \u2192 trigger days", "Attempt low",
                  "Action", "One-shot key", "WATCH-KEY:"):
        assert field in body, field
    assert "BAD" in body  # degraded tickers are listed, never silent


def test_http_get_json_retry():
    """Transient network failures retry with backoff; permanent 4xx fail fast."""
    import urllib.error

    from sma_common import http_get_json

    class _Resp:
        def __init__(self, data: bytes):
            self._d = data

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return self._d

    sleeps: list[int] = []

    # transient URLError twice, then success
    calls = {"n": 0}

    def flaky(request, timeout=0):
        calls["n"] += 1
        if calls["n"] < 3:
            raise urllib.error.URLError("connection reset")
        return _Resp(b'{"ok": true}')

    out = http_get_json("https://x", attempts=3, sleep=sleeps.append, opener=flaky)
    assert out == {"ok": True}, out
    assert calls["n"] == 3 and sleeps == [2, 4], (calls, sleeps)

    # transient HTTP 503 once, then success
    calls["n"] = 0
    sleeps.clear()

    def flaky_503(request, timeout=0):
        calls["n"] += 1
        if calls["n"] == 1:
            raise urllib.error.HTTPError("u", 503, "service unavailable", {}, None)
        return _Resp(b"[1, 2]")

    assert http_get_json("https://x", attempts=3, sleep=sleeps.append, opener=flaky_503) == [1, 2]
    assert sleeps == [2], sleeps

    # permanent 404 raises immediately - no retry, no sleep
    def perm(request, timeout=0):
        raise urllib.error.HTTPError("u", 404, "not found", {}, None)

    try:
        http_get_json("https://x", attempts=3, sleep=sleeps.append, opener=perm)
        raise AssertionError("404 must raise immediately")
    except urllib.error.HTTPError:
        pass
    assert sleeps == [2], sleeps  # unchanged: no sleep was added

    # exhausted transient failures -> RuntimeError naming the attempts
    def always_down(request, timeout=0):
        raise TimeoutError("timed out")

    try:
        http_get_json("https://x", attempts=3, sleep=lambda _s: None, opener=always_down)
        raise AssertionError("exhaustion must raise")
    except RuntimeError as exc:
        assert "3x in a row" in str(exc), exc


def test_render_edges():
    """Render must survive empty results and never print empty shells (E3)."""

    def blank():
        return {
            "kind": "DAILY", "autopsy": [], "valid": True,
            "passes": [], "nears": [], "pts": [],
        }

    def p(t1: str, t2: str, rally: float = 0.2) -> dict:
        return {
            "t1": date.fromisoformat(t1), "t1_close": 100.0,
            "peak_date": date.fromisoformat(t1), "peak": 110.0,
            "t2": date.fromisoformat(t2), "t2_close": 101.0,
            "t1_t2_days": 30, "sma_at_t2": 90.0, "rally": rally,
        }

    results = {t: blank() for t in double_bottom_report.STOCKS}

    # all-empty: sections with nothing to show must not render shells
    out = double_bottom_report.render(results)
    assert "retest came but broke a rule" not in out, "empty shell rendered"
    assert "No-retest candidates" not in out
    assert "Continuations" not in out
    assert "(0 episode signals)" in out

    # one pass + one cascade link + one no-retest near for the first stock
    first = double_bottom_report.STOCKS[0]
    ev = p("2025-01-02", "2025-03-03")
    link = dict(p("2025-03-03", "2025-04-07"), cascade_of_t2=date(2025, 3, 3))
    near = {
        "t1": date(2024, 5, 1), "t1_close": 50.0,
        "peak_date": date(2024, 5, 10), "peak": 53.0,
        "t2": None, "t2_close": None, "t1_t2_days": None,
        "sma_at_t2": None, "why": "bounce 7% < 10% before any retest",
    }
    results[first]["passes"] = [ev, link]
    results[first]["nears"] = [near]
    out = double_bottom_report.render(results)
    assert "Continuations \u2014 episode chains suppressed (1)" in out, "link missing"
    assert f"{first} | 2025-03-03 | 2025-03-03 @ 100.00" in out, "link row malformed"
    assert "retest came but broke a rule" not in out, "near with t2=None misfiled"
    assert "No-retest candidates" in out, "no-retest summary missing"
    assert "(1 episode signals)" in out  # the cascade was suppressed


def test_collapse_events():
    """Forensic-audit noise removal: N1 same-bottom dedup + N2 cascade chains."""
    from datetime import date as _d

    double_bottom_report = __import__("double_bottom_report")

    def ev(t1: str, t2: str, rally: float = 0.2) -> dict:
        return {
            "t1": _d.fromisoformat(t1), "t2": _d.fromisoformat(t2),
            "t1_close": 100.0, "t2_close": 101.0, "rally": rally,
            "peak_date": _d.fromisoformat(t1), "peak": 110.0,
            "t1_t2_days": 30, "sma_at_t2": 90.0,
        }

    # N1: two T1s resolving into the SAME T2 -> one event, earliest T1 wins
    kept, dups, links = double_bottom_report.collapse_events(
        [ev("2026-02-23", "2026-04-10"), ev("2026-02-05", "2026-04-10")]
    )
    assert len(kept) == 1 and dups == 1 and not links, (kept, dups, links)
    assert kept[0]["t1"] == _d(2026, 2, 5), kept

    # N2: a chain — the T2 of event 1 becomes the T1 of event 2 (within 3d)
    kept, dups, links = double_bottom_report.collapse_events(
        [ev("2021-03-08", "2021-03-30"), ev("2021-03-30", "2021-05-05")]
    )
    assert len(kept) == 1 and dups == 0, (kept, dups)
    assert len(links) == 1 and links[0]["cascade_of_t2"] == _d(2021, 3, 30), links

    # a chain of THREE collapses to one head, two links
    kept, dups, links = double_bottom_report.collapse_events(
        [
            ev("2020-11-02", "2021-03-08"),
            ev("2021-03-08", "2021-03-30"),
            ev("2021-03-30", "2021-05-05"),
        ]
    )
    assert len(kept) == 1 and len(links) == 2, (kept, links)
    assert kept[0]["t1"] == _d(2020, 11, 2)

    # a genuinely fresh bottom (T1 far after the prior T2) is KEPT
    kept, dups, links = double_bottom_report.collapse_events(
        [ev("2021-03-08", "2021-03-30"), ev("2022-01-10", "2022-02-01")]
    )
    assert len(kept) == 2 and not links, (kept, links)

    # nears with t2=None are never cascade-suppressed and pass through N1 intact
    n1 = ev("2025-04-08", "2025-04-08")
    n1["t2"] = None
    n1["why"] = "bounce 7% < 10% before any retest"
    n2 = dict(n1, t1=_d.fromisoformat("2025-05-07"))
    kept, dups, links = double_bottom_report.collapse_events([n1, n2])
    assert len(kept) == 2 and dups == 0 and not links, (kept, dups, links)

    # out-of-order input is handled deterministically (sorted by t1 first)
    kept, dups, links = double_bottom_report.collapse_events(
        [ev("2021-03-30", "2021-05-05"), ev("2021-03-08", "2021-03-30")]
    )
    assert len(kept) == 1 and len(links) == 1, (kept, links)
    assert kept[0]["t1"] == _d(2021, 3, 8)


def test_smtp_send_with_retry():
    """Transient drops retry; credential rejection fails fast with guidance."""
    calls = {"n": 0}

    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError("Connection unexpectedly closed")

    smtp_send_with_retry(flaky, attempts=3, sleep=lambda _s: None)
    assert calls["n"] == 3, "must retry until success"

    calls["n"] = 0

    def always_down():
        calls["n"] += 1
        raise ConnectionError("down")

    try:
        smtp_send_with_retry(always_down, attempts=3, sleep=lambda _s: None)
        raise AssertionError("persistent drop must raise")
    except RuntimeError as exc:
        assert calls["n"] == 3, "all attempts must be used"
        assert "App Password" in str(exc) or "GMAIL_APP_PASSWORD" in str(exc)

    import smtplib as _smtplib

    def bad_password():
        raise _smtplib.SMTPAuthenticationError(535, b"bad credentials")

    try:
        smtp_send_with_retry(bad_password, attempts=3, sleep=lambda _s: None)
        raise AssertionError("credential rejection must raise")
    except RuntimeError as exc:
        assert "REJECTED the credentials" in str(exc)
        assert "apppasswords" in str(exc)


def test_email_skip_empty_secrets():
    """Run 47616046554 regression: the workflow injects GMAIL_* env vars
    unconditionally, so with no secrets configured they exist as EMPTY
    strings. The skip check must use truthiness, not key presence, or the
    script attempts SMTP with empty credentials and fails the run."""
    saved = {k: os.environ.get(k) for k in ("GMAIL_ADDRESS", "GMAIL_APP_PASSWORD")}
    try:
        os.environ["GMAIL_ADDRESS"] = ""
        os.environ["GMAIL_APP_PASSWORD"] = ""
        # Must return 0 via the EMAIL SKIPPED branch — never reach SMTP.
        assert email_report.main() == 0
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def test_failure_cost_forensics():
    """Failure-cost forensics: F5-exit economics must be computed from the
    trigger (first close < 97% of T1 after the peak), the in-zone break low,
    and the eventual low inside the pattern horizon - not re-derived from
    presentation rows."""
    from datetime import date as _d

    def pt(d, c):
        return (d, c, c < 100.0, 100.0, True)

    pts = [
        pt(_d(2024, 1, 2), 100.0),   # T1
        pt(_d(2024, 2, 15), 112.0),  # bounce peak (+12%)
        pt(_d(2024, 3, 1), 99.0),    # retest zone entry, no break yet
        pt(_d(2024, 3, 5), 96.0),    # F5 trigger: first close < 97% of T1
        pt(_d(2024, 3, 20), 91.0),   # break low
        pt(_d(2024, 6, 1), 80.0),    # eventual low inside the horizon
    ]
    event = {
        "t1": _d(2024, 1, 2), "t1_close": 100.0,
        "peak_date": _d(2024, 2, 15), "peak": 112.0,
        "t2": _d(2024, 3, 20), "t2_close": 91.0,
        "t1_t2_days": 48, "sma_at_t2": 100.0,
        "why": "retest BROKE below T1: lower low 91.00 on 2024-03-20",
    }
    row = failure_cost_row(event, pts)
    assert row["trig_date"] == _d(2024, 3, 5)
    assert row["trig_close"] == 96.0
    assert row["break_low"] == 91.0
    assert row["final_low"] == 80.0
    assert row["final_low_date"] == _d(2024, 6, 1)
    summary = failure_cost_summary([row])
    assert summary is not None
    assert summary["n"] == 1
    assert abs(summary["trig_med"] - (-4.0)) < 1e-9   # 96/100 - 1
    assert abs(summary["brk_med"] - (-9.0)) < 1e-9    # 91/100 - 1
    assert abs(summary["extra_med"] - (80 / 96 - 1) * 100) < 1e-9
    assert summary["kept_falling"] == 1 and summary["kept_total"] == 1
    assert summary["hold_med"] == (row["trig_date"] - event["t1"]).days
    # Edge: no trigger close (pathological row) -> summary None, never crash
    empty = failure_cost_summary([])
    assert empty is None
    r2 = dict(row, trig_close=None, trig_date=None)
    assert failure_cost_summary([r2]) is None


def test_sma200x2w():
    """200x2w state report: bucketing, SMA onset, de-noise (depth OR 2+ bars,
    span >= 60d), ongoing episodes, insufficient history, anchor parsing."""
    import sma200x2w_report as m

    def daily(closes, start=date(2009, 12, 1)):
        out = []
        d = start
        for c in closes:
            while d.weekday() >= 5:
                d = d + timedelta(days=1)
            out.append((d, c))
            d = d + timedelta(days=1)
        return out

    # 1. bucketing: 25 daily bars -> 2 buckets of 10 + 5 remainder dropped;
    #    the bar's close is the LAST close in the bucket.
    closes = [float(i) for i in range(1, 26)]
    b = m.to_buckets(daily(closes))
    assert len(b) == 2, len(b)
    assert b[0][1] == 10.0 and b[1][1] == 20.0

    # 2. insufficient history: < 200 buckets -> "not yet defined", no crash
    r = m.evaluate(daily(closes), None)
    assert r["state"] == "not yet defined" and r["buckets"] == 2

    # 3. no-crossing series: flat 100 for 2200 bars -> state above, no episodes
    r = m.evaluate(daily([100.0] * 2200), None)
    assert r["state"] == "above" and r["episodes"] == []

    # 4. de-noise: a shallow 1-bar dip (< -1%, recovered next bar) is discarded
    #    because span < 60 days and n_below < 2.
    flat = [100.0] * 2200
    dip = list(flat)
    dip[2100] = 98.9          # -1.1% for exactly one bucket
    r = m.evaluate(daily(dip), None)
    assert r["state"] == "above" and r["episodes"] == []

    # 5. deep sustained break IS an episode: 100 buckets (~140 days) below at -20%.
    brk = [100.0] * 2200
    for i in range(2100, 2200):
        brk[i] = 80.0
    r = m.evaluate(daily(brk), None)
    assert r["state"] == "below" and len(r["episodes"]) == 1
    ep = r["episodes"][0]
    assert "recovered" not in ep                      # ongoing, always listed
    assert ep["deepest"] <= -0.20 + 1e-9              # 80/100-1 = -0.19999... in float

    # 6. short-span deep dip (< 60 days) is discarded even at -20%:
    #    10 buckets = ~14 calendar days, far below the 60-day rule.
    short = list(flat)
    for i in range(2100, 2110):
        short[i] = 80.0
    r = m.evaluate(daily(short), None)
    assert r["state"] == "above" and r["episodes"] == []

    # 7. anchor parsing: exact committed format + graceful absence.
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        p = m.Path(td) / m.ANCHOR_FILE
        p.write_text("- joint anchor = Fri 2025-08-29 (latest recovery across all 10 ETFs)\n")
        assert m.parse_joint_anchor(m.Path(td)) == date(2025, 8, 29)
        p.write_text("no anchor line here\n")
        assert m.parse_joint_anchor(m.Path(td)) is None
        assert m.parse_joint_anchor(m.Path(td) / "nonexistent") is None

    # 8. render: degraded ticker listed, never guessed; report renders with anchor
    res = {t: {"state": "degraded", "buckets": 0, "episodes": [],
               "error": "TestError: boom"} for t in m.STOCKS[:1]}
    res.update({t: {"state": "not yet defined", "buckets": 10,
                    "episodes": [], "error": None} for t in m.STOCKS[1:]})
    text = m.render(res, date(2025, 8, 29), "2026-12-07 00:00 UTC")
    assert "DEGRADED" in text and "TestError: boom" in text
    assert "line not yet defined" in text
    assert "Joint ETF 50m recovery anchor" in text and "2025-08-29" in text


def main() -> int:
    test_rule_gate()
    test_rising_check()
    test_rising_changes()
    test_sma_conventions()
    test_completed_months()
    test_crossings_and_denoise()
    test_denoise_boundaries()
    test_close_equal_sma_not_below()
    test_merged_with_seal()
    test_weekly_series()
    test_weekly_crossings_denoise()
    test_drift_alarms()
    test_verify_ref()
    test_seal_series_append_only()
    test_double_bottom_detector()
    test_double_bottom_watch()
    test_collapse_events()
    test_failure_cost_forensics()
    test_sma200x2w()
    test_http_get_json_retry()
    test_render_edges()
    test_smtp_send_with_retry()
    test_email_skip_empty_secrets()
    print("selftest_gates: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
