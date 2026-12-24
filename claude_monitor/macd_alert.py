"""Monthly MACD sell alert (owner request 2026-12-18: monthly bars, MACD above 0).
SELL = on a COMPLETED month-end close, the MACD(12,26,9) line crosses below its signal line
(previous month MACD >= signal, this month MACD < signal) AND the MACD line is above 0.
BUY = on a COMPLETED month-end close, the MACD line crosses above its signal line (any level; owner 2026-12-18).
All ETFs in engine.ETF. Writes macd.json and macd.html. Information only, not investment advice."""
import json, sys
from datetime import date, datetime, timedelta
from engine import fetch, ETF, market_today, _weekdays_left
from leading import odds_close_above, daily_vol
NEAR_PCT = 0.03   # 'near' marker in the flip column only. Backtest 2026-12-24: a 3% EMAIL trigger caught 0 extra signals vs the
                  # existing early warning (=0%) but 2.2x the false alarms (122 vs 55, 2018+), so it does NOT trigger emails.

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

def solve_flip(cl, state):
    """Exact month-end close that flips the confirmed state (MACD hist is linear in the last close).
    cl = completed monthly closes + the unfinished month's latest close. Returns None if no positive close flips it,
    or (for a sell) if MACD would be <= 0 at that price (rule needs MACD > 0)."""
    if state not in ('above', 'below') or len(cl) < 40: return None
    def ms(c):
        m, s = macd(cl[:-1] + [c]); return m[-1], m[-1] - s[-1]
    a = ms(0.0)[1]; b = (ms(100.0)[1] - a) / 100.0
    den = b + TH_PCT if state == 'above' else b - TH_PCT
    if den <= 0: return None
    f = -a / den
    if f <= 0: return None
    if state == 'above' and ms(f)[0] <= 0: return None
    return f

def flip_view(cl, state, price, vol, days_left):
    """dist = move needed to flip (+ = still has to move, <= 0 = already past); odds = rough random-walk chance."""
    f = solve_flip(cl, state)
    if f is None: return None
    if state == 'above':
        dist = price / f - 1; odds = 1 - odds_close_above(price, f, vol, days_left)
    else:
        dist = f / price - 1; odds = odds_close_above(price, f, vol, days_left)
    return {'flip': round(f, 2), 'kind': 'SELL' if state == 'above' else 'BUY', 'dist': round(dist, 4), 'odds': round(odds, 3),
            'near': dist <= NEAR_PCT}

def holiday_catchup(last_bar, daily, today):
    """Audit fix 2026-12-24: if the month's last weekday was a market holiday (e.g. Memorial Day May 31 2027), the
    month-end run never saw a finished month. Report that month once, on the first trading day of the next month."""
    lw = date(last_bar.year, last_bar.month, 28)
    while (lw + timedelta(days=1)).month == last_bar.month: lw += timedelta(days=1)
    while lw.weekday() >= 5: lw -= timedelta(days=1)            # last weekday of the bar's month
    if last_bar >= lw: return False                              # normal month-end: handled by the month-end run
    nm = (last_bar.year + (last_bar.month == 12), last_bar.month % 12 + 1)
    if (today.year, today.month) != nm: return False
    return sum(1 for d0, _ in daily if (d0.year, d0.month) == nm) == 1 and daily[-1][0] == today

def macd(closes):
    e12, e26 = ema(closes, 12), ema(closes, 26)
    m = [a - b if a is not None and b is not None else None for a, b in zip(e12, e26)]
    first = next(i for i, x in enumerate(m) if x is not None)
    return m, [None] * first + ema(m[first:], 9)

TH_PCT = 0.0025   # owner-approved scale-free threshold (2026-12-18): 0.25% of the close
TRACK = {'sell': {6: [], 12: []}, 'buy': {6: [], 12: []}}

def hyst(cl, m, s):
    """Single source of truth for the cross state (used by month-end signals AND the early warning)."""
    st_, cross, bx = None, [], []
    for i in range(len(m)):
        if s[i] is None: continue
        h = m[i] - s[i]
        if st_ != 'below' and h <= -cl[i] * TH_PCT:
            if st_ == 'above' and m[i] > 0: cross.append(i)
            st_ = 'below'
        elif st_ != 'above' and h >= cl[i] * TH_PCT:
            if st_ == 'below': bx.append(i)
            st_ = 'above'
    return st_, cross, bx

def macd_independent(closes):
    """Second, separately written MACD (explicit SMA seed + recursive form) used to cross-check macd()."""
    def e(xs, n):
        a = 2.0 / (n + 1); res = [None] * len(xs); idx = [i for i, x in enumerate(xs) if x is not None]
        if len(idx) < n: return res
        i0 = idx[n - 1]; prev = sum(xs[j] for j in idx[:n]) / n; res[i0] = prev
        for j in range(i0 + 1, len(xs)): prev = prev + a * (xs[j] - prev); res[j] = prev
        return res
    f, sl = e(closes, 12), e(closes, 26)
    line = [None if (x is None or y is None) else x - y for x, y in zip(f, sl)]
    return line, e(line, 9)

def state_label(r):
    """Confirmed (0.25%-hysteresis) state, never the raw sign; notes an unconfirmed hairline cross."""
    if r['state'] is None: return 'no confirmed state yet (never cleared the 0.25% margin)'
    conf = r['state']
    txt = f"confirmed {conf} signal"
    if r.get('raw_side') and r['raw_side'] != conf:
        txt += f" (hairline cross {r['raw_side']}, under the 0.25% margin: not a signal)"
    return txt

def live_verdict(r):
    """What the unfinished month would mean if it closed today, using the same 0.25% rule as month-end."""
    L = r['live']; thr = L['close'] * TH_PCT; h = L['hist']
    if r['state'] is None: return 'no confirmed state yet'
    if r['state'] == 'above' and h <= -thr:
        return '⚠️ would CONFIRM SELL if the month closed today' if L['macd'] > 0 else 'below by the margin, but MACD below 0: no sell'
    if r['state'] == 'below' and h >= thr:
        return '⚠️ would CONFIRM BUY if the month closed today'
    need = (-thr - h) if r['state'] == 'above' else (thr - h)
    return f"no change (confirmed {r['state']}; a flip needs the gap to move {abs(need):.2f} more)"

def presend_check(rows, html, new, nb, es, eb):
    """Refuse to send if the email does not match the data exactly (zero-drift gate)."""
    probs = []
    if len(rows) != len(ETF): probs.append(f"{len(rows)} of {len(ETF)} ETFs computed")
    for r in rows:
        if f"<b>{r['ticker']}</b>" not in html: probs.append(f"{r['ticker']} missing from email")
        if f"{r['close']:.2f}" not in html: probs.append(f"{r['ticker']} close {r['close']:.2f} not in email")
    for lst, label in ((new, 'SELL'), (nb, 'BUY')):
        for r in lst:
            if r['ticker'] not in html.split('</h2>')[0]: probs.append(f"{label} {r['ticker']} not in headline")
    for r in rows:
        if r.get('flip') and f"<b>{r['flip']['flip']:.2f}</b>" not in html: probs.append(f"{r['ticker']} flip price missing from email")
    if 'Track record' not in html: probs.append('track record missing')
    if 'month complete' in html and any(r.get('live') for r in rows): probs.append('live column inconsistent')
    if probs: raise SystemExit('PRESEND CHECK FAILED: ' + '; '.join(probs))
    return 'presend check passed'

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
                # walk every trading day of the unfinished month with the same 0.25%-of-price hysteresis, starting from the
                # state of the last completed month; early = a flip on the most recent day only
                c0_ = [c for _, c in bars]; mm0, ss0 = macd(c0_); state = hyst(c0_, mm0, ss0)[0]
                days = [i for i, (d0, _) in enumerate(daily) if d0 > bars[-1][0]]
                for j in days:
                    m1, h1 = _h(daily[:j + 1]); flip = None
                    tj = daily[j][1] * TH_PCT
                    if state == 'above' and h1 <= -tj: state, flip = 'below', ('sell' if m1 > 0 else None)
                    elif state == 'below' and h1 >= tj: state, flip = 'above', 'buy'
                    if j == days[-1]: early = flip
            if pb[-1][0] > bars[-1][0]:
                live = {'date': str(pb[-1][0]), 'close': round(pcl[-1], 2), 'macd': round(pmm[-1], 3), 'signal': round(pss[-1], 3), 'hist': round(pmm[-1] - pss[-1], 3)}
            elif (today.year, today.month) != (bars[-1][0].year, bars[-1][0].month) and pb[-1][0].month == today.month:
                raise ValueError('live month missing although current-month data exists')   # guard against the 2026-12-18 regression
            flip = None
            if live:
                c_done = [c for _, c in bars]; st0 = hyst(c_done, *macd(c_done))[0]
                left = _weekdays_left(daily[-1][0], lambda x: (x.year, x.month) == (daily[-1][0].year, daily[-1][0].month))
                flip = flip_view(c_done + [daily[-1][1]], st0, daily[-1][1], daily_vol([c for _, c in daily]), left)
            if (today - daily[-1][0]).days > 5: raise ValueError(f"stale data: last close {daily[-1][0]}")
            for (a0, x0), (a1, x1) in zip(daily[-260:], daily[-259:]):
                if abs(x1 / x0 - 1) > 0.25: raise ValueError(f"suspicious one-day move {a0}->{a1} {x0:.2f}->{x1:.2f} (split not adjusted?)")
            if abs(bars[-1][0] - date(bars[-1][0].year, bars[-1][0].month, 1)).days < 20: raise ValueError(f"month bar ends early: {bars[-1][0]}")
            cl = [c for _, c in bars]; m, s = macd(cl)
            m2, s2 = macd_independent(cl)
            if abs(m2[-1] - m[-1]) > 1e-6 or abs(s2[-1] - s[-1]) > 1e-6 or abs(m2[-2] - m[-2]) > 1e-6:
                raise ValueError(f"independent MACD recompute disagrees: {m[-1]:.6f}/{s[-1]:.6f} vs {m2[-1]:.6f}/{s2[-1]:.6f}")
            st_, cross, bx = hyst(cl, m, s)   # hysteresis: flips only when MACD clears the signal by >= 0.25% of price
            last = cross[-1] if cross else None
            for kind, idxs in (('sell', cross), ('buy', bx)):
                for i in idxs:
                    for H in (6, 12):
                        if i + H < len(cl): TRACK[kind][H].append(cl[i + H] / cl[i] - 1)
            lb = bx[-1] if bx else None
            cur_ok = LATEST or (bars[-1][0].year, bars[-1][0].month) == (today.year, today.month) or holiday_catchup(bars[-1][0], daily, today)
            rows.append({'ticker': t, 'month_end': str(bars[-1][0]), 'close': round(cl[-1], 2), 'macd': round(m[-1], 3),
                         'signal': round(s[-1], 3), 'hist': round(m[-1] - s[-1], 3),
                         'state': st_, 'raw_side': 'below' if m[-1] < s[-1] else 'above', 'new_sell': last == len(m) - 1 and cur_ok, 'new_buy': lb == len(m) - 1 and cur_ok,
                         'last_buy': str(bars[lb][0]) if lb is not None else None, 'months_since_buy': (len(m) - 1 - lb) if lb is not None else None, 'live': live, 'early': early, 'flip': flip, 
                         'last_sell': str(bars[last][0]) if last is not None else None,
                         'months_since_sell': (len(m) - 1 - last) if last is not None else None})
        except Exception as e:
            errors.append(f"{t}: {e}")
    new = [r for r in rows if r['new_sell']]; nb = [r for r in rows if r['new_buy']]
    es = [r for r in rows if r['early'] == 'sell']; eb = [r for r in rows if r['early'] == 'buy']
    json.dump({'run_date': str(today), 'new_sells': new, 'new_buys': nb, 'early_sells': es, 'early_buys': eb, 'all': rows, 'errors': errors}, open('macd.json', 'w'), indent=1)
    td = lambda x: f"<td>{x}</td>"
    def _tr(kind):
        parts = []
        for H in (6, 12):
            v = TRACK[kind][H]
            if v:
                right = sum((x < 0) if kind == 'sell' else (x > 0) for x in v) / len(v)
                parts.append(f"{H} months later {'lower' if kind == 'sell' else 'higher'} {right:.0%} of the time (n={len(v)})")
        return '; '.join(parts)
    track_html = ("<p><b>Track record of these signals on these 12 ETFs (full history, recomputed every run):</b> "
                  f"🔴 SELL — {_tr('sell')}. 🟢 BUY — {_tr('buy')}. For comparison, in any random month since 2003 these ETFs were "
                  "higher 12 months later about 80% of the time, so a sell is 'right' only if it beats ~20%. Signals on the 12 ETFs "
                  "cluster in the same months, so the counts overstate how independent they are.</p>")
    def livecell(r):
        L = r.get('live')
        if not L: return 'month complete'
        flip = live_verdict(r)
        return f"{L['date']}: close {L['close']:.2f}, MACD {L['macd']:+.2f} / signal {L['signal']:+.2f} ({L['hist']:+.2f}) — {flip}"
    def flipcell(r):
        F = r.get('flip')
        if not F: return 'no flip possible this month' if r.get('live') else '—'
        pos = 'already past it' if F['dist'] <= 0 else f"needs a {F['dist']:.1%} {'drop' if F['kind'] == 'SELL' else 'rise'}"
        return (f"{F['kind']} confirms if month closes {'at/below' if F['kind'] == 'SELL' else 'at/above'} "
                f"<b>{F['flip']:.2f}</b> ({pos}; rough odds {F['odds']:.0%})")
    def status(r):
        if r['new_buy']: return '🟢 BUY — crossed above this month'
        if r['new_sell']: return '🔴 SELL — crossed below this month (MACD above 0)'
        return state_label(r) + (', MACD above 0' if r['macd'] > 0 else ', MACD below 0')
    body = ''.join('<tr' + (" style='background:#fde2e2'" if r['new_sell'] else (" style='background:#e2f5e6'" if r['new_buy'] else '')) + '>' + td('<b>' + r['ticker'] + '</b>')
                   + td(r['month_end']) + td(f"{r['close']:.2f}") + td(f"{r['macd']:+.2f}") + td(f"{r['signal']:+.2f}")
                   + td(f"{r['hist']:+.2f}") + td(status(r))
                   + td(f"{r['last_sell']} ({r['months_since_sell']} mo ago)" if r['last_sell'] else 'none') + td(f"{r['last_buy']} ({r['months_since_buy']} mo ago)" if r['last_buy'] else 'none') + td(livecell(r)) + td(flipcell(r)) + '</tr>' for r in rows)
    parts = ([f"🔴 SELL: {', '.join(r['ticker'] for r in new)}"] if new else []) + ([f"🟢 BUY: {', '.join(r['ticker'] for r in nb)}"] if nb else [])
    parts += ([f"⚠️ EARLY WARNING sell (not confirmed): {', '.join(r['ticker'] for r in es)}"] if es else []) + ([f"⚠️ EARLY WARNING buy (not confirmed): {', '.join(r['ticker'] for r in eb)}"] if eb else [])
    ws = [r['ticker'] for r in rows if r.get('live') and 'CONFIRM SELL' in live_verdict(r)]
    wb = [r['ticker'] for r in rows if r.get('live') and 'CONFIRM BUY' in live_verdict(r)]
    pend = ''.join(f" · if the month closed today: {k} {', '.join(v)} (not final)" for k, v in (('SELL', ws), ('BUY', wb)) if v)
    head = (f"<h2>Monthly MACD alert — {' · '.join(parts)}</h2>" if parts else f"<h2>Monthly MACD check — no new confirmed signals{pend}</h2>")
    html = (head + f"<p>Rule: on a completed month-end close, the MACD (12, 26, 9) line crosses below its signal line while the MACD line is above 0. BUY = MACD line crosses above its signal line. "
            f"Run {today}; signals use the latest COMPLETED month. FLIP PRICE = the exact month-end close at which the confirmed state flips (MACD is a straight-line function of the month's close, so this is solved exactly); odds are a rough random-walk estimate using the ETF's own 60-day volatility. Backtest 2018-today: when the price was past the flip price on any day of the month, the signal confirmed at month-end 62% of the time (89 of 89 confirmed signals were flagged this way, median 19 trading days early); odds of 80%+ ten trading days before month-end came true 95-98% of the time. The 'This month so far' column shows the current unfinished month (what TradingView shows on its last bar); it can change until month-end. EARLY WARNING = the unfinished month crossed the signal line today (by at least 0.25% of the price); it is confirmed only if it still holds at the month-end close. A cross counts only when the MACD clears its signal line by at least 0.25% of the price (scale-free; filters hairline flip-flops). Trend (10-month average) and 20-month-average confirmation filters were tested 2003-2017 and 2018-today and rejected: they made sell signals worse.</p>"
            "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>ETF</th><th>Month end</th><th>Close</th><th>MACD</th>"
            "<th>Signal</th><th>Histogram</th><th>Status</th><th>Last sell signal</th><th>Last buy signal</th><th>This month so far (NOT final)</th><th>Flip price: month-end close that confirms (exact)</th></tr>" + body + "</table>"
            + track_html + (f"<p>Data problems: {'; '.join(errors)}</p>" if errors else '')
            + "<p>Backtested 2003-2017 and 2018-today (see track record): the BUY signal beat a random month in both periods; the SELL signal had only a small edge at 6 months and none at 12 months. A monthly MACD cross is a lagging signal. Information only, not investment advice.</p>")
    print(presend_check(rows, html, new, nb, es, eb))
    open('macd.html', 'w', encoding='utf-8').write(html)
    print(json.dumps({'run_date': str(today), 'new_sells': [r['ticker'] for r in new], 'new_buys': [r['ticker'] for r in nb], 'early_sells': [r['ticker'] for r in es], 'early_buys': [r['ticker'] for r in eb], 'errors': errors}))
