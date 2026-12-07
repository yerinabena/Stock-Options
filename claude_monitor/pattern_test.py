"""Finviz-style patterns (approximated) in the 90 trading days up to each recovery. 330 unique BEST stock recoveries 2018-25."""
import random, statistics as s, pickle, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import ext_robust as X
data = pickle.load(open('daily_cache.pkl', 'rb'))
def swings(c, w=5):
    H = [i for i in range(w, len(c)-w) if c[i] == max(c[i-w:i+w+1])]
    L = [i for i in range(w, len(c)-w) if c[i] == min(c[i-w:i+w+1])]
    return H, L
def slope(idx, c):
    if len(idx) < 2: return None
    xs = idx; ys = [c[i] for i in idx]; mx, my = s.mean(xs), s.mean(ys)
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs)
    return b / my * 100                                   # % of price per day
def tags(c):
    H, L = swings(c); sh, sl = slope(H, c), slope(L, c); T = set()
    if sh is not None and sl is not None:
        if sh > 0.05 and sl > 0.05 and 0.5 <= sh/sl <= 2: T.add('Channel Up')
        if sh < -0.05 and sl < -0.05 and 0.5 <= sh/sl <= 2: T.add('Channel Down')
        hv = [c[i] for i in H]
        if abs(sh) < 0.03 and max(hv)/min(hv) <= 1.03 and sl > 0.05: T.add('Ascending Triangle')
    top = max(c)
    for a in range(len(H)):
        for b in range(a+1, len(H)):
            i, j = H[a], H[b]
            if j-i >= 15 and abs(c[j]/c[i]-1) <= 0.03 and max(c[i], c[j]) >= top*0.98 and min(c[i:j+1]) <= min(c[i], c[j])*0.92 and c[-1] < min(c[i], c[j]):
                T.add('Double Top')
    return T
rows = []
for r in X.ded:
    d = data[r['t']]; ds = [x for x, _ in d]
    hi = max(k for k, x in enumerate(ds) if x <= r['rec'])
    r = dict(r); r['tags'] = tags([c for _, c in d[max(0, hi-89):hi+1]]); rows.append(r)
def ci(v, B=4000):
    random.seed(5); w = sorted(sum(x > 0 for x in random.choices(v, k=len(v)))/len(v) for _ in range(B)); return w[int(.025*B)], w[int(.975*B)]
def line(nm, R):
    v = [x['r'] for x in R]
    if len(v) < 10: return f"  {nm:34} n={len(v)} too few"
    lo, hi = ci(v); return f"  {nm:34} n={len(v):>3} | win {sum(a>0 for a in v)/len(v):>4.0%} ({lo:.0%}-{hi:.0%}) | median {s.median(v):+6.1%} | lost>20% {sum(a<-.2 for a in v)/len(v):.0%}"
print(line('ALL unique recoveries', rows))
for p in ('Channel Up', 'Ascending Triangle', 'Channel Down', 'Double Top'):
    Y = [x for x in rows if p in x['tags']]; N = [x for x in rows if p not in x['tags']]
    print(f"\n{p}"); print(line('with pattern', Y)); print(line('without', N))
    print(line('  with, 2018-2022', [x for x in Y if x['rec'].year <= 2022])); print(line('  with, 2023-2025', [x for x in Y if x['rec'].year >= 2023]))
