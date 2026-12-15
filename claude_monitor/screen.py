"""Owner's alert screen (2026-12-10). A STOCK alert is sent only if it passes all 8 conditions (PEG removed by owner 2026-12-14; TTM sales growth rule removed by owner 2026-12-14; GAAP EPS last 12 months > $5 a share 2026-12-14, SEC filings, two methods must agree).
Institutional ownership > 60% removed by the owner 2026-12-11.
ETFs skip the screen. RSI(14) < 50 was dropped by the owner (it blocked 82% of recoveries).
Fail-closed: a condition whose data is missing counts as FAILED ("no data"), never guessed.
Sources: Yahoo quoteSummary + annual timeseries (sector, market cap, PEG, beta, EPS growth next year,
avg volume, ROIC); SEC EDGAR companyfacts for TTM EPS and sales growth (Yahoo quarter-on-year-ago growth if SEC has none).
Definitions approximate Finviz's; they are not Finviz's own numbers."""
import json, time, urllib.request, http.cookiejar
from datetime import date, timedelta
UA = 'Mozilla/5.0'; SEC_UA = {'User-Agent': 'sma-recovery-monitor yerinabena@gmail.com'}
RULES = [('Sector = Technology', 'sector', lambda v: v == 'Technology'),
         ('Market cap > $10B', 'mcap', lambda v: v > 10e9),
         ('EPS growth next year > 10%', 'eps_ny', lambda v: v > 0.10),   # owner 2026-12-11 (was > 0%)
         ('Sales growth next year > 10% OR net margin growth next year > 10%', 'growth_or', lambda v: v),   # owner 2026-12-14 (was sales only)
         ('GAAP EPS (last 12 months) > $5', 'eps_ttm', lambda v: v > 5),   # owner 2026-12-14: level not growth; GAAP diluted, SEC, two-method check (gaap_eps.py)
         ('ROIC > 10%', 'roic', lambda v: v > 0.10),
         ('Beta > 1', 'beta', lambda v: v > 1),
         ('Avg volume > $1M a day', 'dollar_vol', lambda v: v > 1e6)]
_op = None; _crumb = None; _cik = None
def _yahoo():
    global _op, _crumb
    if _op is None:
        _op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); _op.addheaders = [('User-Agent', UA)]
        try: _op.open('https://fc.yahoo.com', timeout=20)
        except Exception: pass
        _crumb = _op.open('https://query1.finance.yahoo.com/v1/test/getcrumb', timeout=20).read().decode()
    return _op, _crumb
def _get(op, u, tries=3):
    for i in range(tries):
        try: return json.load(op.open(u, timeout=30))
        except Exception:
            if i == tries - 1: raise
            time.sleep(2 * (i + 1))
def _raw(d, k):
    v = (d or {}).get(k); return v.get('raw') if isinstance(v, dict) else v
def _sec_ttm_growth(t):
    """TTM growth of diluted EPS and revenue from 10-K/10-Q facts. Returns (eps_g, sales_g) or Nones."""
    global _cik
    try:
        if _cik is None:
            _cik = {v['ticker']: v['cik_str'] for v in json.load(urllib.request.urlopen(urllib.request.Request('https://www.sec.gov/files/company_tickers.json', headers=SEC_UA), timeout=30)).values()}
        if t not in _cik: return None, None
        f = json.load(urllib.request.urlopen(urllib.request.Request(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{_cik[t]:010d}.json', headers=SEC_UA), timeout=60))['facts'].get('us-gaap', {})
    except Exception:
        return None, None
    def series(names, unit):
        best = None
        for n in names:
            rows = [r for r in f.get(n, {}).get('units', {}).get(unit, []) if r.get('form') in ('10-K', '10-Q') and 'start' in r]
            if rows and (best is None or max(r['end'] for r in rows) > max(r['end'] for r in best)): best = rows
        return best or []
    def ttm(rows, end):
        D = lambda s: date.fromisoformat(s)
        by = {}
        for r in rows: by[(r['start'], r['end'])] = r['val']
        E = D(end)
        for (s, e), v in by.items():                       # a full year ending at `end`
            if e == end and 350 <= (E - D(s)).days <= 380: return v
        for (s, e), v in by.items():                       # YTD ending at `end` + prior FY - prior YTD
            if e != end or (E - D(s)).days > 300: continue
            S = D(s); ps, pe = S - timedelta(days=365), E - timedelta(days=365)
            fy = next((v2 for (s2, e2), v2 in by.items() if abs((D(e2) - (S - timedelta(days=1))).days) <= 7 and 350 <= (D(e2) - D(s2)).days <= 380), None)
            py = next((v2 for (s2, e2), v2 in by.items() if abs((D(s2) - ps).days) <= 7 and abs((D(e2) - pe).days) <= 7), None)
            if fy is not None and py is not None: return fy + v - py
        return None
    def growth(rows):
        if not rows: return None
        end = max(r['end'] for r in rows); prev = (date.fromisoformat(end) - timedelta(days=365))
        pend = min({r['end'] for r in rows}, key=lambda e: abs((date.fromisoformat(e) - prev).days))
        if abs((date.fromisoformat(pend) - prev).days) > 10: return None
        a, b = ttm(rows, end), ttm(rows, pend)
        return (a / b - 1) if a is not None and b and b > 0 else None
    import gaap_eps; eps = gaap_eps.ttm(f)
    rev = growth(series(['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'SalesRevenueNet'], 'USD'))
    return eps, rev
def fundamentals(t):
    op, cr = _yahoo(); v = {}
    m = 'assetProfile,summaryDetail,defaultKeyStatistics,financialData,earningsTrend,majorHoldersBreakdown,price'
    j = _get(op, f'https://query2.finance.yahoo.com/v10/finance/quoteSummary/{t}?modules={m}&crumb={cr}')['quoteSummary']['result'][0]
    v['sector'] = (j.get('assetProfile') or {}).get('sector')
    v['mcap'] = _raw(j.get('price'), 'marketCap')
    v['peg'] = _raw(j.get('defaultKeyStatistics'), 'pegRatio')
    v['beta'] = _raw(j.get('summaryDetail'), 'beta')
    v['eps_ny'] = next((_raw(x, 'growth') for x in (j.get('earningsTrend') or {}).get('trend', []) if x.get('period') == '+1y'), None)
    v['sales_ny'] = next((_raw(x.get('revenueEstimate'), 'growth') for x in (j.get('earningsTrend') or {}).get('trend', []) if x.get('period') == '+1y'), None)
    av, px = _raw(j.get('summaryDetail'), 'averageVolume'), _raw(j.get('price'), 'regularMarketPrice')
    v['dollar_vol'] = av * px if av and px else None
    try:
        ts = _get(op, f'https://query2.finance.yahoo.com/ws/fundamentals-timeseries/v1/finance/timeseries/{t}?type=annualEBIT,annualTaxRateForCalcs,annualInvestedCapital&period1=1500000000&period2={int(time.time())}&crumb={cr}')['timeseries']['result']
        last = {r['meta']['type'][0]: [x for x in r.get(r['meta']['type'][0]) or [] if x][-1]['reportedValue']['raw'] for r in ts if [x for x in r.get(r['meta']['type'][0]) or [] if x]}
        v['roic'] = last['annualEBIT'] * (1 - last.get('annualTaxRateForCalcs', 0.21)) / last['annualInvestedCapital'] if last.get('annualInvestedCapital') else None
    except Exception: v['roic'] = None
    eps, rev = _sec_ttm_growth(t); v['src_growth'] = 'SEC TTM'
    if eps is None or rev is None:
        fd = j.get('financialData') or {}; v['src_growth'] = 'Yahoo (latest quarter vs year ago)'
        rev = rev if rev is not None else _raw(fd, 'revenueGrowth')
    y = _raw(j.get('defaultKeyStatistics'), 'trailingEps')   # 3rd check (owner 2026-12-14): SEC vs Yahoo > 25% apart = no data
    if eps is not None and (y is None or abs(eps - y) > 0.25 * abs(y)): eps = None; v['src_growth'] = 'SEC/Yahoo EPS disagree or Yahoo missing'
    v['eps_ttm'], v['sales_ttm'] = eps, rev
    # Net margin growth next year = (1 + EPS growth) / (1 + sales growth) - 1 (analyst consensus, shares assumed flat; owner 2026-12-14)
    v['margin_ny'] = (1 + v['eps_ny']) / (1 + v['sales_ny']) - 1 if v.get('eps_ny') is not None and v.get('sales_ny') is not None and v['sales_ny'] > -1 else None
    v['growth_or'] = True if (v.get('sales_ny') or 0) > 0.10 or (v.get('margin_ny') or 0) > 0.10 else (None if v.get('sales_ny') is None and v.get('margin_ny') is None else False)
    return v
DAILY = {}   # set by callers: engine.LAST_DAILY (ticker -> [(date, close)]); used for the beta fallback
def _beta_from_prices(t):
    """5-year monthly beta vs SPY from our own closes (Yahoo/Finviz method) when Yahoo has no beta."""
    d = DAILY.get(t); m = DAILY.get('SPY') or DAILY.get('VOO') or DAILY.get('VTI')
    if not d or not m: return None
    me = lambda x: [c for _, c in sorted({(dd.year, dd.month): (dd, c) for dd, c in x}.values())]
    a, b = me(d)[-61:], me(m)[-61:]
    n = min(len(a), len(b))
    if n < 37: return None
    a, b = a[-n:], b[-n:]
    ra = [a[i]/a[i-1]-1 for i in range(1, n)]; rb = [b[i]/b[i-1]-1 for i in range(1, n)]
    ma, mb = sum(ra)/len(ra), sum(rb)/len(rb)
    var = sum((y-mb)**2 for y in rb)
    return sum((x-ma)*(y-mb) for x, y in zip(ra, rb)) / var if var else None
def screen(t):
    """{'pass': bool, 'fails': [labels], 'values': {...}}; any error = fail-closed."""
    try:
        v = fundamentals(t)
        if v.get('beta') is None:
            v['beta'] = _beta_from_prices(t); v['src_beta'] = 'own prices (5y monthly vs S&P 500 / total market)' if v['beta'] is not None else None
    except Exception as e: return dict(passed=False, fails=[f'data unavailable ({type(e).__name__})'], values={})
    fails = []
    for label, k, ok in RULES:
        x = v.get(k)
        if x is None: fails.append(f'{label} (no data)')
        elif not ok(x): fails.append(label)
    return dict(passed=not fails, fails=fails, values=v)
_cache = {}
def screen_cached(t):
    if t not in _cache: _cache[t] = screen(t); time.sleep(0.3)
    return _cache[t]
if __name__ == '__main__':
    import engine, sys, pickle
    DAILY.update(pickle.load(open('daily_cache.pkl', 'rb')))
    T = sys.argv[1:] or engine.STK
    P = 0
    for t in T:
        r = screen_cached(t); P += r['passed']
        print(f"{t:6} {'PASS' if r['passed'] else 'fail'}  {'; '.join(r['fails'])[:150]}")
    print(f'passed {P}/{len(T)}')
