"""Independent SMA episode engine (Claude). Uses only the written rules; no repo code."""
import json, urllib.request, sys, time
from datetime import date, datetime, timedelta, timezone
ETF=['XLP','RSP','SOXX','QQQ','ACWI','VTI','XLK','SPYM','XLV','XLI']
STK=['AAPL','ADBE','ADI','ADSK','ALAB','AMAT','AMD','ANET','APH','ASTS','AVGO','CDNS','CIEN','COHR','CRM','CRWD','CRWV','CSCO','DDOG','DELL','ENTG','FFIV','FICO','FLEX','FROG','FSLR','FTNT','FTV','GEN','GLW','GWRE','HPE','HPQ','IBM','INTC','IONQ','IOT','JBL','KEYS','KLAC','LFUS','LITE','LRCX','LSCC','MCHP','MDB','MKSI','MPWR','MRVL','MSFT','MSTR','MTSI','MU','NET','NOW','NTAP','NTSK','NVDA','NXT','ON','ORCL','P','PLTR','Q','QCOM','RBRK','SITM','SKHY','SMCI','SMTC','SNDK','SNOW','SNPS','SNX','SSNC','STX','SWKS','TEAM','TER','TOST','TRMB','TSM','TWLO','TXN','U','UBER','VSAT','WDAY','WDC','XYZ','ZBRA']
# Single-source tickers whose SMA could not be confirmed by a second source (audit 2026-12-02)
UNVERIFIED={'SNDK'}
START=date(2018,1,1)
EPOCH=datetime(1970,1,1,tzinfo=timezone.utc)
def fetch(t):
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=0&period2={int(time.time())}&interval=1d"
    for i in range(3):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))['chart']['result'][0]
            out={}
            for s,c in zip(r['timestamp'],r['indicators']['quote'][0]['close']):
                if c is not None: out[(EPOCH+timedelta(seconds=s)).date()]=c
            return sorted(out.items())
        except Exception as e: err=e; time.sleep(2)
    raise err
def period_ends(daily,key):
    last={}
    for d,c in daily: last[key(d)]=(d,c)
    return [last[k] for k in sorted(last)]
def episodes(bars, n, min_bars, min_span, complete_upto, pending=None):
    """De-noised SMA episodes. Each has qdate = the bar on which it first met the rule.
    If a list is passed as `pending`, crossings that have not (yet) qualified are appended to it."""
    bars = [b for b in bars if b[0] <= complete_upto]
    cl = [c for _, c in bars]; out = []
    sma = [None] * len(bars); s = sum(cl[:n - 1]) if len(cl) >= n else 0
    for j in range(n - 1, len(cl)):
        s += cl[j]; sma[j] = s / n; s -= cl[j - n + 1]
    def meets(depth, nbars, span):
        if min_bars == 2: return (depth <= -0.01 or nbars >= 2) and span >= min_span
        return nbars >= min_bars and span >= min_span
    j = n
    while j < len(bars):
        if sma[j - 1] and sma[j] and cl[j - 1] >= sma[j - 1] and cl[j] < sma[j]:
            k = j; deep = (cl[j] / sma[j] - 1, bars[j][0]); qdate = None
            while k < len(bars) and cl[k] < sma[k]:
                deep = min(deep, (cl[k] / sma[k] - 1, bars[k][0]))
                if qdate is None and meets(deep[0], k - j + 1, (bars[k][0] - bars[j][0]).days): qdate = bars[k][0]
                k += 1
            rec = bars[k] if k < len(bars) else None
            nb = k - j; end = rec[0] if rec else bars[-1][0]; span = (end - bars[j][0]).days
            if qdate is None and rec and meets(deep[0], nb, span): qdate = rec[0]
            row = dict(date=bars[j][0], close=cl[j], sma=sma[j], gap=cl[j] / sma[j] - 1, bars=nb, span=span,
                       rec=rec[0] if rec else None, recgap=(rec[1] / sma[k] - 1) if rec else None,
                       deep=deep[0], deepd=deep[1], qdate=qdate)
            if bars[j][0] >= START:
                if qdate: out.append(row)
                elif pending is not None and not rec: pending.append(row)
            j = k
        else:
            j += 1
    return out


def live_status(d, m, w):
    """Latest price vs SMAs that include the current unfinished bar (finviz-style). Informational only:
    alerts still require a completed bar."""
    px = d[-1][1]; out = {'price': px, 'date': str(d[-1][0])}
    for key, bars, n in (('20m', m, 20), ('50m', m, 50), ('200w', w, 200)):
        cl = [c for _, c in bars]
        if len(cl) >= n:
            sma = sum(cl[-n:]) / n
            out[key] = {'sma': sma, 'above': px >= sma, 'gap': px / sma - 1}
    return out


def run_all():
    """Compute every ledger for every ticker using completed bars only."""
    now = datetime.now(timezone.utc).date()
    res = {}
    for t in ETF + STK:
        d = fetch(t)
        m = period_ends(d, lambda x: (x.year, x.month))
        w = period_ends(d, lambda x: x.isocalendar()[:2])
        # completed bars: drop the current (unfinished) month / ISO week
        lme = m[-2][0] if (m[-1][0].year, m[-1][0].month) == (now.year, now.month) else m[-1][0]
        # the current ISO week is complete once Friday has closed (run on Sat/Sun)
        lwe = w[-2][0] if (w[-1][0].isocalendar()[:2] == now.isocalendar()[:2] and now.weekday() < 5) else w[-1][0]
        pend = {'50m': [], '20m': [], '200w': []}
        res[t] = {'50m': episodes(m, 50, 2, 60, lme, pend['50m']), '20m': episodes(m, 20, 2, 60, lme, pend['20m']),
                  '200w': episodes(w, 200, 2, 60, lwe, pend['200w']), 'pending': pend, '50d': episodes(d, 50, 4, 4, d[-1][0]),
                  'last': str(d[-1][0]), 'last_month_end': str(lme), 'last_week_end': str(lwe),
                  'live': live_status(d, m, w)}
    return res


if __name__ == "__main__":
    res = run_all()
    json.dump(res, open('results.json', 'w'), default=str, indent=0)
    print({t: {k: len(v) for k, v in r.items() if isinstance(v, list)} for t, r in res.items()})
