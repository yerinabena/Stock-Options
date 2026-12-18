"""Monthly MACD sell alert (owner request 2026-12-18: monthly bars, MACD above 0).
SELL = on a COMPLETED month-end close, the MACD(12,26,9) line crosses below its signal line
(previous month MACD >= signal, this month MACD < signal) AND the MACD line is above 0.
BUY = on a COMPLETED month-end close, the MACD line crosses above its signal line (any level; owner 2026-12-18).
All ETFs in engine.ETF. Writes macd.json and macd.html. Information only, not investment advice."""
import json, sys
from datetime import date, datetime, timedelta
from engine import fetch, ETF, market_today

def ema(xs, n):
    k = 2 / (n + 1); out = []; s = None
    for i, x in enumerate(xs):
        if i < n - 1: out.append(None); continue
        s = sum(xs[:n]) / n if i == n - 1 else x * k + s * (1 - k)   # SMA seed, as TradingView ta.ema
        out.append(s)
    return out

def monthly(daily, today):
    mo = {}
    for d, c in daily: mo[(d.year, d.month)] = (d, c)
    bars = [mo[k] for k in sorted(mo)]
    try:
        from zoneinfo import ZoneInfo
        ny = datetime.now(ZoneInfo('America/New_York'))
    except Exception:
        ny = datetime.utcnow() - timedelta(hours=5)
    nxt = today + timedelta(days=1)
    while nxt.weekday() >= 5: nxt += timedelta(days=1)
    done = nxt.month != today.month and ny.hour >= 16          # last weekday of the month, after 4 pm ET
    if bars and (bars[-1][0].year, bars[-1][0].month) == (today.year, today.month) and not done:
        bars = bars[:-1]                                         # drop the unfinished month
    return bars

def macd(closes):
    e12, e26 = ema(closes, 12), ema(closes, 26)
    m = [a - b if a is not None and b is not None else None for a, b in zip(e12, e26)]
    first = next(i for i, x in enumerate(m) if x is not None)
    return m, [None] * first + ema(m[first:], 9)

def selftest(today):
    # Known TradingView QQQ monthly values (owner screenshots 2026-12-18): Apr-2008 1.69/2.30, Nov-2009 -0.75/-1.87, Feb-2013 4.05/4.26
    b = monthly(fetch('QQQ'), today); cl = [c for _, c in b]; m, s = macd(cl)
    ref = {(2008, 4): (1.69, 2.30), (2009, 11): (-0.75, -1.87), (2013, 2): (4.05, 4.26)}
    for i, (d0, _) in enumerate(b):
        if (d0.year, d0.month) in ref:
            rm, rs = ref[(d0.year, d0.month)]
            if abs(m[i] - rm) > 0.3 or abs(s[i] - rs) > 0.3:
                raise SystemExit(f"SELF-TEST FAILED: QQQ {d0} MACD {m[i]:.2f}/{s[i]:.2f} vs TradingView {rm}/{rs}")
    return 'macd self-test passed (QQQ vs 3 TradingView values)'

if __name__ == '__main__':
    today = market_today()
    print(selftest(today))
    LATEST = '--latest' in sys.argv   # report the last completed month even if it closed before today
    rows, errors = [], []
    for t in ETF:
        try:
            daily = fetch(t); bars = monthly(daily, today)
            pm = {}
            for d0, c0 in daily: pm[(d0.year, d0.month)] = (d0, c0)
            pb = [pm[k] for k in sorted(pm)]; pcl = [c for _, c in pb]; pmm, pss = macd(pcl)   # includes the unfinished month
            live = None
            # Early warning (owner 2026-12-18): did the UNFINISHED month cross the signal line TODAY? Compare today's live
            # value with yesterday's (daily[:-1]); fires once, on the day of the crossing. Not a confirmed signal.
            def _h(dd):
                q = {}
                for d0, c0 in dd: q[(d0.year, d0.month)] = (d0, c0)
                qb = [q[k] for k in sorted(q)]; qm, qs = macd([c for _, c in qb]); return qm[-1], qm[-1] - qs[-1]
            early = None
            if daily[-1][0] > bars[-1][0] and daily[-1][0] >= today - timedelta(days=4):
                # walk every trading day of the unfinished month with the same 0.1 hysteresis, starting from the
                # state of the last completed month; early = a flip on the most recent day only
                mm0, ss0 = macd([c for _, c in bars]); h_end = mm0[-1] - ss0[-1]
                state = 'below' if h_end <= -0.1 else 'above' if h_end >= 0.1 else ('below' if h_end < 0 else 'above')
                days = [i for i, (d0, _) in enumerate(daily) if d0 > bars[-1][0]]
                for j in days:
                    m1, h1 = _h(daily[:j + 1]); flip = None
                    if state == 'above' and h1 <= -0.1: state, flip = 'below', ('sell' if m1 > 0 else None)
                    elif state == 'below' and h1 >= 0.1: state, flip = 'above', 'buy'
                    if j == days[-1]: early = flip
            if pb[-1][0] > bars[-1][0]:
                live = {'date': str(pb[-1][0]), 'close': round(pcl[-1], 2), 'macd': round(pmm[-1], 3), 'signal': round(pss[-1], 3), 'hist': round(pmm[-1] - pss[-1], 3)}
            elif (today.year, today.month) != (bars[-1][0].year, bars[-1][0].month) and pb[-1][0].month == today.month:
                raise ValueError('live month missing although current-month data exists')   # guard against the 2026-12-18 regression
            HAIR = 0.1
            if (today - daily[-1][0]).days > 5: raise ValueError(f"stale data: last close {daily[-1][0]}")
            for (a0, x0), (a1, x1) in zip(daily[-260:], daily[-259:]):
                if abs(x1 / x0 - 1) > 0.25: raise ValueError(f"suspicious one-day move {a0}->{a1} {x0:.2f}->{x1:.2f} (split not adjusted?)")
            if abs(bars[-1][0] - date(bars[-1][0].year, bars[-1][0].month, 1)).days < 20: raise ValueError(f"month bar ends early: {bars[-1][0]}")
            cl = [c for _, c in bars]; m, s = macd(cl)
            # Hysteresis (zero-drift hardening 2026-12-18): state flips only when MACD clears the signal by >= HAIR,
            # so hairline wiggles (e.g. XLK Mar-2026 -0.05) are not counted as sell/buy.
            st_, cross, bx = None, [], []
            for i in range(len(m)):
                if s[i] is None: continue
                h = m[i] - s[i]
                if st_ != 'below' and h <= -HAIR:
                    if st_ == 'above' and m[i] > 0: cross.append(i)
                    st_ = 'below'
                elif st_ != 'above' and h >= HAIR:
                    if st_ == 'below': bx.append(i)
                    st_ = 'above'
            last = cross[-1] if cross else None
            lb = bx[-1] if bx else None
            cur_ok = LATEST or (bars[-1][0].year, bars[-1][0].month) == (today.year, today.month)
            rows.append({'ticker': t, 'month_end': str(bars[-1][0]), 'close': round(cl[-1], 2), 'macd': round(m[-1], 3),
                         'signal': round(s[-1], 3), 'hist': round(m[-1] - s[-1], 3),
                         'state': 'below' if m[-1] < s[-1] else 'above', 'new_sell': last == len(m) - 1 and cur_ok, 'new_buy': lb == len(m) - 1 and cur_ok,
                         'last_buy': str(bars[lb][0]) if lb is not None else None, 'months_since_buy': (len(m) - 1 - lb) if lb is not None else None, 'live': live, 'early': early, 
                         'last_sell': str(bars[last][0]) if last is not None else None,
                         'months_since_sell': (len(m) - 1 - last) if last is not None else None})
        except Exception as e:
            errors.append(f"{t}: {e}")
    new = [r for r in rows if r['new_sell']]; nb = [r for r in rows if r['new_buy']]
    es = [r for r in rows if r['early'] == 'sell']; eb = [r for r in rows if r['early'] == 'buy']
    json.dump({'run_date': str(today), 'new_sells': new, 'new_buys': nb, 'early_sells': es, 'early_buys': eb, 'all': rows, 'errors': errors}, open('macd.json', 'w'), indent=1)
    td = lambda x: f"<td>{x}</td>"
    def livecell(r):
        L = r.get('live')
        if not L: return 'month complete'
        flip = ('⚠️ now BELOW signal' if L['hist'] < 0 <= r['hist'] else '⚠️ now ABOVE signal' if L['hist'] > 0 >= r['hist'] else ('below' if L['hist'] < 0 else 'above') + ' signal')
        return f"{L['date']}: close {L['close']:.2f}, MACD {L['macd']:+.2f} / signal {L['signal']:+.2f} ({L['hist']:+.2f}) — {flip}"
    def status(r):
        if r['new_buy']: return '🟢 BUY — crossed above this month'
        if r['new_sell']: return '🔴 SELL — crossed below this month (MACD above 0)'
        return ('below signal' if r['state'] == 'below' else 'above signal') + (', MACD above 0' if r['macd'] > 0 else ', MACD below 0')
    body = ''.join('<tr' + (" style='background:#fde2e2'" if r['new_sell'] else (" style='background:#e2f5e6'" if r['new_buy'] else '')) + '>' + td('<b>' + r['ticker'] + '</b>')
                   + td(r['month_end']) + td(f"{r['close']:.2f}") + td(f"{r['macd']:+.2f}") + td(f"{r['signal']:+.2f}")
                   + td(f"{r['hist']:+.2f}") + td(status(r))
                   + td(f"{r['last_sell']} ({r['months_since_sell']} mo ago)" if r['last_sell'] else 'none') + td(f"{r['last_buy']} ({r['months_since_buy']} mo ago)" if r['last_buy'] else 'none') + td(livecell(r)) + '</tr>' for r in rows)
    parts = ([f"🔴 SELL: {', '.join(r['ticker'] for r in new)}"] if new else []) + ([f"🟢 BUY: {', '.join(r['ticker'] for r in nb)}"] if nb else [])
    parts += ([f"⚠️ EARLY WARNING sell (not confirmed): {', '.join(r['ticker'] for r in es)}"] if es else []) + ([f"⚠️ EARLY WARNING buy (not confirmed): {', '.join(r['ticker'] for r in eb)}"] if eb else [])
    head = (f"<h2>Monthly MACD alert — {' · '.join(parts)}</h2>" if parts else "<h2>Monthly MACD check — no new buy or sell signals</h2>")
    html = (head + f"<p>Rule: on a completed month-end close, the MACD (12, 26, 9) line crosses below its signal line while the MACD line is above 0. BUY = MACD line crosses above its signal line. "
            f"Run {today}; signals use the latest COMPLETED month. The last column shows the current unfinished month (what TradingView shows on its last bar); it can change until month-end. EARLY WARNING = the unfinished month crossed the signal line today (by at least 0.1); it is confirmed only if it still holds at the month-end close. A cross counts only when the MACD clears its signal line by at least 0.1 (filters hairline flip-flops).</p>"
            "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>ETF</th><th>Month end</th><th>Close</th><th>MACD</th>"
            "<th>Signal</th><th>Histogram</th><th>Status</th><th>Last sell signal</th><th>Last buy signal</th><th>This month so far (NOT final)</th></tr>" + body + "</table>"
            + (f"<p>Data problems: {'; '.join(errors)}</p>" if errors else '')
            + "<p>This rule has not been backtested here; a monthly MACD cross is a lagging momentum signal. Information only, not investment advice.</p>")
    open('macd.html', 'w', encoding='utf-8').write(html)
    print(json.dumps({'run_date': str(today), 'new_sells': [r['ticker'] for r in new], 'new_buys': [r['ticker'] for r in nb], 'early_sells': [r['ticker'] for r in es], 'early_buys': [r['ticker'] for r in eb], 'errors': errors}))
