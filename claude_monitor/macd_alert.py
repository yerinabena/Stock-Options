"""Weekly MACD sell alert (owner request 2026-12-18).
SELL = on a COMPLETED weekly close, MACD(12,26,9) line crosses below its signal line
(previous week MACD >= signal, this week MACD < signal). All ETFs in engine.ETF.
Writes macd.json and macd.html. Information only, not investment advice."""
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

def weekly(daily, today):
    wk = {}
    for d, c in daily: wk[d.isocalendar()[:2]] = (d, c)
    bars = [wk[k] for k in sorted(wk)]
    try:
        from zoneinfo import ZoneInfo
        ny = datetime.now(ZoneInfo('America/New_York'))
    except Exception:
        ny = datetime.utcnow() - timedelta(hours=5)
    cur = today.isocalendar()[:2]
    done = today.weekday() >= 4 and (today.weekday() > 4 or ny.hour >= 16)   # Friday after 4 pm ET
    if bars and bars[-1][0].isocalendar()[:2] == cur and not done: bars = bars[:-1]
    return bars

def macd(closes):
    e12, e26 = ema(closes, 12), ema(closes, 26)
    m = [a - b if a is not None and b is not None else None for a, b in zip(e12, e26)]
    first = next(i for i, x in enumerate(m) if x is not None)
    sig = [None] * first + ema(m[first:], 9)
    return m, sig

today = market_today()
rows, errors = [], []
for t in ETF:
    try:
        bars = weekly(fetch(t), today)
        cl = [c for _, c in bars]; m, s = macd(cl)
        cross = [i for i in range(1, len(m)) if s[i] is not None and s[i-1] is not None and m[i-1] >= s[i-1] and m[i] < s[i]]
        last = cross[-1] if cross else None
        rows.append({'ticker': t, 'week': str(bars[-1][0]), 'close': round(cl[-1], 2), 'macd': round(m[-1], 3),
                     'signal': round(s[-1], 3), 'hist': round(m[-1] - s[-1], 3), 'state': 'below' if m[-1] < s[-1] else 'above',
                     'new_sell': last == len(m) - 1, 'last_sell_week': str(bars[last][0]) if last is not None else None,
                     'weeks_since_sell': (len(m) - 1 - last) if last is not None else None})
    except Exception as e:
        errors.append(f"{t}: {e}")
new = [r for r in rows if r['new_sell']]
json.dump({'run_date': str(today), 'new_sells': new, 'all': rows, 'errors': errors}, open('macd.json', 'w'), indent=1)
td = lambda x: f"<td>{x}</td>"
body = ''.join('<tr' + (" style='background:#fde2e2'" if r['new_sell'] else '') + '>' + td('<b>' + r['ticker'] + '</b>') + td(r['week']) + td(f"{r['close']:.2f}")
               + td(f"{r['macd']:+.2f}") + td(f"{r['signal']:+.2f}") + td(f"{r['hist']:+.2f}")
               + td(('🔴 SELL — crossed below this week' if r['new_sell'] else ('below signal' if r['state'] == 'below' else 'above signal')))
               + td(f"{r['last_sell_week']} ({r['weeks_since_sell']} wk ago)" if r['last_sell_week'] else 'none') + '</tr>' for r in rows)
head = (f"<h2>🔴 Weekly MACD SELL alert — {len(new)} ETF(s): {', '.join(r['ticker'] for r in new)}</h2>" if new
        else "<h2>Weekly MACD sell check — no new sell signals this week</h2>")
html = (head + f"<p>Rule: on a completed weekly close, MACD (12, 26, 9) line crosses below its signal line. Run {today}; latest completed week shown.</p>"
        "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>ETF</th><th>Week ending</th><th>Close</th><th>MACD</th><th>Signal</th><th>Histogram</th><th>Status</th><th>Last sell cross</th></tr>"
        + body + "</table>" + (f"<p>Data problems: {'; '.join(errors)}</p>" if errors else '')
        + "<p>This rule has not been backtested here; a weekly MACD cross is a lagging momentum signal and often whipsaws. Information only, not investment advice.</p>")
open('macd.html', 'w', encoding='utf-8').write(html)
print(json.dumps({'run_date': str(today), 'new_sells': [r['ticker'] for r in new], 'errors': errors}))
