"""NYSE trading calendar (rule-based full-day holidays). Shared by macd_alert and engine (one source of truth)."""
from datetime import date, timedelta

def _nth_wd(y, mth, wd, n):            # n-th weekday (0=Mon) of a month; n=-1 -> last
    if n > 0:
        d = date(y, mth, 1); d += timedelta(days=(wd - d.weekday()) % 7); return d + timedelta(weeks=n - 1)
    d = date(y + (mth == 12), mth % 12 + 1, 1) - timedelta(days=1); return d - timedelta(days=(d.weekday() - wd) % 7)
def _observed(d): return d - timedelta(days=1) if d.weekday() == 5 else d + timedelta(days=1) if d.weekday() == 6 else d
def _easter(y):
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    mo, dy = divmod(h + l - 7 * m + 114, 31); return date(y, mo, dy + 1)
def nyse_holidays(y):
    """NYSE full-day holidays (rule-based; one-off closures such as national days of mourning are not included)."""
    h = {_nth_wd(y, 1, 0, 3), _nth_wd(y, 2, 0, 3), _easter(y) - timedelta(days=2), _nth_wd(y, 5, 0, -1), _observed(date(y, 7, 4)),
         _nth_wd(y, 9, 0, 1), _nth_wd(y, 11, 3, 4), _observed(date(y, 12, 25))}
    if date(y, 1, 1).weekday() != 5: h.add(_observed(date(y, 1, 1)))    # Sat Jan 1 is not observed on Fri Dec 31
    if y >= 2022: h.add(_observed(date(y, 6, 19)))
    return h
def is_trading_day(d): return d.weekday() < 5 and d not in nyse_holidays(d.year)
def next_trading_day(d):
    d += timedelta(days=1)
    while not is_trading_day(d): d += timedelta(days=1)
    return d
def trading_days_left(d):
    """Trading days after d in d's month."""
    n, x = 0, next_trading_day(d)
    while x.month == d.month: n += 1; x = next_trading_day(x)
    return n

def trading_days_left_in(now, same_period):
    """Trading days strictly after `now` that are in the same period (same_period(x) True)."""
    n, x = 0, next_trading_day(now)
    while same_period(x): n += 1; x = next_trading_day(x)
    return n

def last_trading_day_on_or_before(d):
    while not is_trading_day(d): d -= timedelta(days=1)
    return d

def period_complete(last_bar, same_period, now):
    """A period is complete when the latest bar is the period's last NYSE trading day and that close is final
    (runs happen after the 4 pm ET close, so a bar dated `now` is final). A stale feed (latest bar earlier than
    the period's last trading day) is NOT complete."""
    return now >= last_bar and not same_period(next_trading_day(last_bar))
