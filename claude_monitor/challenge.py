"""Adversarial validation of the recovery signal, BEST rules and STAR."""
import pickle, random, statistics
from datetime import date, timedelta
from engine import period_ends, STK, RULES, CURRENT_RULES, episodes
random.seed(7)
data = pickle.load(open('daily_cache.pkl', 'rb'))
LME, LWE = date(2026, 11, 30), date(2026, 11, 27)
VTI = data["VTI"]
TODAY = min(d[-1][0] for d in data.values())
def at(d, t):  # first close on/after t
    for dd, c in d:
        if dd >= t: return c
def on(d, t):
    v = None
    for dd, c in d:
        if dd > t: break
        v = c
    return v
def sma(b, i, n): return sum(c for _, c in b[i-n+1:i+1]) / n
mk = {t: period_ends(data[t], lambda x: (x.year, x.month)) for t in data}
wk = {t: period_ends(data[t], lambda x: x.isocalendar()[:2]) for t in data}
H = {'3m': 91, '6m': 182, '12m': 365}
def events(rules):
    out = []
    for key, n, ww in (('20m', 20, 3), ('50m', 50, 3), ('200w', 200, 13)):
        dp, mb, sp, cf = rules[key]
        for t in STK:
            b = wk[t] if key == '200w' else mk[t]; cl = [c for _, c in b]; ds = [x for x, _ in b]
            for e in episodes(b, n, mb, sp, LWE if key == '200w' else LME, depth=dp, confirm=cf):
                if not e['rec']: continue
                i = ds.index(e['rec']); rd = e['rec']; p0 = cl[i]
                ev = dict(key=key, t=t, rd=rd, whip=any(cl[x] < sma(b, x, n) for x in range(i+1, min(i+1+ww, len(cl)))))
                for h, dd in H.items():
                    if rd + timedelta(days=dd) <= TODAY:
                        ev[h] = at(data[t], rd + timedelta(days=dd)) / p0 - 1
                        ev[h + 'x'] = ev[h] - (at(VTI, rd + timedelta(days=dd)) / on(VTI, rd) - 1)   # excess vs market
                b0 = rd - timedelta(days=182)
                ev['star'] = e['recgap'] >= 0.05 and (p0 / on(data[t], b0) - on(VTI, rd) / on(VTI, b0)) > 0
                out.append(ev)
    return out
def summ(E, h='6m'):
    J = [e for e in E if h in e]
    if not J: return None
    return dict(n=len(J), up=sum(e[h] > 0 for e in J) / len(J), med=statistics.median(e[h] for e in J),
                xs=statistics.median(e[h + 'x'] for e in J), beat=sum(e[h + 'x'] > 0 for e in J) / len(J),
                held=sum((not e['whip']) and e[h] > 0 for e in J) / len(J), months=len({(e['rd'].year, e['rd'].month) for e in J}))
fmt = lambda s: (f"n={s['n']:>3} ({s['months']:>2} distinct months) | higher {s['up']:.0%} | median {s['med']:+.1%} | "
                 f"beat market {s['beat']:.0%} | median excess vs VTI {s['xs']:+.1%} | 'held' {s['held']:.0%}") if s else '—'
# ---- 1. benchmark: random month-end entries in the same stocks, same period
print("== 1. BENCHMARK: every month-end 2018-2026 in the same 91 stocks (buy at random)")
for h, dd in H.items():
    R = []
    for t in STK:
        for d0, c0 in mk[t]:
            if date(2018, 1, 1) <= d0 and d0 + timedelta(days=dd) <= TODAY:
                r = at(data[t], d0 + timedelta(days=dd)) / c0 - 1; m = at(VTI, d0 + timedelta(days=dd)) / on(VTI, d0) - 1
                R.append((r, r - m))
    print(f"  {h}: n={len(R)} | higher {sum(r>0 for r,_ in R)/len(R):.0%} | median {statistics.median(r for r,_ in R):+.1%} | "
          f"beat market {sum(x>0 for _,x in R)/len(R):.0%} | median excess {statistics.median(x for _,x in R):+.1%}")
BEST, CUR = events(RULES), events(CURRENT_RULES)
print("\n== 2. RECOVERY ALERTS vs that benchmark (all lists pooled)")
for name, E in (('CURRENT', CUR), ('BEST', BEST)):
    for h in H: print(f"  {name:7} {h}: {fmt(summ(E, h))}")
print("\n== 3. STAR vs not-STAR (BEST rules), all horizons")
for h in H:
    print(f"  {h} STAR    : {fmt(summ([e for e in BEST if e['star']], h))}")
    print(f"  {h} no STAR : {fmt(summ([e for e in BEST if not e['star']], h))}")
print("\n== 4. OUT-OF-SAMPLE: split by recovery date (rules/star were chosen on full 2018-2026)")
for lo, hi in ((date(2018,1,1), date(2022,12,31)), (date(2023,1,1), date(2026,12,31))):
    f = lambda E: [e for e in E if lo <= e['rd'] <= hi]
    print(f"  {lo.year}-{hi.year}: CURRENT {fmt(summ(f(CUR)))}")
    print(f"  {lo.year}-{hi.year}: BEST    {fmt(summ(f(BEST)))}")
    print(f"  {lo.year}-{hi.year}: STAR    {fmt(summ([e for e in f(BEST) if e['star']]))}")
    print(f"  {lo.year}-{hi.year}: noSTAR  {fmt(summ([e for e in f(BEST) if not e['star']]))}")
print("\n== 5. CLUSTER BOOTSTRAP (resample whole months) — 90% interval of 'held' and STAR effect")
J = [e for e in BEST if '6m' in e]; months = sorted({(e['rd'].year, e['rd'].month) for e in J})
by = {m: [e for e in J if (e['rd'].year, e['rd'].month) == m] for m in months}
diffs, heldB, heldC = [], [], []
Jc = [e for e in CUR if '6m' in e]; byc = {}
for e in Jc: byc.setdefault((e['rd'].year, e['rd'].month), []).append(e)
for _ in range(2000):
    S = [e for m in random.choices(months, k=len(months)) for e in by[m]]
    st = [e for e in S if e['star']]; ns = [e for e in S if not e['star']]
    h = lambda X: sum((not e['whip']) and e['6m'] > 0 for e in X) / len(X)
    if st and ns: diffs.append(h(st) - h(ns))
    heldB.append(h(S))
    mc = list(byc); Sc = [e for m in random.choices(mc, k=len(mc)) for e in byc[m]]; heldC.append(h(Sc))
q = lambda X: (sorted(X)[int(.05*len(X))], sorted(X)[int(.95*len(X))])
print(f"  BEST 'held' 90% interval: {q(heldB)[0]:.0%} .. {q(heldB)[1]:.0%} | CURRENT: {q(heldC)[0]:.0%} .. {q(heldC)[1]:.0%}")
print(f"  STAR minus no-STAR 'held' 90% interval: {q(diffs)[0]:+.0%} .. {q(diffs)[1]:+.0%}  (crosses 0 => not significant)")
print(f"  distinct recovery months: BEST {len(months)}, events {len(J)} => avg {len(J)/len(months):.1f} events per month")
