"""Step 1 (2026-12-11): BEST rules over the FULL free history (as far back as Yahoo goes), split by era, vs random entry in the same era.
Same method as ext_test/ext_robust: next-day entry, 12m hold, dedupe same ticker within 120 days, bootstrap 95% range."""
import random, statistics as s
from datetime import date
import engine; engine.START = date(1990, 1, 1)   # lift the live 2018 cutoff for this research run only
import dbottom as D
from engine import period_ends, STK, ETF, RULES, episodes, BIWEEK_EPOCH
ERAS = [('2000-2002 dot-com bust', 2000, 2002), ('2003-2007', 2003, 2007), ('2008-2009 crisis', 2008, 2009),
        ('2010-2017', 2010, 2017), ('2018-2022', 2018, 2022), ('2023-2025', 2023, 2025), ('PRE-2018 (never seen)', 1990, 2017), ('ALL', 1990, 2025)]
def run(universe):
    rows = []
    for key, n in (('20m', 20), ('50m', 50), ('200w', 100)):
        dp, mb, sp, cf = RULES[key]
        for t in universe:
            d = D.data.get(t)
            if not d: continue
            ds = [x for x, _ in d]
            bars = period_ends(d, (lambda x: (x - BIWEEK_EPOCH).days // 14) if key == '200w' else (lambda x: (x.year, x.month)))
            for e in episodes(bars, n, mb, sp, D.LAST, depth=dp, confirm=cf):
                if not e['rec']: continue
                r = D.fwd12(d, ds, e['rec'])
                if r is not None: rows.append(dict(t=t, rec=e['rec'], r=r))
    rows.sort(key=lambda r: r['rec']); ded = []
    for r in rows:
        if not any(q['t'] == r['t'] and abs((q['rec'] - r['rec']).days) <= 120 for q in ded): ded.append(r)
    rnd = []; random.seed(7)
    for t in universe:
        d = D.data.get(t)
        if not d: continue
        ds = [x for x, _ in d]
        for x in ds[::21]:
            r = D.fwd12(d, ds, x)
            if r is not None: rnd.append(dict(rec=x, r=r))
    return ded, rnd
def ci(v, B=3000):
    random.seed(3); w = sorted(sum(x > 0 for x in random.choices(v, k=len(v))) / len(v) for _ in range(B))
    return w[int(.025 * B)], w[int(.975 * B)]
for label, U in (('STOCKS', STK), ('ETFs', ETF)):
    ded, rnd = run(U)
    first = {t: D.data[t][0][0].year for t in U if D.data.get(t)}
    print(f"\n=== {label}: {len(first)} tickers; history starts before 2000 for {sum(y < 2000 for y in first.values())}, before 2008 for {sum(y < 2008 for y in first.values())}")
    for name, a, b in ERAS:
        v = [x['r'] for x in ded if a <= x['rec'].year <= b]; rv = [x['r'] for x in rnd if a <= x['rec'].year <= b]
        if len(v) < 5: print(f"  {name:24} n={len(v)} too few"); continue
        lo, hi = ci(v)
        print(f"  {name:24} n={len(v):>3} tickers={len({x['t'] for x in ded if a <= x['rec'].year <= b}):>2} | win {sum(x>0 for x in v)/len(v):>4.0%} ({lo:.0%}-{hi:.0%}) | random {sum(x>0 for x in rv)/max(1,len(rv)):>4.0%} | median {s.median(v):+6.1%} | lost>20% {sum(x<-.2 for x in v)/len(v):>4.0%} | worst {min(v):+.0%}")
