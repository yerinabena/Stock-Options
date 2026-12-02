"""Independent SMA episode engine (Claude). Uses only the written rules; no repo code."""
import json, urllib.request, sys, time
from datetime import date, datetime, timedelta, timezone
ETF=['XLP','RSP','SOXX','QQQ','ACWI','VTI','XLK','SPYM','XLV','XLI']
STK=['AAPL','ADBE','ADI','ADSK','ALAB','AMAT','AMD','ANET','APH','ASTS','AVGO','CDNS','CIEN','COHR','CRM','CRWD','CRWV','CSCO','DDOG','DELL','ENTG','FFIV','FICO','FLEX','FROG','FSLR','FTNT','FTV','GEN','GLW','GWRE','HPE','HPQ','IBM','INTC','IONQ','IOT','JBL','KEYS','KLAC','LFUS','LITE','LRCX','LSCC','MCHP','MDB','MKSI','MPWR','MRVL','MSFT','MSTR','MTSI','MU','NET','NOW','NTAP','NTSK','NVDA','NXT','ON','ORCL','P','PLTR','Q','QCOM','RBRK','SITM','SKHY','SMCI','SMTC','SNDK','SNOW','SNPS','SNX','SSNC','STX','SWKS','TEAM','TER','TOST','TRMB','TSM','TWLO','TXN','U','UBER','VSAT','WDAY','WDC','XYZ','ZBRA']
# Single-source tickers whose SMA could not be confirmed by a second source (audit 2026-12-02)
UNVERIFIED={'SNDK'}
START=date(2018,1,1)
EPOCH=datetime(1970,1,1,tzinfo=timezone.utc)
VOLUME = {}  # ticker -> [(date, daily volume)], filled by fetch()
def fetch(t):
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=0&period2={int(time.time())}&interval=1d"
    for i in range(3):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))['chart']['result'][0]
            out={}
            q=r['indicators']['quote'][0]; vv={}
            for s,c,v in zip(r['timestamp'],q['close'],q.get('volume') or [None]*len(q['close'])):
                if c is not None:
                    dd=(EPOCH+timedelta(seconds=s)).date(); out[dd]=c
                    if v is not None: vv[dd]=v
            VOLUME[t]=sorted(vv.items())
            return sorted(out.items())
        except Exception as e: err=e; time.sleep(2)
    raise err
def period_ends(daily,key):
    last={}
    for d,c in daily: last[key(d)]=(d,c)
    return [last[k] for k in sorted(last)]
# Alert rules (simulation 2026-12-02, approved by owner): (depth, min_bars, min_span_days, confirm_closes)
RULES = {'20m': (-0.02, 2, 30, 2), '50m': (-0.01, 2, 30, 2), '200w': (-0.02, 3, 0, 8)}
CURRENT_RULES = {'20m': (-0.01, 2, 60, 1), '50m': (-0.01, 2, 60, 1), '200w': (-0.01, 2, 60, 1)}
# Owner asked (2026-12-02) to run both side by side before switching.
RULESETS = {'current': CURRENT_RULES, 'best': RULES}


def episodes(bars, n, min_bars, min_span, complete_upto, pending=None, depth=-0.01, confirm=1):
    """De-noised SMA episodes.
    An episode starts when a completed close falls below its SMA (prior close at/above) and lasts until
    `confirm` consecutive completed closes are back at/above the SMA (the confirmed recovery). Dips during an
    unconfirmed bounce stay in the same episode. qdate = bar on which the episode first met the rule
    (depth <= `depth` or >= `min_bars` bars below, and span >= `min_span` days). Daily tier (min_bars >= 4):
    >= min_bars bars below and span >= min_span. Unqualified, unrecovered crossings go to `pending`."""
    bars = [b for b in bars if b[0] <= complete_upto]
    cl = [c for _, c in bars]; out = []
    sma = [None] * len(bars); s = sum(cl[:n - 1]) if len(cl) >= n else 0
    for j in range(n - 1, len(cl)):
        s += cl[j]; sma[j] = s / n; s -= cl[j - n + 1]
    daily = min_bars >= 4
    def meets(dp, nbars, span):
        if daily: return nbars >= min_bars and span >= min_span
        return (dp <= depth or nbars >= min_bars) and span >= min_span
    j = n
    while j < len(bars):
        if sma[j - 1] and sma[j] and cl[j - 1] >= sma[j - 1] and cl[j] < sma[j]:
            k = j
            while k < len(bars) and cl[k] < sma[k]: k += 1            # first close back above
            r = k
            while r < len(bars) and not all(r + q < len(bars) and cl[r + q] >= sma[r + q] for q in range(confirm)):
                r += 1
            ri = r + confirm - 1 if r < len(bars) else None           # confirmed recovery bar
            stop = ri if ri is not None else len(bars)
            deep = (0.0, bars[j][0]); nb = 0; qdate = None
            for x in range(j, stop):
                if cl[x] < sma[x]:
                    nb += 1; deep = min(deep, (cl[x] / sma[x] - 1, bars[x][0]))
                if qdate is None and meets(deep[0], nb, (bars[x][0] - bars[j][0]).days): qdate = bars[x][0]
            rec = bars[ri] if ri is not None else None
            end = rec[0] if rec else bars[-1][0]; span = (end - bars[j][0]).days
            if qdate is None and rec and meets(deep[0], nb, span): qdate = rec[0]
            row = dict(date=bars[j][0], close=cl[j], sma=sma[j], gap=cl[j] / sma[j] - 1, bars=nb, span=span,
                       first_above=bars[k][0] if k < len(bars) else None,
                       rec=rec[0] if rec else None, recgap=(rec[1] / sma[ri] - 1) if rec else None,
                       deep=deep[0], deepd=deep[1], qdate=qdate)
            if bars[j][0] >= START:
                if qdate: out.append(row)
                elif pending is not None and not rec: pending.append(row)
            j = (ri + 1) if ri is not None else len(bars)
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
    res = {}; daily_all = {}
    for t in ETF + STK:
        d = fetch(t); daily_all[t] = d
        m = period_ends(d, lambda x: (x.year, x.month))
        w = period_ends(d, lambda x: x.isocalendar()[:2])
        # completed bars: drop the current (unfinished) month / ISO week
        # A period is complete once its last trading day has closed. Runs happen after the US close
        # (22:30 UTC), so a bar dated today is the final close. Month: no weekday left in the month.
        closed_today = d[-1][0] == now
        month_done = closed_today and all((now + timedelta(days=k)).month != now.month or (now + timedelta(days=k)).weekday() >= 5 for k in range(1, 4))
        lme = m[-2][0] if ((m[-1][0].year, m[-1][0].month) == (now.year, now.month) and not month_done) else m[-1][0]
        # the current ISO week is complete once Friday has closed (run on Sat/Sun)
        week_done = now.weekday() >= 5 or (closed_today and now.weekday() == 4)
        lwe = w[-2][0] if (w[-1][0].isocalendar()[:2] == now.isocalendar()[:2] and not week_done) else w[-1][0]
        res[t] = {'50d': episodes(d, 50, 4, 4, d[-1][0]), 'last': str(d[-1][0]),
                  'last_month_end': str(lme), 'last_week_end': str(lwe)}
        for rname, rules in RULESETS.items():
            pend = {'50m': [], '20m': [], '200w': []}
            def led(bars, n, key, upto):
                dp, mb, sp, cf = rules[key]
                return episodes(bars, n, mb, sp, upto, pend[key], depth=dp, confirm=cf)
            res[t][rname] = {'50m': led(m, 50, '50m', lme), '20m': led(m, 20, '20m', lme),
                             '200w': led(w, 200, '200w', lwe), 'pending': pend}
        res[t].update({
                  'live': live_status(d, m, w)})
    annotate_quality(res, daily_all)
    return res


def _close_on(d, t):
    v = None
    for dd, c in d:
        if dd > t: break
        v = c
    return v


def annotate_quality(res, daily_all):
    """Add star / rs / margin / vol_ratio to every episode row (both rule sets).
    STAR (filter study 2026-12-02): recovery closed >= 5% above the SMA AND the stock beat VTI over the
    prior 6 months. Cut failures 9-16% on all three lists. Volume ratio is informational only."""
    vti = daily_all.get('VTI')
    for t, r in res.items():
        d = daily_all[t]; vol = dict(VOLUME.get(t, []))
        for rn in RULESETS:
            for key in ('20m', '50m', '200w'):
                for e in r[rn][key] + r[rn]['pending'][key]:
                    ref = e['rec'] or d[-1][0]; b0 = ref - timedelta(days=182)
                    s0, s1 = _close_on(d, b0), _close_on(d, ref)
                    rs = None
                    if vti and s0 and _close_on(vti, b0):
                        rs = (s1 / s0) - (_close_on(vti, ref) / _close_on(vti, b0))
                    e['rs'] = rs
                    e['star'] = bool(e['rec'] and e['recgap'] is not None and e['recgap'] >= 0.05 and rs is not None and rs > 0)
                    # volume: avg daily volume over the 30 days to ref vs the 120 days before the episode began
                    recent = [v for dd, v in vol.items() if ref - timedelta(days=30) < dd <= ref]
                    before = [v for dd, v in vol.items() if e['date'] - timedelta(days=120) <= dd < e['date']]
                    e['vol_ratio'] = (sum(recent) / len(recent)) / (sum(before) / len(before)) if recent and before and sum(before) else None


if __name__ == "__main__":
    res = run_all()
    json.dump(res, open('results.json', 'w'), default=str, indent=0)
    print({rn: {k: sum(len(r[rn][k]) for r in res.values()) for k in ('50m', '20m', '200w')} for rn in RULESETS})
