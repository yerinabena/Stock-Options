"""Out-of-sample test of MACD filters. Period A 2003-2017 (design), period B 2018-today (test)."""
import engine, statistics as st, json
from datetime import date
from macd_alert import monthly, macd, market_today
today = market_today(); DATA = {}
for t in engine.ETF:
    b = monthly(engine.fetch(t), today); cl = [c for _, c in b]; m, s = macd(cl)
    DATA[t] = (b, cl, m, s)
def sma(cl, i, n): return sum(cl[i-n+1:i+1]) / n if i >= n-1 else None
def signals(t, kind, thr, filt):
    b, cl, m, s = DATA[t]; st_ = None; out = []
    for i in range(len(m)):
        if s[i] is None: continue
        h = m[i] - s[i]; th = thr(cl[i]); f = None
        if st_ != 'below' and h <= -th:
            if st_ == 'above' and m[i] > 0: f = 'sell'
            st_ = 'below'
        elif st_ != 'above' and h >= th:
            if st_ == 'below': f = 'buy'
            st_ = 'above'
        if f == kind and filt(cl, i, kind): out.append(i)
    return out
FILTERS = {
 'none': lambda cl, i, k: True,
 'trend10': lambda cl, i, k: (sma(cl, i, 10) is not None) and ((cl[i] < sma(cl, i, 10)) if k == 'sell' else (cl[i] > sma(cl, i, 10))),
 'confirm20': lambda cl, i, k: (sma(cl, i, 20) is not None) and ((cl[i] < sma(cl, i, 20)) if k == 'sell' else (cl[i] > sma(cl, i, 20))),
}
THR = {'abs0.1': lambda p: 0.1, 'pct0.25': lambda p: p * 0.0025}
def score(kind, thr, filt, lo, hi, H=12):
    ok, rets, base = [], [], []
    for t, (b, cl, m, s) in DATA.items():
        for i in range(len(cl) - H):
            if lo <= b[i][0] < hi and s[i] is not None: base.append(cl[i+H]/cl[i]-1)
        for i in signals(t, kind, THR[thr], FILTERS[filt]):
            if lo <= b[i][0] < hi and i + H < len(cl):
                r = cl[i+H]/cl[i]-1; rets.append(r); ok.append(r < 0 if kind == 'sell' else r > 0)
    if not rets: return None
    bw = sum((x < 0) if kind == 'sell' else (x > 0) for x in base) / len(base)
    return dict(n=len(rets), hit=sum(ok)/len(ok), median=st.median(rets), base_hit=bw, edge=sum(ok)/len(ok) - bw)
res = {}
for kind in ('sell', 'buy'):
    for thr in THR:
        for filt in FILTERS:
            for per, lo, hi in (('A 2003-17', date(2003,1,1), date(2018,1,1)), ('B 2018-now', date(2018,1,1), date(2100,1,1))):
                for H in (6, 12):
                    r = score(kind, thr, filt, lo, hi, H); res[f"{kind}|{thr}|{filt}|{per}|{H}m"] = r
                    if r: print(f"{kind:4} {thr:7} {filt:9} {per:10} {H:2}m  n={r['n']:3} right {r['hit']:.0%} vs random {r['base_hit']:.0%}  edge {r['edge']:+.0%}  median {r['median']:+.1%}")
json.dump(res, open('macd_research.json', 'w'), indent=1)
