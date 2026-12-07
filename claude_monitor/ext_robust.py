import random, statistics as s
import ext_test as X
rows = sorted(X.rows, key=lambda r: r['rec'])
# dedupe: same ticker recovering on >1 list within 120 days counts once (keep earliest)
ded = []
for r in rows:
    if any(q['t'] == r['t'] and abs((q['rec']-r['rec']).days) <= 120 for q in ded): continue
    ded.append(r)
def ci(v, B=4000):
    random.seed(3); w = sorted(sum(x > 0 for x in random.choices(v, k=len(v)))/len(v) for _ in range(B))
    return w[int(.025*B)], w[int(.975*B)]
print(f"\nDeduplicated: {len(ded)} unique recoveries (from {len(rows)})")
for name, f in (('Weak bounce <25%', lambda r: r['ext'] < .25), ('25-50%', lambda r: .25 <= r['ext'] < .5), ('Strong >=50%', lambda r: r['ext'] >= .5), ('All', lambda r: True)):
    v = [r['r'] for r in ded if f(r)]; lo, hi = ci(v)
    print(f"  {name:18} n={len(v):>3} | win {sum(a>0 for a in v)/len(v):.0%} (95% range {lo:.0%}-{hi:.0%}) | median {s.median(v):+.1%}")
