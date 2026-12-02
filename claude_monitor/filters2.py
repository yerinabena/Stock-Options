"""Volume + breadth filters on BEST-rule recoveries, plus the earlier price filters."""
import pickle, statistics
from datetime import timedelta, date
from collections import defaultdict
from engine import period_ends, STK, ETF, RULES, episodes
data = pickle.load(open('daily_cache.pkl', 'rb')); vol = pickle.load(open('extra_cache.pkl', 'rb'))['vol']
TODAY, LME, LWE = date(2026, 12, 2), date(2026, 11, 30), date(2026, 11, 27)
def px(d, t): return next(c for dd, c in d if dd >= t)
def close_on(d, t):
    v = None
    for dd, c in d:
        if dd > t: break
        v = c
    return v
def sma_at(bars, i, n): return sum(c for _, c in bars[i-n+1:i+1]) / n if i >= n-1 else None
mk = {t: period_ends(data[t], lambda x: (x.year, x.month)) for t in data}
wk = {t: period_ends(data[t], lambda x: x.isocalendar()[:2]) for t in data}
def period_volume(t, keyf):
    agg = defaultdict(float)
    for d, v in vol[t]: agg[keyf(d)] += v
    return agg
vm_month = {t: period_volume(t, lambda x: (x.year, x.month)) for t in data}
vm_week = {t: period_volume(t, lambda x: x.isocalendar()[:2]) for t in data}
# breadth: share of all 101 tickers above their 20-month SMA at each month-end
breadth = {}
for t in data:
    b = mk[t]
    for i in range(19, len(b)):
        k = (b[i][0].year, b[i][0].month); s = sma_at(b, i, 20)
        breadth.setdefault(k, []).append(b[i][1] >= s)
breadth = {k: sum(v) / len(v) for k, v in breadth.items() if len(v) >= 20}
VTI = data['VTI']
rows = []
for key, n, ww in (('20m', 20, 3), ('50m', 50, 3), ('200w', 200, 13)):
    dp, mb, sp, cf = RULES[key]; weekly = key == '200w'
    for t in STK:
        bars = wk[t] if weekly else mk[t]; cl = [c for _, c in bars]; ds = [x for x, _ in bars]
        kf = (lambda x: x.isocalendar()[:2]) if weekly else (lambda x: (x.year, x.month))
        V = vm_week[t] if weekly else vm_month[t]
        for e in episodes(bars, n, mb, sp, LWE if weekly else LME, depth=dp, confirm=cf):
            if not e['rec'] or e['rec'] + timedelta(days=182) > TODAY: continue
            i = ds.index(e['rec'])
            whip = any(cl[x] < sma_at(bars, x, n) for x in range(i+1, min(i+1+ww, len(cl))))
            fwd = px(data[t], e['rec'] + timedelta(days=182)) / cl[i] - 1
            # volume: average volume of the confirming bars vs the 6 (monthly) / 26 (weekly) bars before the episode began
            j = ds.index(e['date']); look = 26 if weekly else 6; conf = cf
            cv = [V[kf(ds[x])] for x in range(i - conf + 1, i + 1)]
            pv = [V[kf(ds[x])] for x in range(max(0, j - look), j)]
            vol_ratio = (sum(cv) / len(cv)) / (sum(pv) / len(pv)) if pv and sum(pv) > 0 else None
            mkey = (e['rec'].year, e['rec'].month)
            br = breadth.get(mkey) if not weekly else breadth.get(max(k for k in breadth if k <= mkey))
            b0 = e['rec'] - timedelta(days=182)
            rs = cl[i] / close_on(data[t], b0) - close_on(VTI, e['rec']) / close_on(VTI, b0)
            rows.append(dict(key=key, held=(not whip and fwd > 0), whip=whip, fwd=fwd, vol=vol_ratio, br=br, rs=rs, margin=e['recgap']))
def rep(name, R, base):
    if len(R) < 15: return f"  {name:46} too few ({len(R)})"
    h = sum(r['held'] for r in R) / len(R); bf = 1 - sum(r['held'] for r in base) / len(base); f = 1 - h
    return (f"  {name:46} kept {len(R)/len(base):>4.0%} ({len(R):>3}) | FAILURE {f:>4.0%} ({(f-bf)/bf:+.0%}) | noise {sum(r['whip'] for r in R)/len(R):>4.0%} | med 6m {statistics.median(r['fwd'] for r in R):+.1%}")
F = [('Volume >= 1.0x prior average', lambda r: r['vol'] and r['vol'] >= 1.0),
     ('Volume >= 1.25x', lambda r: r['vol'] and r['vol'] >= 1.25),
     ('Volume >= 1.5x', lambda r: r['vol'] and r['vol'] >= 1.5),
     ('Breadth >= 50% (most stocks above 20m)', lambda r: r['br'] is not None and r['br'] >= 0.5),
     ('Breadth >= 65%', lambda r: r['br'] is not None and r['br'] >= 0.65),
     ('Breadth < 50% (contrarian)', lambda r: r['br'] is not None and r['br'] < 0.5),
     ('STAR: margin>=5% + RS>0', lambda r: r['margin'] >= 0.05 and r['rs'] > 0),
     ('STAR + volume >= 1.0x', lambda r: r['margin'] >= 0.05 and r['rs'] > 0 and r['vol'] and r['vol'] >= 1.0),
     ('STAR + volume >= 1.25x', lambda r: r['margin'] >= 0.05 and r['rs'] > 0 and r['vol'] and r['vol'] >= 1.25),
     ('STAR + breadth >= 50%', lambda r: r['margin'] >= 0.05 and r['rs'] > 0 and r['br'] is not None and r['br'] >= 0.5),
     ('STAR + volume>=1.0x + breadth>=50%', lambda r: r['margin'] >= 0.05 and r['rs'] > 0 and r['vol'] and r['vol'] >= 1.0 and r['br'] is not None and r['br'] >= 0.5)]
for key in ('20m', '50m', '200w'):
    base = [r for r in rows if r['key'] == key]
    print(f"\n===== {key}"); print(rep('BASELINE', base, base))
    for name, f in F: print(rep(name, [r for r in base if f(r)], base))
