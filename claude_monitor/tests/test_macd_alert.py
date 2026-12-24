"""Edge-case tests for macd_alert (run: python -m pytest claude_monitor/tests -q, from repo root)."""
import sys, os, random
from datetime import date
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import macd_alert as M

def test_independent_matches():
    random.seed(1); xs = [100.0]
    for _ in range(300): xs.append(xs[-1] * (1 + random.gauss(0.005, 0.04)))
    m, s = M.macd(xs); m2, s2 = M.macd_independent(xs)
    for a, b in zip(m[40:], m2[40:]): assert abs(a - b) < 1e-9
    for a, b in zip(s[40:], s2[40:]): assert abs(a - b) < 1e-9

def test_hairline_cross_ignored():
    cl = [100.0] * 5; m = [2.0, 0.95, 2.0, 2.0, 2.0]; s = [1.0, 0.99, 1.0, 1.0, 1.0]   # dip of -0.04 < 0.25 threshold
    st, sells, buys = M.hyst(cl, m, s)
    assert sells == [] and buys == [] and st == 'above'

def test_real_cross_counted_and_needs_macd_above_zero():
    cl = [100.0] * 4
    st, sells, buys = M.hyst(cl, [2, 1, 2, 2], [1, 2, 1, 1])         # 1-2 = -1 <= -0.25 -> sell, then buy
    assert sells == [1] and buys == [2]
    st, sells, buys = M.hyst(cl, [-1, -3, -1, -1], [-2, -2, -2, -2])  # crosses below while MACD < 0 -> no sell
    assert sells == []

def test_monthly_drops_unfinished_month():
    daily = [(date(2026, 11, 27), 1.0), (date(2026, 11, 30), 2.0), (date(2026, 12, 15), 3.0)]
    bars = M.monthly(daily, date(2026, 12, 15))
    assert bars[-1] == (date(2026, 11, 30), 2.0)

def test_monthly_holiday_month_end():
    # month whose last weekday is a holiday: last trading day (Dec 30) must be the bar close
    daily = [(date(2027, 12, 30), 5.0), (date(2028, 1, 3), 6.0)]
    bars = M.monthly(daily, date(2028, 1, 10))
    assert bars[0] == (date(2027, 12, 30), 5.0)

def test_state_label_uses_confirmed_state_not_raw_sign():
    import macd_alert as M
    r = {'state': 'above', 'raw_side': 'below'}
    t = M.state_label(r)
    assert t.startswith('confirmed above') and 'hairline' in t, t
    assert M.state_label({'state': 'below', 'raw_side': 'below'}) == 'confirmed below signal'

def test_live_verdict_applies_threshold():
    import macd_alert as M
    base = {'state': 'above'}
    # 0.25% of 100 = 0.25: -0.20 is a hairline -> no change; -0.30 clears it -> would confirm sell
    assert M.live_verdict({**base, 'live': {'close': 100, 'macd': 5, 'hist': -0.20}}).startswith('no change')
    assert 'CONFIRM SELL' in M.live_verdict({**base, 'live': {'close': 100, 'macd': 5, 'hist': -0.30}})
    assert 'no sell' in M.live_verdict({**base, 'live': {'close': 100, 'macd': -1, 'hist': -0.30}})
    assert 'CONFIRM BUY' in M.live_verdict({'state': 'below', 'live': {'close': 100, 'macd': 1, 'hist': 0.30}})

def test_nyse_calendar():
    import macd_alert as M
    from datetime import date
    assert M.nyse_holidays(2026) == {date(2026,1,1), date(2026,1,19), date(2026,2,16), date(2026,4,3), date(2026,5,25),
                                      date(2026,6,19), date(2026,7,3), date(2026,9,7), date(2026,11,26), date(2026,12,25)}
    assert M.next_trading_day(date(2027,5,28)) == date(2027,6,1)      # Memorial Day 2027-05-31 -> May 28 is month-end
    assert M.next_trading_day(date(2026,12,31)) == date(2027,1,4)     # New Year + weekend
    assert M.trading_days_left(date(2026,12,24)) == 4                 # Dec 28, 29, 30, 31 (Dec 25 is a holiday; 26-27 weekend)
    assert date(2027,12,31) not in M.nyse_holidays(2027)              # Sat Jan 1 2028 not observed on Fri

def test_none_state_handled():
    import macd_alert as M
    assert M.state_label({'state': None}).startswith('no confirmed state')
    assert M.live_verdict({'state': None, 'live': {'close': 100, 'macd': 1, 'hist': -5}}) == 'no confirmed state yet'

def test_solve_flip_is_exact():
    import macd_alert as M
    import math
    cl = [100 * 1.02 ** i * (1 + 0.05 * math.sin(i / 3)) for i in range(120)]   # trending + cycles -> a confirmed state exists
    st = M.hyst(cl[:-1], *M.macd(cl[:-1]))[0]
    f = M.solve_flip(cl, st)[0]
    assert f is not None
    m, s = M.macd(cl[:-1] + [f]); h = m[-1] - s[-1]
    k = M.TH_PCT * f
    assert abs(h + k) < 1e-9 if st == 'above' else abs(h - k) < 1e-9

def test_flip_view_sell_range_and_state_only():
    import macd_alert as M, math
    cl = [100 * 1.02 ** i * (1 + 0.05 * math.sin(i / 3)) for i in range(120)]
    st = M.hyst(cl[:-1], *M.macd(cl[:-1]))[0]
    v = M.flip_view(cl, st, cl[-1], 0.01, 5)
    assert v and v['kind'] in ('SELL', 'BUY', 'STATE') and 0 <= v['odds'] <= 1
    if v['kind'] == 'SELL' and v['lo']:
        m, _ = M.macd(cl[:-1] + [v['lo']]); assert abs(m[-1]) < 1e-9          # lo is exactly where MACD = 0

def test_month_end_holiday_and_weekend_runs():
    import macd_alert as M
    from datetime import date, timedelta
    def bars_on(today, upto):
        d = date(2027, 3, 1); daily = []
        while d <= upto:
            if M.is_trading_day(d): daily.append((d, 100.0))
            d += timedelta(days=1)
        return M.monthly(daily, today)
    # Mon 2027-05-31 (holiday) run with data to Fri May 28: May is finished -> shown (audit fix: table not stale)
    b = bars_on(date(2027, 5, 31), date(2027, 5, 28))
    assert b[-1][0] == date(2027, 5, 28)
    # ...but NOT 'new' (cur_ok needs bar dated today) -> no duplicate of the May 28 alert
    assert b[-1][0] != date(2027, 5, 31)
    # stale feed: run Fri May 28 with data only to Wed May 26 -> May not finished
    b2 = bars_on(date(2027, 5, 28), date(2027, 5, 26))
    assert b2[-1][0].month == 4

def test_catchup_window_first_three_trading_days_only():
    import macd_alert as M
    from datetime import date
    nov = date(2026, 11, 30)
    assert M.in_catchup_window(nov, date(2026, 12, 1)) and M.in_catchup_window(nov, date(2026, 12, 3))
    assert not M.in_catchup_window(nov, date(2026, 12, 4))          # 4th trading day
    dec = date(2026, 12, 31)                                         # Jan 1 2027 holiday, Jan 2-3 weekend
    assert not M.in_catchup_window(dec, date(2027, 1, 1))
    assert M.in_catchup_window(dec, date(2027, 1, 4)) and M.in_catchup_window(dec, date(2027, 1, 6))
    assert not M.in_catchup_window(dec, date(2027, 1, 7))
    assert not M.in_catchup_window(nov, date(2027, 1, 4))           # not the following month

def test_period_complete_engine_rule():
    from nyse_cal import period_complete
    from datetime import date
    mon = lambda last: (lambda x: (x.year, x.month) == (last.year, last.month))
    assert period_complete(date(2026, 12, 31), mon(date(2026, 12, 31)), date(2026, 12, 31))
    assert not period_complete(date(2026, 12, 29), mon(date(2026, 12, 29)), date(2027, 1, 2))   # stale across boundary
    wk = lambda last: (lambda x: x.isocalendar()[:2] == last.isocalendar()[:2])
    assert period_complete(date(2027, 3, 25), wk(date(2027, 3, 25)), date(2027, 3, 25))          # Good Friday week ends Thu
    assert period_complete(date(2026, 12, 24), wk(date(2026, 12, 24)), date(2026, 12, 24))       # Dec 25 holiday
    assert not period_complete(date(2026, 12, 23), wk(date(2026, 12, 23)), date(2026, 12, 26))   # stale mid-week
