"""PRE-RECOVERY alert (proactive): run after the US close on weekdays.
Flags BEST-rule episodes where the NEXT completed close can confirm the recovery
(closes already above = needed - 1), the period ends within 5 trading days, and the
odds of closing at/above the SMA are >= 50%. Each (list, ticker, period end) is emailed
once (deduped through alert_log.jsonl). Writes prealert.json / prealert.html only when
there is something new. Odds: random walk on the stock's 60-day volatility; historically
calibrated within 0-9 points, slightly optimistic in the 10-40% range."""
import json, os, calendar
from datetime import timedelta, date
import engine, selftest, alertlog
from engine import run_all, ETF, STK, UNVERIFIED, market_today, BIWEEK_EPOCH
LEDGERS = [('A1', 'ETFs · 50-month SMA', ETF, '50m'), ('A2', 'ETFs · 20-month SMA', ETF, '20m'),
           ('B1', 'Stocks · 20-month SMA', STK, '20m'), ('B2', 'Stocks · 50-month SMA', STK, '50m')]  # 200-week removed (owner 2026-12-17)
NEED = {'20m': 2, '50m': 2, '200w': 4}
MIN_ODDS, MAX_DAYS = 0.50, 5
today = market_today()
for f in ('prealert.json', 'prealert.html'):
    if os.path.exists(f): os.remove(f)
res = run_all(); print(selftest.run(res, engine.LAST_DAILY))
from nyse_cal import last_trading_day_on_or_before
def period_end(k):
    if k == '200w':
        b = (today - BIWEEK_EPOCH).days // 14
        return last_trading_day_on_or_before(BIWEEK_EPOCH + timedelta(days=14 * (b + 1) - 3))   # last trading day of the 14-day block
    return last_trading_day_on_or_before(date(today.year, today.month, calendar.monthrange(today.year, today.month)[1]))  # NYSE-aware (2026-12-24)
hits = []
for code, title, tks, k in LEDGERS:
    for t in tks:
        if t not in res or k not in res[t]['prox']: continue
        ep = [e for e in res[t]['best'][k] if not e['rec']]
        if not ep: continue
        p = res[t]['prox'][k]
        if p['streak'] == NEED[k] - 1 and p['p_above'] >= MIN_ODDS and p['days_left'] <= MAX_DAYS:
            hits.append(dict(kind='pre_recovery', rule='best', ledger=code, title=title, ticker=t, ref_date=str(period_end(k)),
                             period_end=str(period_end(k)), price=p['price'], required=p['required'], gap=p['gap'], odds=p['p_above'],
                             days_left=p['days_left'], streak=p['streak'], need=NEED[k], slid=str(ep[-1]['date']), deep=ep[-1]['deep']))
seen = {alertlog._key(e) for e in alertlog.load()}
new = [h for h in hits if alertlog._key(h) not in seen]

# ---- MARKET MOOD (info only, owner 2026-12-11): simulated Fear & Greed + VIX. Never blocks an alert.
try:
    import fng as _fng
    _md, _msc, _mb, _mem, _mvx = _fng.latest()
    MOOD = dict(fng=_msc, fng_band=_mb, vix=round(_mvx, 1) if _mvx else None)
    MOOD_HTML = (f"<p><b>Market mood: {_mem} {_mb}</b> — simulated Fear &amp; Greed {_msc:.0f}/100, VIX {_mvx:.1f} ({_md}). "
                 "Information only. Our own rebuild of CNN's 7-signal method from free data (3 signals are stand-ins), not CNN's number. "
                 "Backtest 2018–2025: recoveries won 72–80% in every mood band, no clear edge; VIX 25+ on the recovery day won 92% (51 trades, about 4–5 market events).</p>")
except Exception as _e:
    MOOD = dict(fng=None, fng_band=None, vix=None); MOOD_HTML = f"<p><b>Market mood:</b> unavailable today ({type(_e).__name__}).</p>"
for h in new: h.update(MOOD)
# ---- ALERT SCREEN (owner 2026-12-10): stocks must pass screen.py; ETFs skip it
import screen as _scr
_scr.DAILY.update(engine.LAST_DAILY)
screened_out = []
for h in list(new):
    if h['ticker'] in ETF: continue
    s_ = _scr.screen_cached(h['ticker'])
    if not s_['passed']: new.remove(h); screened_out.append(dict(h, kind='screened_out', fails=s_['fails']))
alertlog.append(screened_out, today)   # logged once per period (same dedupe key), never emailed
_dark = [h['ticker'] for h in screened_out if any(f.startswith('data unavailable') for f in (h.get('screen_fails') or h.get('fails') or []))]
if _dark:   # fail-closed must never be silent: the screen could not get data, so say so
    open('prealert.html', 'a', encoding='utf-8').write("<h2>⚠️ Alert screen could not get fundamentals for " + ', '.join(sorted(set(_dark))) +
        "</h2><p>These stocks hit a signal but were held back because the screen's data (Yahoo/SEC) did not load. Check them by hand.</p>")
if screened_out: print('screened out (no alert):', [(h['ticker'], h['ledger']) for h in screened_out])
alertlog.append(new, today)
import panic   # simulated Fear & Greed below 10 -> one info alert per panic (owner-approved 2026-12-11)
_ph = panic.check(today)
if _ph: open('prealert.html', 'a', encoding='utf-8').write(_ph)
print(json.dumps({'date': str(today), 'candidates': len(hits), 'new': [(h['ticker'], h['ledger'], round(h['odds'], 2)) for h in new]}))
if new:
    json.dump(new, open('prealert.json', 'w'), indent=1, default=str)
    pc = lambda x: f"{x*100:+.1f}%"
    def _rows(H): return ''.join(f"<tr><td>{h['ledger']} {h['title']}</td><td><b>{h['ticker']}</b>{' ⚠ UNVERIFIED' if h['ticker'] in UNVERIFIED else ''}</td>"
                   f"<td>{h['slid']}</td><td>{pc(h['deep'])}</td><td>{h['price']:.2f}</td><td><b>{h['required']:.2f}</b></td><td>{pc(h['gap'])}</td>"
                   f"<td>{h['period_end']} ({h['days_left']} trading days)</td><td>{h['streak']} of {h['need']}</td><td><b>{h['odds']:.0%}</b></td>"
                   "</tr>" for h in sorted(H, key=lambda h: -h['odds']))
    _E = [h for h in new if h['ticker'] in ETF]; _S = [h for h in new if h['ticker'] not in ETF]
    def _sect(H, head, note):
        rows = _rows(H)
        return (head + note + "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>List</th><th>Ticker</th><th>Slid below</th><th>Deepest</th>"
        "<th>Price now</th><th>Close needed at period end</th><th>Distance</th><th>Deciding close</th><th>Closes above so far</th>"
        "<th>Odds of confirming</th></tr>" + rows + "</table>"
        "<p>NOT a confirmed recovery yet. The recovery confirms only if the stock closes at or above 'Close needed' on the deciding close "
        "(month-end). 'Close needed' is exact; the odds are rough "
        "(random walk on the stock's own 60-day volatility; historically within 0–9 points, slightly optimistic in the 10–40% range). "
        "Stocks passed the 8-condition alert screen; ETFs skip it. Each stock is announced once per period; the confirmation, if it happens, comes in the instant email that evening. "
        "Signal history only, not investment advice.</p>")
    _html = f"<h2>🔔 Pre-recovery: the next close can confirm — {today}</h2>" + MOOD_HTML
    if _E: _html += _sect(_E, '<h3>ETFs</h3>', '<p><b>ETF signals — tested on data the rules never saw (2000–2017):</b> 65 recoveries won 86% at 12 months vs 73% for random entry, but they bunch into 18 market episodes, of which 14 were positive (78%, 95% range 56–94%) — not clearly better than random. Lost in 2001–02 and 2008. Expect drops of up to about 29%.</p>')
    if _S: _html += _sect(_S, '<h3>ℹ️ Stocks — information only (no proven edge)</h3>', '<p><b>ℹ️ Information only — no proven edge.</b> Tested on data the rules never saw (2000–2017): 750 stock recoveries won 64% at 12 months vs 65% for random entry; in 2000–02 31% vs 37%. The edge appears only in 2018–2025, the years the rules were picked on.</p>')
    open('prealert.html', 'a', encoding='utf-8').write(_html)
