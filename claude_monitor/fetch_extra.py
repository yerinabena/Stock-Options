"""Zero-cost extra data: Yahoo daily volume + SEC EDGAR quarterly revenue."""
import json, time, urllib.request, pickle
from datetime import datetime, timedelta, timezone
from engine import ETF, STK
E0 = datetime(1970, 1, 1, tzinfo=timezone.utc)
UA_Y = {"User-Agent": "Mozilla/5.0"}
UA_SEC = {"User-Agent": "sma-recovery-monitor research-script", "Accept-Encoding": "identity"}
def get(u, h):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=60))
        except Exception as e: err = e; time.sleep(1.5)
    raise err
vol = {}
for t in ETF + STK:
    r = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=0&period2={int(time.time())}&interval=1d", UA_Y)['chart']['result'][0]
    q = r['indicators']['quote'][0]
    vol[t] = [((E0 + timedelta(seconds=s)).date(), v) for s, v, c in zip(r['timestamp'], q['volume'], q['close']) if c and v is not None]
print('volume series', len(vol), 'e.g. AAPL last', vol['AAPL'][-1])
rev = {}; status = {}
try:
    m = get("https://www.sec.gov/files/company_tickers.json", UA_SEC)
    cik = {v['ticker']: str(v['cik_str']).zfill(10) for v in m.values()}
    for t in STK:
        if t not in cik: status[t] = 'no CIK (foreign/ADR)'; continue
        time.sleep(0.15)  # SEC fair-access: < 10 req/s
        try: f = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik[t]}.json", UA_SEC)
        except Exception as e: status[t] = f'fetch failed {e}'; continue
        g = f.get('facts', {}).get('us-gaap', {}); best = []
        for tag in ('RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenues', 'SalesRevenueNet', 'RevenueFromContractWithCustomerIncludingAssessedTax'):
            for x in g.get(tag, {}).get('units', {}).get('USD', []):
                if x.get('frame', '').count('Q') == 1 and len(x['frame']) == 8:   # quarterly frame CY2023Q2
                    best.append((x['frame'], x['val'], x['filed']))
        q = {}
        for fr, v, fd in best:
            if fr not in q or fd < q[fr][1]: q[fr] = (v, fd)       # first-filed value (no look-ahead from restatements)
        rev[t] = q; status[t] = f'{len(q)} quarters' if q else 'no quarterly revenue tags'
except Exception as e:
    print('SEC EDGAR unavailable:', e)
pickle.dump({'vol': vol, 'rev': rev, 'status': status}, open('extra_cache.pkl', 'wb'))
ok = [t for t in STK if rev.get(t)]
print('EDGAR revenue for', len(ok), 'of', len(STK), 'stocks; missing:', {t: status.get(t) for t in STK if not rev.get(t)})
