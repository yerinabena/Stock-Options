"""Test confirmation filters on BEST-rule recoveries (stocks, 2018 to date)."""
import pickle, statistics
from datetime import timedelta, date
from engine import period_ends, STK, RULES, episodes
data = pickle.load(open('daily_cache.pkl', 'rb'))
TODAY, LME, LWE = date(2026, 12, 2), date(2026, 11, 30), date(2026, 11, 27)
def px(d, t):  # first close on/after t
    for dd, c in d:
        if dd >= t: return c
def close_on(d, t):  # last close on/before t
    v = None
    for dd, c in d:
        if dd > t: break
        v = c
    return v
def sma_at(bars, i, n): return sum(c for _, c in bars[i-n+1:i+1]) / n if i >= n-1 else None
mk = {t: period_ends(data[t], lambda x: (x.year, x.month)) for t in data}
wk = {t: period_ends(data[t], lambda x: x.isocalendar()[:2]) for t in data}
VTI = data['VTI']; vm = mk['VTI']
rows = []
for key, n, ww in (('20m', 20, 3), ('50m', 50, 3), ('200w', 200, 13)):
    dp, mb, sp, cf = RULES[key]
    for t in STK:
        bars = wk[t] if key == '200w' else mk[t]
        cl = [c for _, c in bars]; ds = [x for x, _ in bars]
        for e in episodes(bars, n, mb, sp, LWE if key == '200w' else LME, depth=dp, confirm=cf):
            if not e['rec'] or e['rec'] + timedelta(days=182) > TODAY: continue
            i = ds.index(e['rec']); s_now = sma_at(bars, i, n); s_prev = sma_at(bars, i - (3 if key != '200w' else 13), n)
            whip = any(cl[x] < sma_at(bars, x, n) for x in range(i+1, min(i+1+ww, len(cl))))
            fwd = px(data[t], e['rec'] + timedelta(days=182)) / cl[i] - 1
            # market regime: VTI above its 10-month SMA at the recovery
            vi = max(j for j, (x, _) in enumerate(vm) if x <= e['rec']); mkt_up = vm[vi][1] >= sma_at(vm, vi, 10)
            # relative strength: stock 6m return vs VTI 6m return before recovery
            b0 = e['rec'] - timedelta(days=182)
            rs = (cl[i] / close_on(data[t], b0)) - (close_on(VTI, e['rec']) / close_on(VTI, b0))
            # 3-month momentum of the stock before recovery
            mom = cl[i] / close_on(data[t], e['rec'] - timedelta(days=91)) - 1
            rows.append(dict(key=key, t=t, whip=whip, fwd=fwd, held=(not whip and fwd > 0),
                             slope_up=s_prev is not None and s_now > s_prev, margin=e['recgap'],
                             mkt_up=mkt_up, rs=rs, mom=mom, deep=e['deep']))
def rep(name, R, base):
    if not R: return f"  {name:42} —"
    held = sum(r['held'] for r in R) / len(R); fail = 1 - held; noise = sum(r['whip'] for r in R) / len(R)
    bf = 1 - sum(r['held'] for r in base) / len(base)
    return (f"  {name:42} alerts {len(R):>3} ({len(R)/len(base):>4.0%} kept) | held {held:>4.0%} | FAILURE {fail:>4.0%} "
            f"({(fail-bf)/bf:+.0%} vs base) | noise {noise:>4.0%} | median 6m {statistics.median(r['fwd'] for r in R):+.1%}")
F = [('SMA rising (vs 3 bars earlier)', lambda r: r['slope_up']),
     ('Recovery margin >= +3% above SMA', lambda r: r['margin'] >= 0.03),
     ('Recovery margin >= +5% above SMA', lambda r: r['margin'] >= 0.05),
     ('Market up (VTI above 10-month SMA)', lambda r: r['mkt_up']),
     ('Relative strength > 0 (beat VTI 6m)', lambda r: r['rs'] > 0),
     ('3-month momentum > +10%', lambda r: r['mom'] > 0.10),
     ('Market up + SMA rising', lambda r: r['mkt_up'] and r['slope_up']),
     ('Market up + margin >= 3%', lambda r: r['mkt_up'] and r['margin'] >= 0.03),
     ('Market up + RS > 0 + margin >= 3%', lambda r: r['mkt_up'] and r['rs'] > 0 and r['margin'] >= 0.03),
     ('Market up + SMA rising + margin >= 3%', lambda r: r['mkt_up'] and r['slope_up'] and r['margin'] >= 0.03),
     ('All: mkt up, rising, RS>0, margin>=3%', lambda r: r['mkt_up'] and r['slope_up'] and r['rs'] > 0 and r['margin'] >= 0.03)]
for key in ('20m', '50m', '200w'):
    base = [r for r in rows if r['key'] == key]
    print(f"\n===== {key} (BEST rules)"); print(rep('BASELINE (no filter)', base, base))
    for name, f in F: print(rep(name, [r for r in base if f(r)], base))
