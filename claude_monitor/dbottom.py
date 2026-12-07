"""Double-bottom backtest (2026-12-07). Daily closes, next-day entry, 12-month hold.
A) Inside BEST-rule recoveries: did a double bottom form while price was below the SMA? Compare outcomes.
B) Standalone: daily double-bottom neckline breakout, any stock, vs random entry."""
import pickle, statistics, random
from datetime import timedelta, date
from engine import period_ends, STK, ETF, RULES, episodes, BIWEEK_EPOCH
data = pickle.load(open('daily_cache.pkl', 'rb'))
LAST = date(2026, 12, 1)
def fwd12(d, ds, t0):
    """next-day entry after t0, exit first close >= entry+365d"""
    i = next((k for k, x in enumerate(ds) if x > t0), None)
    if i is None: return None
    t1 = ds[i] + timedelta(days=365)
    if t1 > ds[-1]: return None
    j = next(k for k in range(i, len(ds)) if ds[k] >= t1)
    return d[j][1] / d[i][1] - 1
def find_db(cl, lo, hi, W=10, gap=15, tol=0.04, rally=0.08):
    """double bottom in cl[lo:hi]: two local minima within tol, >= gap bars apart, rally >= `rally` between,
    and the pair contains the window's lowest close (within 3%). Returns (i1, i2, neck) or None (latest pair)."""
    mins = [k for k in range(lo, hi) if cl[k] == min(cl[max(lo, k-W):min(hi, k+W+1)])]
    if not mins: return None
    wmin = min(cl[lo:hi]); best = None
    for a in range(len(mins)):
        for b in range(a+1, len(mins)):
            i1, i2 = mins[a], mins[b]
            if i2 - i1 < gap or abs(cl[i2]/cl[i1]-1) > tol: continue
            if min(cl[i1], cl[i2]) > wmin * 1.03: continue
            neck = max(cl[i1:i2+1])
            if neck < max(cl[i1], cl[i2]) * (1 + rally): continue
            best = (i1, i2, neck)
    return best
def stats(name, v, base=None):
    if len(v) < 10: return f"  {name:44} too few (n={len(v)})"
    w = sum(x > 0 for x in v)/len(v)
    return f"  {name:44} n={len(v):>4} | win {w:>4.0%} | median {statistics.median(v):+6.1%} | lost>20% {sum(x<-0.2 for x in v)/len(v):>4.0%} | worst {min(v):+.0%}"
# ---------- A
print("A) BEST-rule recoveries 2018-2025, next-day entry, 12-month hold")
for grp, TK in (('STOCKS', STK), ('ETFS', ETF)):
    for key, n in (('20m', 20), ('50m', 50), ('200w', 100)):
        dp, mb, sp, cf = RULES[key]; yes, no, yes_hl, yes_brk = [], [], [], []
        for t in TK:
            d = data.get(t)
            if not d: continue
            ds = [x for x, _ in d]; cl = [c for _, c in d]
            if key == '200w': bars = period_ends(d, lambda x: (x - BIWEEK_EPOCH).days // 14)
            else: bars = period_ends(d, lambda x: (x.year, x.month))
            for e in episodes(bars, n, mb, sp, LAST, depth=dp, confirm=cf):
                if not e['rec'] or e['rec'] < date(2018, 1, 1): continue
                r = fwd12(d, ds, e['rec'])
                if r is None: continue
                lo = next(k for k, x in enumerate(ds) if x > e['date'] - timedelta(days=31 if key != '200w' else 14))
                hi = max(k for k, x in enumerate(ds) if x <= e['rec']) + 1
                db = find_db(cl, lo, hi)
                if db:
                    yes.append(r)
                    if cl[db[1]] >= cl[db[0]]: yes_hl.append(r)
                    if max(cl[db[1]:hi]) > db[2]: yes_brk.append(r)
                else: no.append(r)
        print(f"\n  {grp} {key}")
        print(stats('All recoveries', yes + no))
        print(stats('Double bottom formed below SMA', yes))
        print(stats('  ...second low HIGHER than first', yes_hl))
        print(stats('  ...neckline broken by recovery', yes_brk))
        print(stats('No double bottom', no))
# ---------- B
print("\nB) Standalone daily double-bottom breakout (any trend), stocks, signals 2018-2025")
sig, rnd = [], []; random.seed(7)
for t in STK:
    d = data.get(t)
    if not d: continue
    ds = [x for x, _ in d]; cl = [c for _, c in d]; last_sig = None
    start = next((k for k, x in enumerate(ds) if x >= date(2018, 1, 1)), None)
    if start is None or start < 130: start = 130
    for k in range(start, len(ds)):
        if ds[k] + timedelta(days=372) > ds[-1]: break
        if random.random() < 0.02:
            r = fwd12(d, ds, ds[k]);  rnd.append(r) if r is not None else None
        if last_sig and (ds[k] - last_sig).days < 90: continue
        db = find_db(cl, k-120, k)                      # pattern in the prior ~6 months
        if db and k - db[1] <= 30 and cl[k] > db[2] and cl[k-1] <= db[2]:   # today's close breaks the neckline
            r = fwd12(d, ds, ds[k])
            if r is not None: sig.append(r); last_sig = ds[k]
print(stats('Double-bottom neckline breakout', sig))
print(stats('Random entry (same stocks, same years)', rnd))
