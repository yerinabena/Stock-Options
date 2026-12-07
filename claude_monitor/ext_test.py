"""Does run-up from the dip low (at confirmed recovery) predict the 12-month result? All BEST stock recoveries 2018-2025."""
import dbottom as D, statistics as s
from datetime import timedelta, date
from engine import period_ends, STK, RULES, episodes, BIWEEK_EPOCH
rows = []
for key, n in (('20m', 20), ('50m', 50), ('200w', 100)):
    dp, mb, sp, cf = RULES[key]
    for t in STK:
        d = D.data.get(t)
        if not d: continue
        ds = [x for x, _ in d]; cl = [c for _, c in d]
        bars = period_ends(d, (lambda x: (x - BIWEEK_EPOCH).days // 14) if key == '200w' else (lambda x: (x.year, x.month)))
        for e in episodes(bars, n, mb, sp, D.LAST, depth=dp, confirm=cf):
            if not e['rec'] or e['rec'] < date(2018, 1, 1): continue
            r = D.fwd12(d, ds, e['rec'])
            if r is None: continue
            lo = next(k for k, x in enumerate(ds) if x >= e['date'])
            hi = max(k for k, x in enumerate(ds) if x <= e['rec'])
            low = min(cl[lo:hi+1]); il = cl.index(low, lo)
            rows.append(dict(key=key, t=t, rec=e['rec'], ext=cl[hi]/low-1, days=(ds[hi]-ds[il]).days, r=r))
def line(name, v):
    if len(v) < 10: return f"  {name:30} n={len(v)} too few"
    return f"  {name:30} n={len(v):>3} | win {sum(a>0 for a in v)/len(v):>4.0%} | median {s.median(v):+6.1%} | lost>20% {sum(a<-0.2 for a in v)/len(v):>4.0%}"
print(f"All: n={len(rows)}  corr(run-up, 12m) = {s.correlation([x['ext'] for x in rows],[x['r'] for x in rows]):+.2f}")
print(line('ALL', [x['r'] for x in rows]))
B = [(0, .25), (.25, .5), (.5, .75), (.75, 1.0), (1.0, 99)]
for grp, R in (('ALL LISTS', rows), ('20m', [x for x in rows if x['key']=='20m']), ('50m', [x for x in rows if x['key']=='50m']), ('200w', [x for x in rows if x['key']=='200w']),
               ('2018-2022', [x for x in rows if x['rec'].year <= 2022]), ('2023-2025', [x for x in rows if x['rec'].year >= 2023])):
    print(f"\n{grp}")
    for a, b in B: print(line(f"run-up {a:.0%}-{'+' if b>9 else f'{b:.0%}'}", [x['r'] for x in R if a <= x['ext'] < b]))
print("\nTime from dip low to recovery")
for a, b in ((0, 90), (90, 180), (180, 365), (365, 9999)):
    print(line(f"{a}-{b if b<9999 else '+'} days", [x['r'] for x in rows if a <= x['days'] < b]))
print("\nMedian run-up:", f"{s.median(x['ext'] for x in rows):.0%}", "| median days low->recovery:", s.median(x['days'] for x in rows))
