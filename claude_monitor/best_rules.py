"""Episode ledgers 2018 to date under the simulation's best rules (per ledger)."""
import pickle, json, html
from datetime import date
from engine import period_ends, ETF, STK, UNVERIFIED
data = pickle.load(open('daily_cache.pkl', 'rb'))
LME, LWE, START = date(2026, 11, 30), date(2026, 11, 27), date(2018, 1, 1)
BEST = {'20m': dict(n=20, depth=-0.02, minb=2, span=30, confirm=2),
        '50m': dict(n=50, depth=-0.01, minb=2, span=30, confirm=2),
        '200w': dict(n=200, depth=-0.02, minb=3, span=0, confirm=2)}
def sma_series(cl, n):
    out = [None]*len(cl); s = 0.0
    for i, c in enumerate(cl):
        s += c
        if i >= n: s -= cl[i-n]
        if i >= n-1: out[i] = s/n
    return out
def eps(bars, n, depth, minb, span, confirm, upto):
    bars = [b for b in bars if b[0] <= upto]; cl = [c for _, c in bars]; sma = sma_series(cl, n); out = []; j = n
    while j < len(bars):
        if sma[j-1] and cl[j-1] >= sma[j-1] and cl[j] < sma[j]:
            k = j
            while k < len(bars) and cl[k] < sma[k]: k += 1          # first close back above
            r = k
            while r < len(bars) and not all(r+q < len(bars) and cl[r+q] >= sma[r+q] for q in range(confirm)): r += 1
            ri = r+confirm-1 if r < len(bars) else None             # confirmed recovery bar
            stop = ri if ri is not None else len(bars)
            below = [x for x in range(j, stop) if cl[x] < sma[x]]
            deep = min((cl[x]/sma[x]-1, bars[x][0]) for x in below)
            end = bars[ri][0] if ri is not None else bars[-1][0]
            sp = (end - bars[j][0]).days; nb = len(below)
            if bars[j][0] >= START and (deep[0] <= depth or nb >= minb) and sp >= span:
                out.append(dict(date=bars[j][0], close=cl[j], sma=sma[j], gap=cl[j]/sma[j]-1, bars=nb, span=sp,
                    first_above=bars[k][0] if k < len(bars) else None,
                    rec=bars[ri][0] if ri is not None else None, recgap=cl[ri]/sma[ri]-1 if ri is not None else None,
                    deep=deep[0], deepd=deep[1]))
            j = (ri + 1) if ri is not None else len(bars)
        else: j += 1
    return out
pre = {t: {'m': period_ends(d, lambda x: (x.year, x.month)), 'w': period_ends(d, lambda x: x.isocalendar()[:2])} for t, d in data.items()}
LED = [('A1', 'ETFs · 50-month SMA', ETF, '50m'), ('A2', 'ETFs · 20-month SMA', ETF, '20m'), ('A3', 'ETFs · 200-week SMA', ETF, '200w'),
       ('B1', 'Stocks · 20-month SMA', STK, '20m'), ('B2', 'Stocks · 50-month SMA', STK, '50m'), ('B3', 'Stocks · 200-week SMA', STK, '200w')]
pc = lambda x: f"{x*100:+.2f}%".replace('-', '−')
res = {}; md = []; hb = []
for code, title, tks, k in LED:
    p = BEST[k]; rows = []
    for t in tks:
        bars = pre[t]['w'] if k == '200w' else pre[t]['m']
        for e in eps(bars, p['n'], p['depth'], p['minb'], p['span'], p['confirm'], LWE if k == '200w' else LME):
            rows.append((t, e))
    rows.sort(key=lambda x: (x[0], x[1]['date']))
    res[code] = len(rows)
    unit = 'Weeks' if k == '200w' else 'Months'
    hdr = ['#', 'Ticker', 'Slid below', 'Close', 'SMA', 'Gap', unit, 'Span', 'First close above', 'Recovery confirmed (2nd close) & margin', 'Deepest']
    body = []
    for i, (t, e) in enumerate(rows, 1):
        body.append([str(i), t + (' ⚠UNVERIFIED' if t in UNVERIFIED else ''), e['date'].strftime('%a %Y-%m-%d'), f"{e['close']:.2f}", f"{e['sma']:.2f}", pc(e['gap']),
                     str(e['bars']), f"{e['span']} d" + ('' if e['rec'] else ' so far'), str(e['first_above'] or '—'),
                     f"{e['rec']} ({pc(e['recgap'])})" if e['rec'] else 'ONGOING', f"{pc(e['deep'])} ({e['deepd']})"])
    hb.append(f"<h3>{code}. {title} — {len(rows)} episodes</h3><table border=1 cellpadding=4 style='border-collapse:collapse;font-size:12px'><tr>" + ''.join(f'<th>{h}</th>' for h in hdr) + '</tr>' +
              ''.join('<tr>' + ''.join(f'<td>{html.escape(c)}</td>' for c in r) + '</tr>' for r in body) + '</table>')
    md.append(f"\n### {code}. {title} — {len(rows)} episodes\n\n| " + ' | '.join(hdr) + ' |\n|' + '---|'*len(hdr) + '\n' + '\n'.join('| ' + ' | '.join(r) + ' |' for r in body))
rule = ("<p><b>Best rules (simulation 2026-12-02):</b> 20-month: drop ≤ −2% or ≥2 bars below, span ≥30 days, recovery = 2 consecutive month-end closes above. "
        "50-month: ≤ −1% or ≥2 bars, ≥30 days, 2 closes. 200-week: ≤ −2% or ≥3 bars, no minimum span, 2 consecutive Friday closes. Completed bars only (month-ends to 2026-11-30, week-ends to 2026-11-27).</p>")
open('best_rules_report.html', 'w', encoding='utf-8').write("<!doctype html><meta charset=utf-8><title>SMA episodes — best rules 2018 to date</title><body style='font-family:Segoe UI,Arial'><h2>SMA episode ledgers 2018 to date — best rules</h2>" + rule + ''.join(hb) + '</body>')
open('best_rules_report.md', 'w', encoding='utf-8').write('# SMA episode ledgers 2018 to date — best rules\n' + '\n'.join(md))
print(res)
