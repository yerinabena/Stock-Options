"""Replicate Mistral's above-SMA double bottom (main 9054f68) and measure 12m forward returns vs random.
Signal = confirmation day (close >= 1.10*T2) -> buy next day, hold 12 months. Mistral's own metric is only 'converted'."""
import pickle, statistics as s, random
from datetime import date, timedelta
from engine import STK
import dbottom as D
data = pickle.load(open('daily_cache.pkl', 'rb'))
def sma50_series(d):
    me = {}
    for dd, c in d: me[(dd.year, dd.month)] = c
    keys = sorted(me); idx = {k: i for i, k in enumerate(keys)}; closes = [me[k] for k in keys]
    out = []
    for dd, c in d:
        i = idx[(dd.year, dd.month)]           # completed months strictly before this one
        out.append(sum(closes[i-50:i]) / 50 if i >= 50 else None)
    return out
sig, rnd, conv_n, cand_n = [], [], 0, 0; random.seed(11)
for t in STK:
    d = data.get(t)
    if not d or len(d) < 400: continue
    ds = [x for x, _ in d]; cl = [c for _, c in d]; sm = sma50_series(d); n = len(cl)
    seen = []; used_t2 = set()
    for k in range(60, n):
        if ds[k] < date(2018, 1, 1) or sm[k] is None: continue
        if ds[k] + timedelta(days=372) <= ds[-1] and random.random() < 0.02:
            r = D.fwd12(d, ds, ds[k]); rnd.append(r) if r is not None else None
        c1 = cl[k]
        if c1 > max(cl[k-60:k+1]) * 0.85 or c1 > min(cl[max(0,k-10):k+11]) or c1 <= sm[k]: continue
        if any(abs((ds[k]-x).days) <= 10 for x in seen): continue
        seen.append(ds[k]); cand_n += 1
        T1 = c1; peak = c1; z = None
        for j in range(k+1, n):
            if (ds[j]-ds[k]).days > 600: break
            peak = max(peak, cl[j])
            if cl[j] <= 1.03*T1:
                if j - k < 15: continue
                if peak < 1.10*T1: break           # bounce < 10%: dead
                z = j; break
        if z is None: continue
        t2i = z; broke = False; res = None
        for j in range(z, n):
            if cl[j] < 0.97*T1: broke = True; break
            if cl[j] < cl[t2i]: t2i = j
            if cl[j] > 1.03*T1: res = j; break
        if broke or res is None or t2i in used_t2: continue
        used_t2.add(t2i)
        conf = next((j for j in range(t2i, min(n, t2i+121)) if cl[j] >= 1.10*cl[t2i]), None)
        if conf is None: continue
        conv_n += 1
        r = D.fwd12(d, ds, ds[conf])
        if r is not None: sig.append((t, ds[conf], r))
print(f"T1 candidates {cand_n}, confirmed (Mistral 'converted') {conv_n}, with a full 12m after: {len(sig)}")
print(D.stats("Mistral DB confirmation -> 12m", [x[2] for x in sig]))
print(D.stats("  2018-2022", [x[2] for x in sig if x[1].year <= 2022]))
print(D.stats("  2023-2025", [x[2] for x in sig if x[1].year >= 2023]))
print(D.stats("Random entry, same stocks/years", rnd))
