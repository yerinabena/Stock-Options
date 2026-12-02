"""Rule-parameter simulation for recovery alerts (all tickers, crossings 2018 to date)."""
import json, pickle, os, itertools, statistics
from datetime import date, timedelta, datetime, timezone
from engine import fetch, period_ends, ETF, STK
CACHE = 'daily_cache.pkl'
if os.path.exists(CACHE): data = pickle.load(open(CACHE, 'rb'))
else:
    data = {t: fetch(t) for t in ETF + STK}; pickle.dump(data, open(CACHE, 'wb'))
TODAY = date(2026, 12, 2); LME = date(2026, 11, 30); LWE = date(2026, 11, 27); START = date(2018, 1, 1)
FWD = 182  # days after the recovery alert used to judge it

def sma_series(cl, n):
    out = [None] * len(cl); s = 0.0
    for i, c in enumerate(cl):
        s += c
        if i >= n: s -= cl[i - n]
        if i >= n - 1: out[i] = s / n
    return out

def price_on_or_after(daily, d):
    for dd, c in daily:
        if dd >= d: return c
    return None

def run(bars, daily, n, depth, minb, span_min, confirm, whip_w):
    bars = [b for b in bars if b[0] <= (LME if n != 200 else LWE)]
    cl = [c for _, c in bars]; sma = sma_series(cl, n); res = []
    j = n
    while j < len(bars):
        if sma[j-1] and cl[j-1] >= sma[j-1] and cl[j] < sma[j]:
            k = j
            while k < len(bars) and cl[k] < sma[k]: k += 1
            r = k
            while r < len(bars):
                if all(r + q < len(bars) and cl[r+q] >= sma[r+q] for q in range(confirm)): break
                r += 1
            rec_i = r + confirm - 1 if r < len(bars) and r + confirm - 1 < len(bars) else None
            stop = rec_i if rec_i is not None else len(bars)
            below = [x for x in range(j, stop) if cl[x] < sma[x]]
            deep = min(cl[x]/sma[x]-1 for x in below)
            end = bars[rec_i][0] if rec_i is not None else bars[-1][0]
            span = (end - bars[j][0]).days; nb = len(below)
            ok = (deep <= depth or nb >= minb) and span >= span_min
            if bars[j][0] >= START and ok:
                rec = None
                if rec_i is not None:
                    rd = bars[rec_i][0]
                    whip = any(cl[x] < sma[x] for x in range(rec_i + 1, min(rec_i + 1 + whip_w, len(bars))))
                    fwd = None
                    if rd + timedelta(days=FWD) <= TODAY:
                        p1 = price_on_or_after(daily, rd + timedelta(days=FWD)); fwd = p1 / cl[rec_i] - 1 if p1 else None
                    rec = dict(date=rd, whip=whip, fwd=fwd, lat=(rd - bars[k][0]).days)
                res.append(dict(deep=deep, rec=rec))
            j = (rec_i + 1) if rec_i is not None else len(bars)
        else: j += 1
    return res

LEDGERS = {'20m': (20, 3), '50m': (50, 3), '200w': (200, 13)}
grid = list(itertools.product([0.0, -0.01, -0.02, -0.03, -0.05], [1, 2, 3], [0, 30, 60, 90], [1, 2]))
pre = {}
for t, d in data.items():
    pre[t] = {'m': period_ends(d, lambda x: (x.year, x.month)), 'w': period_ends(d, lambda x: x.isocalendar()[:2])}
rows = []
for led, (n, ww) in LEDGERS.items():
    # reference: all "big" drawdown episodes (deepest <= -10%) under the loosest rule
    for depth, minb, span, conf in grid:
        eps = []
        for t in data:
            bars = pre[t]['w'] if led == '200w' else pre[t]['m']
            eps += run(bars, data[t], n, depth, minb, span, conf, ww)
        recs = [e['rec'] for e in eps if e['rec']]
        judged = [r for r in recs if r['fwd'] is not None]
        clean = [r for r in judged if not r['whip'] and r['fwd'] > 0]
        big = sum(1 for e in eps if e['deep'] <= -0.10)
        rows.append(dict(ledger=led, depth=depth, min_bars=minb, min_span=span, confirm=conf,
            episodes=len(eps), recoveries=len(recs), judged=len(judged),
            whipsaw=round(sum(r['whip'] for r in judged) / len(judged), 3) if judged else None,
            fwd_pos=round(sum(r['fwd'] > 0 for r in judged) / len(judged), 3) if judged else None,
            precision=round(len(clean) / len(judged), 3) if judged else None,
            med_fwd=round(statistics.median(r['fwd'] for r in judged), 4) if judged else None,
            big_eps=big, med_latency_days=statistics.median(r['lat'] for r in recs) if recs else None))
json.dump(rows, open('simulation.json', 'w'), indent=1)
print('configs', len(rows))
