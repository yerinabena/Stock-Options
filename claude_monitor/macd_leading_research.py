"""Backtest of two LEADING versions of the monthly MACD signal (owner request 2026-12-24).
A) Flip-price projection: each trading day, exact month-end close that flips the confirmed state; 'near' = within 3%.
   Measures: how often a near-alert preceded a confirmed signal, lead time, false-alarm rate, odds calibration.
B) Histogram rollover: confirmed state 'above', hist > 0 and hist fell k months in a row (k=2,3), first time per episode.
   Measures: % lower 6/12 months later vs confirmed SELL and vs any month; months of lead before the next confirmed SELL.
Periods: 2018-01..last completed month (main) and 2003-2017 (out-of-sample check). Information only."""
import json, sys
from datetime import date
from engine import fetch, ETF
from macd_alert import macd, hyst, TH_PCT, flip_view
from leading import daily_vol

def states(cl):                     # confirmed hysteresis state after each month (same rule as hyst)
    m, s = macd(cl); st = None; out = []; sells = set(); buys = set()
    for i in range(len(cl)):
        if s[i] is not None:
            h = m[i] - s[i]
            if st != 'below' and h <= -cl[i] * TH_PCT:
                if st == 'above' and m[i] > 0: sells.add(i)
                st = 'below'
            elif st != 'above' and h >= cl[i] * TH_PCT:
                if st == 'below': buys.add(i)
                st = 'above'
        out.append(st)
    return m, s, out, sells, buys

def period(d0): return 'B' if d0.year >= 2018 else ('A' if d0.year >= 2003 else None)
A = {p: {'conf': 0, 'conf_warned': 0, 'lead': [], 'near_months': 0, 'near_hit': 0, 'cal': []} for p in 'AB'}
SW = {p: [] for p in 'AB'}   # per (month): (confirmed, [(left, dist)])
Bres = {p: {k: [] for k in ('sell', 'roll2', 'roll3', 'any')} for p in 'AB'}
Blead = {p: {'roll2': [], 'roll3': []} for p in 'AB'}
for t in ETF:
    daily = fetch(t)
    mo = {}
    for d0, c0 in daily: mo.setdefault((d0.year, d0.month), []).append((d0, c0))
    keys = sorted(mo)[:-1]                      # completed months only
    cl = [mo[k][-1][1] for k in keys]; dts = [mo[k][-1][0] for k in keys]
    m, s, st, sells, buys = states(cl)
    # ---- B: rollover + baselines
    H = [None if s[i] is None else m[i] - s[i] for i in range(len(cl))]
    def dec(i, k): return i >= k and all(H[i - j] is not None and H[i - j - 1] is not None and H[i - j] < H[i - j - 1] for j in range(k))
    fired = {2: False, 3: False}
    for i in range(len(cl)):
        if i and st[i] != st[i - 1]: fired = {2: False, 3: False}          # new confirmed episode
        p = period(dts[i])
        if s[i] is None: continue
        fwd = {Hh: (cl[i + Hh] / cl[i] - 1) if i + Hh < len(cl) else None for Hh in (6, 12)}
        if p:
            Bres[p]['any'].append(fwd)
            if i in sells: Bres[p]['sell'].append(fwd)
        for k in (2, 3):
            if st[i] == 'above' and H[i] > 0 and not fired[k] and dec(i, k):
                fired[k] = True
                if p:
                    Bres[p][f'roll{k}'].append(fwd)
                    nxt = next((q for q in sorted(sells) if q > i), None); nb = next((q for q in sorted(buys) if q > i), None)
                    Blead[p][f'roll{k}'].append((nxt - i) if nxt is not None and (nb is None or nxt < nb) else None)
    # ---- A: daily flip projection inside each completed month
    vols = {}
    for mi, k in enumerate(keys):
        p = period(dts[mi])
        if not p or mi < 40: continue
        base = cl[:mi]; st0 = st[mi - 1]
        if st0 is None: continue
        days = mo[k]; n = len(days); first_near = None; trail = []
        idx0 = next(i for i, (d0, _) in enumerate(daily) if d0 == days[0][0])
        for j, (d0, c0) in enumerate(days):
            left = n - 1 - j
            vol = daily_vol([c for _, c in daily[max(0, idx0 + j - 61): idx0 + j + 1]])
            fv = flip_view(base + [c0], st0, c0, vol, left)
            if fv: trail.append((left, fv['dist']))
            if fv and fv['dist'] <= 0.03 and first_near is None: first_near = left
            if fv and left == 10: A[p]['cal'].append((fv['odds'], (mi in sells) if st0 == 'above' else (mi in buys)))
        confirmed = (mi in sells) if st0 == 'above' else (mi in buys)
        # a flip to 'below' with MACD<=0 is not a sell signal; count it as not confirmed (rule needs MACD>0)
        SW[p].append((confirmed, trail, st0))
        if first_near is not None:
            A[p]['near_months'] += 1; A[p]['near_hit'] += confirmed
        if confirmed:
            A[p]['conf'] += 1
            if first_near is not None: A[p]['conf_warned'] += 1; A[p]['lead'].append(first_near)

def pct(x): return f"{x:.0%}" if x == x else 'n/a'
out = {}
for p, label in (('B', '2018-01 to date'), ('A', '2003-2017 (out-of-sample)')):
    a = A[p]; L = sorted(a['lead'])
    cal = {}
    for lo, hi in ((0, .2), (.2, .5), (.5, .8), (.8, 1.01)):
        v = [h for o, h in a['cal'] if lo <= o < hi]
        cal[f"{lo:.0%}-{min(hi,1):.0%}"] = (len(v), sum(v) / len(v) if v else float('nan'))
    print(f"\n=== {label} ===")
    print(f"A) FLIP PROJECTION: confirmed signals {a['conf']}; warned in advance (within 3%) {a['conf_warned']} ({pct(a['conf_warned']/a['conf'] if a['conf'] else float('nan'))}); "
          f"median lead {L[len(L)//2] if L else 'n/a'} trading days before month-end (range {L[0] if L else '-'}-{L[-1] if L else '-'})")
    print(f"   months with a 3% warning: {a['near_months']}; of those confirmed {a['near_hit']} ({pct(a['near_hit']/a['near_months'] if a['near_months'] else float('nan'))}) -> false alarms {a['near_months']-a['near_hit']}")
    print("   odds calibration at 10 trading days before month-end (predicted bucket: n, actual flip rate): " + '; '.join(f"{k}: n={n}, {pct(r)}" for k, (n, r) in cal.items()))
    for k in ('sell', 'roll2', 'roll3', 'any'):
        v = Bres[p][k]
        r = {H: [x[H] for x in v if x[H] is not None] for H in (6, 12)}
        print(f"B) {k:6}: n={len(v):4}  lower 6m later {pct(sum(x < 0 for x in r[6]) / len(r[6]) if r[6] else float('nan'))} (n={len(r[6])})  "
              f"lower 12m later {pct(sum(x < 0 for x in r[12]) / len(r[12]) if r[12] else float('nan'))} (n={len(r[12])})")
    for k in ('roll2', 'roll3'):
        v = Blead[p][k]; hit = [x for x in v if x is not None]
        print(f"   {k}: followed by a confirmed SELL before any BUY {len(hit)}/{len(v)}; median lead {sorted(hit)[len(hit)//2] if hit else 'n/a'} months")

print("\n=== Threshold sweep (warning = flip price within X% of price on any day of the month) ===")
for p, label in (('B', '2018-to-date'), ('A', '2003-2017')):
    for th in (0.0, 0.01, 0.02, 0.03, 0.05):
        warn = [(c, max([l for l, dd in tr if dd <= th], default=None)) for c, tr, _ in SW[p]]
        ws = [(c, max([l for l, dd in tr if dd <= th], default=None)) for c, tr, s0 in SW[p] if s0 == 'above']
        ws = [(c, l) for c, l in ws if l is not None]
        w = [(c, l) for c, l in warn if l is not None]; conf = sum(c for c, _, _ in SW[p])
        pre = sum(1 for c, l in w if c and l >= 1)
        caught = [l for c, l in w if c]; L = sorted(caught)
        print(f"{label} X={th:.0%}: warning months {len(w)}, confirmed {len(caught)}/{conf} caught, precision {len(caught)/len(w):.0%}, "
              f"false alarms {len(w)-len(caught)}, SELL-only precision {sum(c for c, _ in ws)}/{len(ws)} = {sum(c for c, _ in ws)/len(ws):.0%}, flagged before last day {pre}/{conf}, median lead {L[len(L)//2] if L else '-'} trading days")
