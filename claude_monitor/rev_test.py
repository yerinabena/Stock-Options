"""Pre-specified test: does positive YoY revenue growth (as REPORTED to SEC before the recovery date) improve BEST stock recoveries?"""
import json, os, pickle, random
from datetime import date, timedelta
from engine import period_ends, STK, RULES, episodes, BIWEEK_EPOCH
data = pickle.load(open('daily_cache.pkl', 'rb'))
TODAY, LME, LBE = date(2026, 12, 2), date(2026, 11, 30), date(2026, 11, 20)
TAGS = ['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'SalesRevenueNet',
        'RevenueFromContractWithCustomerIncludingAssessedTax', 'Revenue']
def facts(t):
    j = json.load(open(f'sec/{t}.json')); out = []
    for ns in ('us-gaap', 'ifrs-full'):
        for tag in TAGS:
            for unit, rows in j.get('facts', {}).get(ns, {}).get(tag, {}).get('units', {}).items():
                for r in rows:
                    if 'start' not in r: continue
                    s, e, f = (date.fromisoformat(r[k]) for k in ('start', 'end', 'filed'))
                    out.append(((e - s).days, s, e, f, r['val'], unit))
    return out
F = {t: facts(t) for t in STK}
def growth(t, d):
    """Latest-reported YoY growth known on date d (filed <= d). Quarter first, else annual."""
    known = [x for x in F[t] if x[3] <= d]
    for lo, hi in ((80, 100), (350, 380)):
        p = [x for x in known if lo <= x[0] <= hi]
        if not p: continue
        cur = max(p, key=lambda x: (x[2], x[3]))
        prev = [x for x in p if x[5] == cur[5] and abs((cur[2] - x[2]).days - 365) <= 20]
        if prev and max(prev, key=lambda x: x[3])[4] > 0:
            return cur[4] / max(prev, key=lambda x: x[3])[4] - 1
    return None
def px(d, t):
    for dd, c in d:
        if dd >= t: return c
def sma_at(b, i, n): return sum(c for _, c in b[i-n+1:i+1]) / n if i >= n-1 else None
bkey = lambda x: (x - BIWEEK_EPOCH).days // 14
rows = []
for key, n, ww in (('20m', 20, 3), ('50m', 50, 3), ('200w', 100, 7)):
    dp, mb, sp, cf = RULES[key]
    for t in STK:
        bars = period_ends(data[t], bkey) if key == '200w' else period_ends(data[t], lambda x: (x.year, x.month))
        cl = [c for _, c in bars]; ds = [x for x, _ in bars]
        for e in episodes(bars, n, mb, sp, LBE if key == '200w' else LME, depth=dp, confirm=cf):
            if not e['rec'] or e['rec'] + timedelta(days=182) > TODAY: continue
            i = ds.index(e['rec'])
            whip = any(cl[x] < sma_at(bars, x, n) for x in range(i+1, min(i+1+ww, len(cl))))
            fwd = px(data[t], e['rec'] + timedelta(days=182)) / cl[i] - 1
            rows.append(dict(key=key, t=t, rec=e['rec'], held=(not whip and fwd > 0), fwd=fwd, g=growth(t, e['rec'])))
def rep(lbl, R):
    if not R: return f"{lbl:34} n=  0"
    h = sum(r['held'] for r in R) / len(R); f = sorted(r['fwd'] for r in R)
    return f"{lbl:34} n={len(R):>3} | held {h:>4.0%} | fail {1-h:>4.0%} | median 6m {f[len(f)//2]:+.1%}"
def boot(A, B, k=4000):
    """Share of month-cluster resamples where growth>0 group fails LESS than growth<=0 group."""
    random.seed(1); allr = A + B; mon = {}
    for r in allr: mon.setdefault((r['rec'].year, r['rec'].month), []).append(r)
    keys = list(mon); w = 0
    for _ in range(k):
        s = [r for kk in random.choices(keys, k=len(keys)) for r in mon[kk]]
        a = [r for r in s if r['g'] > 0]; b = [r for r in s if r['g'] <= 0]
        if a and b and (1 - sum(r['held'] for r in a)/len(a)) < (1 - sum(r['held'] for r in b)/len(b)): w += 1
    return w / k
cov = [r for r in rows if r['g'] is not None]
print(f"BEST stock recoveries with 6m outcome: {len(rows)} | revenue data found: {len(cov)}")
for per, lo, hi in (('ALL 2018-26', date(2018,1,1), TODAY), ('2018-22 (build)', date(2018,1,1), date(2022,12,31)), ('2023-26 (test)', date(2023,1,1), TODAY)):
    P = [r for r in cov if lo <= r['rec'] <= hi]; A = [r for r in P if r['g'] > 0]; B = [r for r in P if r['g'] <= 0]
    print(f"\n== {per} ==\n" + rep('all', P) + "\n" + rep('revenue growing (YoY > 0)', A) + "\n" + rep('revenue shrinking (YoY <= 0)', B))
    if A and B: print(f"  bootstrap: growing group fails less in {boot(A, B):.0%} of month-cluster resamples")
for k in ('20m', '50m', '200w'):
    P = [r for r in cov if r['key'] == k]
    print(f"\n{k}: " + rep('growing', [r for r in P if r['g'] > 0]).strip() + "  ||  " + rep('shrinking', [r for r in P if r['g'] <= 0]).strip())
