"""Panic alert has only 9 events since 2010 (sim F&G starts 2010). Longer proxy back to 1990: VIX close above its own 99th percentile of the prior 2 years
(first such close, then 60-day gap), buy S&P 500 next day, 12m result."""
import fng, statistics as s, bisect
from datetime import timedelta
_c=lambda t:(lambda x: sorted(x.items()) if isinstance(x,dict) else x)(fng.closes(t)); v=_c('^VIX'); g=_c('^GSPC'); gd=[d for d,_ in g]; gc=[c for _,c in g]
def fwd(d0, days=365):
    i=bisect.bisect_right(gd,d0)
    if i>=len(gd): return None
    j=bisect.bisect_left(gd,gd[i]+timedelta(days=days))
    if j>=len(gd): return None
    return gc[j]/gc[i]-1, min(gc[i:j+1])/gc[i]-1
ev=[]; last=None; vd=[d for d,_ in v]; vc=[c for _,c in v]
for k in range(504,len(v)):
    w=sorted(vc[k-504:k]); p=w[int(.99*len(w))]
    if vc[k]>p and (last is None or (vd[k]-last).days>60):
        r=fwd(vd[k]); last=vd[k]
        if r: ev.append((vd[k],vc[k],*r))
print(f"VIX spike events {ev[0][0] if ev else ''}..: n={len(ev)}")
for d,x,r,dd in ev: print(f"  {d} VIX {x:5.1f}  S&P 12m {r:+.1%}  worst drop after {dd:+.1%}")
r=[e[2] for e in ev]; print(f"higher 12m: {sum(x>0 for x in r)}/{len(r)}  median {s.median(r):+.1%}  worst {min(r):+.1%}")
rnd=[fwd(d)[0] for d in gd[::21] if gd[0].year>=1990 and fwd(d)]; print(f"random S&P entry same years: {sum(x>0 for x in rnd)/len(rnd):.0%} higher, median {s.median(rnd):+.1%}")
pre=[e for e in ev if e[0].year<2010]; print(f"before 2010 (sim F&G never covered): {sum(e[2]>0 for e in pre)}/{len(pre)} higher")
