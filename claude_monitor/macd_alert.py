"""Monthly MACD sell alert (owner request 2026-12-18: monthly bars, MACD above 0).
SELL = on a COMPLETED month-end close, the MACD(12,26,9) line crosses below its signal line
(previous month MACD >= signal, this month MACD < signal) AND the MACD line is above 0.
BUY = on a COMPLETED month-end close, the MACD line crosses above its signal line (any level; owner 2026-12-18).
All ETFs in engine.ETF. Writes macd.json and macd.html. Information only, not investment advice."""
import json, sys
from datetime import datetime, timedelta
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

if __name__ == '__main__':
    today = market_today()
    LATEST = '--latest' in sys.argv   # report the last completed month even if it closed before today
    rows, errors = [], []
    for t in ETF:
        try:
            bars = monthly(fetch(t), today)
            cl = [c for _, c in bars]; m, s = macd(cl)
            cross = [i for i in range(1, len(m)) if s[i] is not None and s[i-1] is not None
                     and m[i-1] >= s[i-1] and m[i] < s[i] and m[i] > 0]
            last = cross[-1] if cross else None
            bx = [i for i in range(1, len(m)) if s[i] is not None and s[i-1] is not None and m[i-1] <= s[i-1] and m[i] > s[i]]
            lb = bx[-1] if bx else None
            cur_ok = LATEST or (bars[-1][0].year, bars[-1][0].month) == (today.year, today.month)
            rows.append({'ticker': t, 'month_end': str(bars[-1][0]), 'close': round(cl[-1], 2), 'macd': round(m[-1], 3),
                         'signal': round(s[-1], 3), 'hist': round(m[-1] - s[-1], 3),
                         'state': 'below' if m[-1] < s[-1] else 'above', 'new_sell': last == len(m) - 1 and cur_ok, 'new_buy': lb == len(m) - 1 and cur_ok,
                         'last_buy': str(bars[lb][0]) if lb is not None else None, 'months_since_buy': (len(m) - 1 - lb) if lb is not None else None,
                         'last_sell': str(bars[last][0]) if last is not None else None,
                         'months_since_sell': (len(m) - 1 - last) if last is not None else None})
        except Exception as e:
            errors.append(f"{t}: {e}")
    new = [r for r in rows if r['new_sell']]; nb = [r for r in rows if r['new_buy']]
    json.dump({'run_date': str(today), 'new_sells': new, 'new_buys': nb, 'all': rows, 'errors': errors}, open('macd.json', 'w'), indent=1)
    td = lambda x: f"<td>{x}</td>"
    def status(r):
        if r['new_buy']: return '🟢 BUY — crossed above this month'
        if r['new_sell']: return '🔴 SELL — crossed below this month (MACD above 0)'
        return ('below signal' if r['state'] == 'below' else 'above signal') + (', MACD above 0' if r['macd'] > 0 else ', MACD below 0')
    body = ''.join('<tr' + (" style='background:#fde2e2'" if r['new_sell'] else (" style='background:#e2f5e6'" if r['new_buy'] else '')) + '>' + td('<b>' + r['ticker'] + '</b>')
                   + td(r['month_end']) + td(f"{r['close']:.2f}") + td(f"{r['macd']:+.2f}") + td(f"{r['signal']:+.2f}")
                   + td(f"{r['hist']:+.2f}") + td(status(r))
                   + td(f"{r['last_sell']} ({r['months_since_sell']} mo ago)" if r['last_sell'] else 'none') + td(f"{r['last_buy']} ({r['months_since_buy']} mo ago)" if r['last_buy'] else 'none') + '</tr>' for r in rows)
    parts = ([f"🔴 SELL: {', '.join(r['ticker'] for r in new)}"] if new else []) + ([f"🟢 BUY: {', '.join(r['ticker'] for r in nb)}"] if nb else [])
    head = (f"<h2>Monthly MACD alert — {' · '.join(parts)}</h2>" if parts else "<h2>Monthly MACD check — no new buy or sell signals</h2>")
    html = (head + f"<p>Rule: on a completed month-end close, the MACD (12, 26, 9) line crosses below its signal line while the MACD line is above 0. BUY = MACD line crosses above its signal line. "
            f"Run {today}; latest completed month shown.</p>"
            "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>ETF</th><th>Month end</th><th>Close</th><th>MACD</th>"
            "<th>Signal</th><th>Histogram</th><th>Status</th><th>Last sell signal</th><th>Last buy signal</th></tr>" + body + "</table>"
            + (f"<p>Data problems: {'; '.join(errors)}</p>" if errors else '')
            + "<p>This rule has not been backtested here; a monthly MACD cross is a lagging momentum signal. Information only, not investment advice.</p>")
    open('macd.html', 'w', encoding='utf-8').write(html)
    print(json.dumps({'run_date': str(today), 'new_sells': [r['ticker'] for r in new], 'new_buys': [r['ticker'] for r in nb], 'errors': errors}))
