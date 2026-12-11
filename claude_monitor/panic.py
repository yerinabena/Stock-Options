"""PANIC alert (info only, owner 2026-12-11): fires when the simulated Fear & Greed (fng.py) closes below 10.
At most once per panic: no new panic alert within 60 days of the last close below 10 that was alerted.
Backtest 2010-2026 (buy SPY the day after the first close below 10, 9 alerts): 9 of 9 higher after 12 months,
median about +9%, but drawdowns after the alert reached -15% (2018) and -25% (2020). Roughly in line with
holding SPY in a typical year; not proof of an edge. Called from prealert.py (Mon-Thu) and instant.py (Fri, month-end)."""
from datetime import date, timedelta
import alertlog

THRESHOLD, GAP_DAYS = 10, 60


def check(today):
    """Returns the alert HTML if a NEW panic alert fires today, else None. Never raises."""
    try:
        import fng
        d, sc, band, em, vix = fng.latest()
    except Exception:
        return None
    if sc >= THRESHOLD:
        return None
    last = [e for e in alertlog.load() if e['kind'] == 'panic']
    if last and (date.fromisoformat(str(d)) - date.fromisoformat(max(e['ref_date'] for e in last))).days <= GAP_DAYS:
        # still the same panic: extend it silently so a long panic never re-alerts
        alertlog.append([dict(kind='panic_continues', ticker='MARKET', ref_date=str(d), fng=sc, vix=vix)], today)
        return None
    alertlog.append([dict(kind='panic', ticker='MARKET', ref_date=str(d), fng=sc, vix=vix)], today)
    v = f"{vix:.1f}" if vix else 'n/a'
    return (f"<h2>😱 Panic alert — simulated Fear &amp; Greed {sc:.0f}/100 (below 10) — {d}</h2>"
            f"<p>VIX {v}. The market is in extreme fear by our measure.</p>"
            "<p><b>What history shows (2010–2026, 9 alerts):</b> buying the S&amp;P 500 (SPY) the day after the first close below 10 "
            "was higher 12 months later 9 of 9 times, median about +9%. This is roughly what holding SPY returns in a typical year, "
            "so it is not proof of an edge. The first day below 10 is usually <b>not</b> the bottom: prices fell a further 15% after the "
            "Oct 2018 alert and 25% after the Feb 2020 alert before recovering. Our stock recovery signals tend to confirm 3–6 months "
            "after a panic low. <b>Longer check (VIX spike proxy, 2007–2025, 18 events):</b> the S&amp;P 500 was higher 12 months later only 12 of 18 times, median +11%, vs 82% / +12% for buying on a random day; in 2007–2008 the same kind of signal was followed by losses 6 of 7 times (worst −43%). A panic reading alone is not a buy signal.</p>"
            "<p>Simulated index: our own rebuild of CNN's 7-signal Fear &amp; Greed from free data (3 signals are stand-ins), not CNN's "
            "number. One alert per panic (no repeat within 60 days). Information only, not investment advice.</p>")
