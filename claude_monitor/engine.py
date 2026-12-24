"""Independent SMA episode engine (Claude). Uses only the written rules; no repo code."""
import json, urllib.request, sys, time
from datetime import date, datetime, timedelta, timezone
ETF=['XLP','RSP','SOXX','QQQ','ACWI','VTI','XLK','SPYM','XLV','XLI','SPY','VOO']
BROAD=['SPY','VOO','SPYM','VTI','QQQ','RSP','ACWI']   # broad-market ETFs (owner focus 2026-12-03)
STK=['AAPL','ADBE','ADI','ADSK','ALAB','AMAT','AMD','ANET','APH','ASTS','AVGO','CDNS','CIEN','COHR','CRM','CRWD','CRWV','CSCO','DDOG','DELL','ENTG','FFIV','FICO','FLEX','FROG','FSLR','FTNT','FTV','GEN','GLW','GWRE','HPE','HPQ','IBM','INTC','IONQ','IOT','JBL','KEYS','KLAC','LFUS','LITE','LRCX','LSCC','MCHP','MDB','MKSI','MPWR','MRVL','MSFT','MSTR','MTSI','MU','NET','NOW','NTAP','NTSK','NVDA','NXT','ON','ORCL','P','PLTR','Q','QCOM','RBRK','SITM','SKHY','SMCI','SMTC','SNDK','SNOW','SNPS','SNX','SSNC','STX','SWKS','TEAM','TER','TOST','TRMB','TSM','TWLO','TXN','U','UBER','VSAT','WDAY','WDC','XYZ','ZBRA']
# Single-source tickers whose SMA could not be confirmed by a second source (audit 2026-12-02)
UNVERIFIED={'SNDK'}
START=date(2018,1,1)
EPOCH=datetime(1970,1,1,tzinfo=timezone.utc)
LOWS = {}    # ticker -> [(date, daily low)], filled by fetch()
VOLUME = {}  # ticker -> [(date, daily volume)], filled by fetch()
def fetch(t):
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=0&period2={int(time.time())}&interval=1d"
    for i in range(3):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))['chart']['result'][0]
            out={}
            q=r['indicators']['quote'][0]; vv={}; ll={}
            for s,c,v,lo in zip(r['timestamp'],q['close'],q.get('volume') or [None]*len(q['close']),q.get('low') or [None]*len(q['close'])):
                if c is not None:
                    dd=(EPOCH+timedelta(seconds=s)).date(); out[dd]=c
                    if v is not None: vv[dd]=v
                    if lo is not None: ll[dd]=lo
            VOLUME[t]=sorted(vv.items()); LOWS[t]=sorted(ll.items())
            return sorted(out.items())
        except Exception as e: err=e; time.sleep(2)
    raise err
def period_ends(daily,key):
    last={}
    for d,c in daily: last[key(d)]=(d,c)
    return [last[k] for k in sorted(last)]
# Alert rules (simulation 2026-12-02, approved by owner): (depth, min_bars, min_span_days, confirm_closes)
RULES = {'20m': (-0.02, 2, 30, 2), '50m': (-0.01, 2, 30, 2), '200w': (-0.02, 3, 0, 4)}   # 200w BEST = 14-day bars, 100-bar SMA (owner 2026-12-03)
BIWEEK_EPOCH = date(1970, 1, 5)   # Monday; 14-day buckets = (date - epoch).days // 14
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


LAST_DAILY = {}
PROBLEMS = {}   # ticker -> reason it was skipped/quarantined this run (shown in every email)


def sanity_issue(t, d, now):
    """Data guard. Returns a reason string if this ticker's data must not be trusted this run.
    - stale: last close older than 6 calendar days (delisted, renamed or feed stopped)
    - spike: a one-day move of >=45% that reverses >=30% the next day within the last 2 years (bad tick)
    - non-positive or missing closes."""
    if not d: return 'no data'
    if any(c is None or c <= 0 for _, c in d[-600:]): return 'non-positive close in recent data'
    if (now - d[-1][0]).days > 6: return f'stale data: last close {d[-1][0]}'
    recent = [x for x in d if x[0] >= now - timedelta(days=730)]
    for i in range(1, len(recent) - 1):
        r1 = recent[i][1] / recent[i-1][1] - 1; r2 = recent[i+1][1] / recent[i][1] - 1
        if abs(r1) >= 0.45 and abs(r2) >= 0.30 and (r1 > 0) != (r2 > 0):
            return f'price spike {recent[i][0]} ({r1:+.0%} then {r2:+.0%}): likely bad tick'
    return None


def market_today():
    """Today's date in New York (the market's calendar), not UTC."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo('America/New_York')).date()
    except Exception:
        return (datetime.now(timezone.utc) - timedelta(hours=5)).date()


def _weekdays_left(now, same_period):
    """Trading days left after `now` in the current period (NYSE holidays excluded; fix 2026-12-24)."""
    from nyse_cal import trading_days_left_in
    return trading_days_left_in(now, same_period)


def proximity(d, m, w, lme, lwe, now):
    """Leading view per SMA: exact close needed at the end of the CURRENT open period to be at/above the SMA,
    distance from today's price, trading days left, rough odds (random walk, own 60-day volatility;
    historically calibrated within 0-9 points, slightly optimistic in the 10-40% range), and how many
    consecutive completed closes are already above the SMA (for multi-close confirmation)."""
    from leading import odds_close_above, daily_vol
    price = d[-1][1]; vol = daily_vol([c for _, c in d]); out = {}
    for key, bars, n, upto, same in (('20m', m, 20, lme, lambda x: (x.year, x.month) == (now.year, now.month)),
                                     ('50m', m, 50, lme, lambda x: (x.year, x.month) == (now.year, now.month)),
                                     ('200w', w, 100, lwe, lambda x: (x - BIWEEK_EPOCH).days // 14 == (now - BIWEEK_EPOCH).days // 14)):
        done = [c for dd, c in bars if dd <= upto]
        if len(done) < n: continue
        required = sum(done[-(n - 1):]) / (n - 1)
        # if the current period already completed today, the open period is the next one
        from nyse_cal import is_trading_day
        left = _weekdays_left(now, same) if bars[-1][0] > upto or (is_trading_day(now) and bars[-1][0] != upto) else 0
        if is_trading_day(now) and same(now) and d[-1][0] < now:
            left += 1          # run before today's close: today's close is still to come (fix 2026-12-04)
        if left == 0:
            left = 21 if key != '200w' else 10
        streak = 0
        for i in range(len(done) - 1, n - 2, -1):
            if done[i] >= sum(done[i - n + 1:i + 1]) / n: streak += 1
            else: break
        p_above = odds_close_above(price, required, vol, left)
        out[key] = dict(required=required, gap=required / price - 1, days_left=left, p_above=p_above, streak=streak, price=price)
    return out


def touch_status(t, m, now):
    """20-month SMA support test for the current and the last completed month: month LOW vs the SMA, and whether the
    close (or live price) is still at/above it. Information only: 2003-2026 testing on broad ETFs found touches no better
    than a random entry (82% vs 81% higher after 12m) and riskier (19% vs 13% fell >20% within a year)."""
    lows = {}
    for dd, lo in LOWS.get(t, []):
        k = (dd.year, dd.month); lows[k] = min(lows.get(k, lo), lo)
    cl = [c for _, c in m]; out = {}
    for label, i in (('this month', len(m) - 1), ('last month', len(m) - 2)):
        if i < 20: continue
        k = (m[i][0].year, m[i][0].month); lo = lows.get(k)
        if lo is None: continue
        sma = sum(cl[i - 19:i + 1]) / 20
        out[label] = dict(low_gap=lo / sma - 1, touched=lo <= sma * 1.01, close_above=cl[i] >= sma)
    return out


def run_all():
    """Compute every ledger for every ticker using completed bars only."""
    now = market_today()
    res = {}; daily_all = {}
    PROBLEMS.clear()
    for t in ETF + STK:
        try:
            d = fetch(t)
            issue = sanity_issue(t, d, now)
            if issue:
                PROBLEMS[t] = issue; continue       # quarantined: no alerts for this ticker this run
            daily_all[t] = d
            m = period_ends(d, lambda x: (x.year, x.month))
            w = period_ends(d, lambda x: x.isocalendar()[:2])
            # completed bars: drop the current (unfinished) month / ISO week
            # A period is complete once its last trading day has closed. Runs happen after the US close
            # (22:30 UTC), so a bar dated today is the final close. Month: no weekday left in the month.
            closed_today = d[-1][0] == now
            # fix 2026-12-24: a period is complete once its last NYSE TRADING day has a final close (holiday-aware; also
            # complete on weekend/holiday runs after that day, which the old weekday rule missed, e.g. Sat 2025-08-30)
            # audit fix: the latest bar always sits in m[-1]; use it only if its period is complete, otherwise m[-2]
            # (also covers a stale feed across a month boundary, e.g. now Jan 2 with last bar Dec 29 -> Dec not final)
            from nyse_cal import period_complete
            last = d[-1][0]
            month_done = period_complete(last, lambda x: (x.year, x.month) == (last.year, last.month), now)
            lme = m[-1][0] if month_done else m[-2][0]
            # the current ISO week is complete once Friday has closed (run on Sat/Sun)
            week_done = period_complete(last, lambda x: x.isocalendar()[:2] == last.isocalendar()[:2], now)
            bkey = lambda x: (x - BIWEEK_EPOCH).days // 14
            bw = period_ends(d, bkey)
            bw_done = period_complete(last, lambda x: bkey(x) == bkey(last), now)
            lbe = bw[-1][0] if bw_done else bw[-2][0]
            lwe = w[-1][0] if week_done else w[-2][0]
            res[t] = {'50d': episodes(d, 50, 4, 4, d[-1][0]), 'last': str(d[-1][0]),
                      'last_month_end': str(lme), 'last_week_end': str(lwe)}
            for rname, rules in RULESETS.items():
                pend = {'50m': [], '20m': [], '200w': []}
                def led(bars, n, key, upto):
                    dp, mb, sp, cf = rules[key]
                    return episodes(bars, n, mb, sp, upto, pend[key], depth=dp, confirm=cf)
                long_term = led(bw, 100, '200w', lbe) if rname == 'best' else led(w, 200, '200w', lwe)
                res[t][rname] = {'50m': led(m, 50, '50m', lme), '20m': led(m, 20, '20m', lme),
                                 '200w': long_term, 'pending': pend}
            res[t].update({
                      'live': live_status(d, m, w), 'prox': proximity(d, m, bw, lme, lbe, now), 'touch': touch_status(t, m, now), '_mbars': [b for b in m if b[0] <= lme], '_wbars': [b for b in bw if b[0] <= lbe]})
        except Exception as e:                       # one bad ticker must never break the whole run
            PROBLEMS[t] = f'fetch/compute failed: {type(e).__name__}: {e}'
            res.pop(t, None); daily_all.pop(t, None)
    if len(PROBLEMS) > len(ETF + STK) // 2:
        raise RuntimeError(f'too many tickers failed ({len(PROBLEMS)}): data source problem, aborting so no misleading report is sent')

    annotate_quality(res, daily_all)
    global LAST_DAILY
    LAST_DAILY = daily_all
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
                    # TAGS (info only, added 2026-12-03; backtest 175 BEST-200w stock recoveries 2018-25: 86-87% higher at 12m vs 83% all; unproven)
                    cl = [c for dd, c in d if dd <= ref]
                    # BOUNCE tag (info only, added 2026-12-07): rise from the lowest daily close since the episode began.
                    # Backtest 330 unique BEST stock recoveries 2018-25: <25% won 67% at 12m (95% range 57-77%, = random),
                    # >=50% won 84% (78-90%). Thresholds set in-sample; tracked live in alert_log.
                    dip = [c for dd, c in d if e['date'] <= dd <= ref]
                    e['bounce'] = (cl[-1] / min(dip) - 1) if dip else None
                    e['weak'] = bool(e['rec'] and e['bounce'] is not None and e['bounce'] < 0.25)
                    e['vol_ratio'] = (sum(recent) / len(recent)) / (sum(before) / len(before)) if recent and before and sum(before) else None


if __name__ == "__main__":
    res = run_all()
    json.dump(res, open('results.json', 'w'), default=str, indent=0)
    print({rn: {k: sum(len(r[rn][k]) for r in res.values()) for k in ('50m', '20m', '200w')} for rn in RULESETS})
