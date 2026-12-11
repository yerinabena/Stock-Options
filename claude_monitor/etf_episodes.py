"""ETF BEST recoveries grouped into market episodes (recoveries within 90 days of the previous one = same episode). Never-seen = before 2018."""
import random, statistics as s
from datetime import date
import engine; engine.START = date(1990, 1, 1)
import era_test as T
from engine import ETF
ded, rnd = T.run(ETF)
ded.sort(key=lambda r: r['rec']); eps = []
for r in ded:
    if eps and (r['rec'] - eps[-1][-1]['rec']).days <= 90: eps[-1].append(r)
    else: eps.append([r])
print(f"\nETF episodes: {len(eps)} from {len(ded)} recoveries")
for e in eps:
    v=[x['r'] for x in e]; print(f"  {e[0]['rec']}..{e[-1]['rec']}  n={len(v):>2} {','.join(sorted({x['t'] for x in e}))[:40]:40} win {sum(x>0 for x in v)}/{len(v)} median {s.median(v):+.1%}")
for name, f in (('never seen (<2018)', lambda e: e[0]['rec'].year < 2018), ('all', lambda e: True)):
    E=[e for e in eps if f(e)]; m=[s.median(x['r'] for x in e) for e in E]
    random.seed(3); B=[sum(x>0 for x in random.choices(m,k=len(m)))/len(m) for _ in range(4000)]; B.sort()
    print(f"{name}: {len(E)} episodes, {sum(x>0 for x in m)} positive (median ETF return per episode) = {sum(x>0 for x in m)/len(m):.0%} (95% range {B[100]:.0%}-{B[3900]:.0%})")
