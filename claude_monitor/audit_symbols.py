"""Forensic audit: identity + finviz cross-check + data quality for new symbols."""
import json, time, urllib.request, sys
from datetime import datetime, timedelta, timezone
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
def get(t):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=0&period2={int(time.time())}&interval=1d"
    for i in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))['chart']['result'][0]
        except Exception as e:
            err = e; time.sleep(2)
    raise err
rows = [l.rstrip('\n').split('\t') for l in open('finviz_screens.tsv')]
out = []
for t, f20, f50, f200, flast in rows:
    rec = dict(ticker=t)
    try:
        r = get(t); m = r['meta']
        rec.update(name=m.get('longName') or m.get('shortName'), type=m.get('instrumentType'), exch=m.get('fullExchangeName'), currency=m.get('currency'))
        d = {}
        for s, c in zip(r['timestamp'], r['indicators']['quote'][0]['close']):
            if c is not None and c > 0: d[(EPOCH + timedelta(seconds=s)).date()] = c
        days = sorted(d.items())
        rec['first'] = str(days[0][0]); rec['last_date'] = str(days[-1][0]); rec['last'] = round(days[-1][1], 2)
        rec['n_days'] = len(days)
        gaps = [(days[i][0] - days[i-1][0]).days for i in range(1, len(days))]
        rec['max_gap_days'] = max(gaps) if gaps else None
        # month-end closes incl. current month (finviz style)
        me = {}
        for dt, c in days: me[(dt.year, dt.month)] = c
        cl = [me[k] for k in sorted(me)]
        rec['months'] = len(cl)
        chk = []
        for n, fv in ((20, f20), (50, f50), (200, f200)):
            mine = round(sum(cl[-n:]) / n, 2) if len(cl) >= n else None
            rec[f'sma{n}'] = mine
            if fv == '-':
                chk.append('ok' if mine is None else f'sma{n}: finviz none, mine {mine}')
            elif mine is None:
                chk.append(f'sma{n}: finviz {fv}, mine none')
            else:
                dev = abs(mine - float(fv)) / float(fv)
                tol = 0.01 if float(fv) < 1000 else 0.005 + 10 / float(fv)   # finviz abbreviates 1.27K
                chk.append('ok' if dev <= max(tol, 0.01) else f'sma{n}: finviz {fv} vs mine {mine} ({dev:.1%})')
        lastdev = abs(rec['last'] - float(flast)) / float(flast)
        chk.append('ok' if lastdev <= 0.02 else f'last: finviz {flast} vs yahoo {rec["last"]} ({lastdev:.1%})')
        rec['issues'] = [c for c in chk if c != 'ok']
    except Exception as e:
        rec['issues'] = [f'FETCH FAILED: {e}']
    out.append(rec)
json.dump(out, open('symbol_audit.json', 'w'), indent=1)
bad = [r for r in out if r['issues']]
print(f"audited {len(out)}; clean {len(out)-len(bad)}; flagged {len(bad)}")
for r in bad: print(r['ticker'], '|', r.get('name'), '|', r.get('type'), '|', '; '.join(r['issues']))
