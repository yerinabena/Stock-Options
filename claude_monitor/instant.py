"""Instant recovery alert: run after the US close on Fridays and month-end days.
Writes instant.json / instant.html ONLY if a recovery was confirmed on today's close (either rule set)."""
import json, html, os
from datetime import datetime, timezone
from engine import run_all, ETF, STK, UNVERIFIED
LEDGERS = [('A1', 'ETFs · 50-month SMA', ETF, '50m'), ('A2', 'ETFs · 20-month SMA', ETF, '20m'), ('A3', 'ETFs · 200-week SMA', ETF, '200w'),
           ('B1', 'Stocks · 20-month SMA', STK, '20m'), ('B2', 'Stocks · 50-month SMA', STK, '50m'), ('B3', 'Stocks · 200-week SMA', STK, '200w')]
from engine import market_today
today = market_today()
for f in ('instant.json', 'instant.html', 'instant_warning.html'):
    if os.path.exists(f): os.remove(f)
res = run_all(); hits = []
import engine, selftest
print(selftest.run(res, engine.LAST_DAILY))
for rn in ('current', 'best'):
    for code, title, tks, k in LEDGERS:
        for t in tks:
            if t not in res: continue
            for e in res[t][rn][k]:
                if e['rec'] == today:
                    hits.append(dict(rule=rn, ledger=code, title=title, ticker=t, star=e.get('star'), date=str(e['date']),
                                     first_above=str(e['first_above']), rec=str(e['rec']), recgap=e['recgap'], deep=e['deep'], deepd=str(e['deepd']), rs=e.get('rs'),
                                     ma200=e.get('ma200'), ch6=e.get('ch6')))
import engine as _eng
stale = [t for t in res if res[t]['last'] != str(today)]
if os.path.exists('instant_warning.html'): os.remove('instant_warning.html')
if today.weekday() < 5 and len(stale) > len(res) * 0.2:
    open('instant_warning.html', 'w', encoding='utf-8').write(
        f"<h2>⚠️ Instant recovery check could not run on today's close — {today}</h2><p>{len(stale)} of {len(res)} tickers have no close for today yet "
        "(data not posted, or a market holiday). Any recovery confirmed today will appear in Saturday's weekly report.</p>")
if _eng.PROBLEMS: print('data problems:', _eng.PROBLEMS)
print(json.dumps({'date': str(today), 'confirmed_today': len(hits), 'tickers': sorted({(h['ticker'], h['ledger'], h['rule'].upper()) for h in hits})}))
if hits:
    import alertlog
    alertlog.append([dict(kind='recovery', rule=h['rule'], ledger=h['ledger'], ticker=h['ticker'], ref_date=h['rec'], star=h['star'], ma200=h['ma200'], ch6=h['ch6'],
                          price=next((c for dd, c in _eng.LAST_DAILY[h['ticker']] if str(dd) == h['rec']), None), via='instant') for h in hits], today)
    json.dump(hits, open('instant.json', 'w'), indent=1)
    pc = lambda x: f"{x*100:+.1f}%"
    rows = ''.join(f"<tr><td>{h['rule'].upper()}</td><td>{h['ledger']} {h['title']}</td><td>{'⭐ ' if h['star'] else ''}{h['ticker']}{' ⚠ UNVERIFIED' if h['ticker'] in UNVERIFIED else ''}</td>"
                   f"<td>{h['date']}</td><td>{pc(h['deep'])} ({h['deepd']})</td><td>{h['first_above']}</td><td><b>{h['rec']}</b> ({pc(h['recgap'])})</td>"
                   f"<td>{pc(h['rs']) if h['rs'] is not None else 'n/a'}</td>"
                   f"<td>{'yes' if h['ma200'] else 'no' if h['ma200'] is False else 'n/a'}</td><td>{pc(h['ch6']) if h['ch6'] is not None else 'n/a'}</td>"
                   f"<td>{'—' if h['ma200'] is None or h['ch6'] is None else '✅ PASS' if h['ma200'] and h['ch6'] > 0 else '⚠️ BOTH NEGATIVE' if not h['ma200'] and h['ch6'] <= 0 else 'mixed'}</td></tr>" for h in hits)
    open('instant.html', 'w', encoding='utf-8').write(
        f"<h2>✅ Recovery confirmed on today's close — {today}</h2>"
        "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>Rule</th><th>List</th><th>Ticker</th><th>Slid below</th><th>Deepest</th>"
        "<th>First close above</th><th>Recovery confirmed (margin)</th><th>Beat market 6m</th><th>Above 200-day MA</th><th>6-month change</th><th>Both tags</th></tr>" + rows + "</table>"
        "<p>Confirmed on a completed close (month-end for 20/50-month lists, Friday for 200-week). ⭐ = closed ≥5% above the SMA and beat VTI over 6 months "
        "(in-sample: fell back within 3 months 20% vs 41% unstarred; no evidence of better 12-month returns). Tags are information only (backtest: 86-87% higher at 12 months vs 83% for all recoveries; within noise, tracked live). It will also appear in Saturday's weekly report. "
        "Signal history only, not investment advice.</p>")
