"""Reverse-engineer the 'touch and bounce' at the 20-month SMA (the red marks on the owner's charts)."""
import json, time, urllib.request, statistics, pickle, os
from datetime import datetime, timedelta, timezone, date
E0 = datetime(1970, 1, 1, tzinfo=timezone.utc)
ETFS = ['SPY', 'VOO', 'QQQ', 'VTI', 'RSP', 'XLK', 'SOXX', 'ACWI', 'XLI', 'XLV', 'XLP', 'SPYM']
CACHE = 'ohlc_cache.pkl'
def ohlc(t):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=0&period2={int(time.time())}&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))['chart']['result'][0]
    q = r['indicators']['quote'][0]
    return [((E0 + timedelta(seconds=s)).date(), lo, c) for s, lo, c in zip(r['timestamp'], q['low'], q['close']) if c and lo]
data = pickle.load(open(CACHE, 'rb')) if os.path.exists(CACHE) else {}
for t in ETFS:
    if t not in data: data[t] = ohlc(t)
pickle.dump(data, open(CACHE, 'wb'))
def months(d):
    M = {}
    for dd, lo, c in d:
        k = (dd.year, dd.month)
        if k not in M: M[k] = [dd, lo, c]
        else: M[k][0] = dd; M[k][1] = min(M[k][1], lo); M[k][2] = c
    return [tuple(M[k]) for k in sorted(M)]
def fwd(d, d0, days):
    p0 = next(c for dd, lo, c in d if dd >= d0)
    t1 = d0 + timedelta(days=days)
    if t1 > d[-1][0]: return None
    return next(c for dd, lo, c in d if dd >= t1) / p0 - 1
events = {'touch': [], 'close_cross_recovery': [], 'random': []}
for t in ETFS:
    d = data[t]; M = months(d); cl = [c for _, _, c in M]
    for i in range(23, len(M) - 1):
        dt, lo, c = M[i]
        if dt < date(2003, 1, 1): continue
        sma = sum(cl[i-19:i+1]) / 20; sma_prev3 = sum(cl[i-22:i-2]) / 20
        events['random'].append((t, dt, fwd(d, dt, 182), fwd(d, dt, 365)))
        # TOUCH: in an uptrend (SMA rising vs 3 months ago, prior close above SMA), the month's LOW reached within 1% of
        # (or pierced) the SMA, but the month CLOSED at or above the SMA.
        prev_above = cl[i-1] >= sum(cl[i-20:i]) / 20
        if sma > sma_prev3 and prev_above and lo <= sma * 1.01 and c >= sma:
            events['touch'].append((t, dt, fwd(d, dt, 182), fwd(d, dt, 365), lo / sma - 1))
    # close-based recoveries (current monitor logic, BEST 2 closes) for comparison
    j = 20
    while j < len(M) - 1:
        s = lambda k: sum(cl[k-19:k+1]) / 20
        if cl[j-1] >= s(j-1) and cl[j] < s(j):
            k = j
            while k < len(M) and cl[k] < s(k): k += 1
            r = k
            while r + 1 < len(M) and not (cl[r] >= s(r) and cl[r+1] >= s(r+1)): r += 1
            if r + 1 < len(M) and M[j][0] >= date(2003, 1, 1):
                events['close_cross_recovery'].append((t, M[r+1][0], fwd(d, M[r+1][0], 182), fwd(d, M[r+1][0], 365), (M[r+1][0] - M[j][0]).days))
            j = r + 2
        else: j += 1
def show(name, E):
    for h, idx in (('6m', 2), ('12m', 3)):
        v = [e[idx] for e in E if e[idx] is not None]
        print(f"  {name:28} {h}: n={len(v):>3} | higher {sum(x>0 for x in v)/len(v):.0%} | median {statistics.median(v):+.1%} | worst {min(v):+.1%}")
print("12 ETFs, 2003-2026, monthly. Signal date = month-end close.")
show('TOUCH & BOUNCE (red marks)', events['touch']); show('Close-cross recovery (now)', events['close_cross_recovery']); show('Random month-end', events['random'])
print("\nTOUCH events for SPY / QQQ / VOO (compare with your red marks):")
for t in ('SPY', 'QQQ', 'VOO'):
    print(f"  {t}: " + ', '.join(f"{e[1]:%Y-%m}({e[4]:+.1%})" for e in events['touch'] if e[0] == t))
print("\nClose-cross recoveries SPY/QQQ (what the monitor alerts on), with months from crossing to alert:")
for t in ('SPY', 'QQQ'):
    print(f"  {t}: " + ', '.join(f"{e[1]:%Y-%m}({e[4]//30}mo)" for e in events['close_cross_recovery'] if e[0] == t))
