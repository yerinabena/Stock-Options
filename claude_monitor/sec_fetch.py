import json, time, os, urllib.request, engine
UA = {'User-Agent': 'sma-recovery-monitor yerinabena@gmail.com'}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
os.makedirs('sec', exist_ok=True)
m = {v['ticker']: v['cik_str'] for v in get('https://www.sec.gov/files/company_tickers.json').values()}
miss = []
for t in engine.STK:
    f = f'sec/{t}.json'
    if os.path.exists(f): continue
    if t not in m: miss.append(t); continue
    try:
        json.dump(get(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{m[t]:010d}.json'), open(f, 'w'))
    except Exception as e: miss.append(f'{t}:{e}')
    time.sleep(0.15)
print('fetched', len(os.listdir('sec')), 'missing', miss)
