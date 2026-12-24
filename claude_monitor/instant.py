"""Instant recovery alert: run after the US close on Fridays and month-end days.
Writes instant.json / instant.html ONLY if a recovery was confirmed on today's close (either rule set)."""
import json, html, os
from datetime import datetime, timezone
from engine import run_all, ETF, STK, UNVERIFIED
LEDGERS = [('A1', 'ETFs · 50-month SMA', ETF, '50m'), ('A2', 'ETFs · 20-month SMA', ETF, '20m'),
           ('B1', 'Stocks · 20-month SMA', STK, '20m'), ('B2', 'Stocks · 50-month SMA', STK, '50m')]  # 200-week removed (owner 2026-12-17)
from engine import market_today
today = market_today()
for f in ('instant.json', 'instant.html', 'instant_warning.html'):
    if os.path.exists(f): os.remove(f)
res = run_all(); hits = []
import engine, selftest
print(selftest.run(res, engine.LAST_DAILY))
for rn in ('current', 'best'):
    for code, title, tks, k in LEDGERS:
        for t in tks:
            if t not in res: continue
            for e in res[t][rn][k]:
                if e['rec'] == today:
                    hits.append(dict(rule=rn, ledger=code, title=title, ticker=t, star=e.get('star'), date=str(e['date']),
                                     first_above=str(e['first_above']), rec=str(e['rec']), recgap=e['recgap'], deep=e['deep'], deepd=str(e['deepd']), rs=e.get('rs'),
                                     bounce=e.get('bounce'), weak=e.get('weak')))
import engine as _eng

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
# ---- ALERT SCREEN (owner 2026-12-10): stock recoveries must pass screen.py; ETFs skip it
import screen as _scr
_scr.DAILY.update(_eng.LAST_DAILY)
screened_out = []
for h in list(hits):
    if h['ticker'] in ETF: continue
    s_ = _scr.screen_cached(h['ticker'])
    if not s_['passed']: hits.remove(h); screened_out.append(dict(h, screen_fails=s_['fails']))
if screened_out:
    import alertlog as _al
    _al.append([dict(kind='screened_out', rule=h['rule'], ledger=h['ledger'], ticker=h['ticker'], ref_date=h['rec'], fails=h['screen_fails'], via='instant',
                    price=next((c for dd, c in _eng.LAST_DAILY[h['ticker']] if str(dd) == h['rec']), None)) for h in screened_out], today)
    print('screened out (no alert):', [(h['ticker'], h['ledger']) for h in screened_out])

_dark = [h['ticker'] for h in screened_out if any(f.startswith('data unavailable') for f in (h.get('screen_fails') or h.get('fails') or []))]
if _dark:   # fail-closed must never be silent: the screen could not get data, so say so
    open('instant_warning.html', 'a', encoding='utf-8').write("<h2>⚠️ Alert screen could not get fundamentals for " + ', '.join(sorted(set(_dark))) +
        "</h2><p>These stocks hit a signal but were held back because the screen's data (Yahoo/SEC) did not load. Check them by hand.</p>")
stale = [t for t in res if res[t]['last'] != str(today)]
from nyse_cal import is_trading_day as _itd
if _itd(today) and len(stale) > len(res) * 0.2:   # holiday-aware (2026-12-24): no false 'could not run' on market holidays
    open('instant_warning.html', 'a', encoding='utf-8').write(
        f"<h2>⚠️ Instant recovery check could not run on today's close — {today}</h2><p>{len(stale)} of {len(res)} tickers have no close for today yet "
        "(data not posted, or a market holiday). Any recovery confirmed today will appear in Saturday's weekly report.</p>")
import panic   # simulated Fear & Greed below 10 -> one info alert per panic (owner-approved 2026-12-11)
_ph = panic.check(today)
if _ph: open('instant_warning.html', 'a', encoding='utf-8').write(_ph)
# Weekly MACD alert moved to the Saturday weekly report (monitor.py), owner 2026-12-14.
try:   # monthly MACD rising through -0.75 on month-end close (owner 2026-12-14)
    import macd as _macd
    _dm = dict(_eng.LAST_DAILY); _dm.update({_t: _eng.fetch(_t) for _t in _macd.ETFS_EXTRA})
    _mm = _macd.check_monthly(today, _dm)
    if _mm: open('instant_warning.html', 'a', encoding='utf-8').write(_mm)
    _md2 = _macd.check_double(today, _dm)   # weekly + monthly MACD/signal cross within 6 weeks (owner 2026-12-15)
    if _md2: open('instant_warning.html', 'a', encoding='utf-8').write(_md2)
except Exception as _e: open('instant_warning.html', 'a', encoding='utf-8').write(f"<h2>⚠️ Monthly MACD check failed: {html.escape(str(_e))}</h2>")
if _eng.PROBLEMS: print('data problems:', _eng.PROBLEMS)
print(json.dumps({'date': str(today), 'confirmed_today': len(hits), 'tickers': sorted({(h['ticker'], h['ledger'], h['rule'].upper()) for h in hits})}))
if hits:
    import alertlog
    alertlog.append([dict(kind='recovery', **MOOD, rule=h['rule'], ledger=h['ledger'], ticker=h['ticker'], ref_date=h['rec'], star=h['star'], bounce=h['bounce'], weak=h['weak'],
                          price=next((c for dd, c in _eng.LAST_DAILY[h['ticker']] if str(dd) == h['rec']), None), via='instant') for h in hits], today)
    json.dump(hits, open('instant.json', 'w'), indent=1)
    pc = lambda x: f"{x*100:+.1f}%"
    def _rows(H): return ''.join(f"<tr><td>{h['rule'].upper()}</td><td>{h['ledger']} {h['title']}</td><td>{'⭐ ' if h['star'] else ''}{h['ticker']}{' ⚠ UNVERIFIED' if h['ticker'] in UNVERIFIED else ''}</td>"
                   f"<td>{h['date']}</td><td>{pc(h['deep'])} ({h['deepd']})</td><td>{h['first_above']}</td><td><b>{h['rec']}</b> ({pc(h['recgap'])})</td>"
                   f"<td>{pc(h['rs']) if h['rs'] is not None else 'n/a'}</td>"
                   f"<td>{('⚠️ Weak bounce: ' if h['weak'] else '') + pc(h['bounce']) if h['bounce'] is not None else 'n/a'}</td></tr>" for h in H)
    _E = [h for h in hits if h['ticker'] in ETF]; _S = [h for h in hits if h['ticker'] not in ETF]
    def _sect(H, head, note):
        rows = _rows(H)
        return (head + note + "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>Rule</th><th>List</th><th>Ticker</th><th>Slid below</th><th>Deepest</th>"
        "<th>First close above</th><th>Recovery confirmed (margin)</th><th>Beat market 6m</th><th>Rise from dip low</th></tr>" + rows + "</table>"
        "<p>Confirmed on a completed close (month-end). ⭐ = closed ≥5% above the SMA and beat VTI over 6 months "
        "(in-sample: fell back within 3 months 20% vs 41% unstarred; no evidence of better 12-month returns). ⚠️ Weak bounce = recovery less than 25% above the lowest close of the dip (backtest 2018-25: 67% higher at 12 months, same as random; 50%+ bounces 84%; information only, tracked live). Stocks passed the 8-condition alert screen (Technology, market cap over $10B, EPS growth next year above 10%, revenue growth next year above 10% or net profit margin growth next year above 10%, GAAP EPS over the last 12 months above $5 a share (SEC filings, checked two ways), ROIC over 10%, beta over 1, average volume over $1M a day); ETFs skip it. It will also appear in Saturday's weekly report. "
        "Signal history only, not investment advice.</p>")
    _html = f"<h2>✅ Recovery confirmed on today's close — {today}</h2>" + MOOD_HTML
    if _E: _html += _sect(_E, '<h3>ETFs</h3>', '<p><b>ETF signals — tested on data the rules never saw (2000–2017):</b> 65 recoveries won 86% at 12 months vs 73% for random entry, but they bunch into 18 market episodes, of which 14 were positive (78%, 95% range 56–94%) — not clearly better than random. Lost in 2001–02 and 2008. Expect drops of up to about 29%.</p>')
    if _S: _html += _sect(_S, '<h3>ℹ️ Stocks — information only (no proven edge)</h3>', '<p><b>ℹ️ Information only — no proven edge.</b> Tested on data the rules never saw (2000–2017): 750 stock recoveries won 64% at 12 months vs 65% for random entry; in 2000–02 31% vs 37%. The edge appears only in 2018–2025, the years the rules were picked on.</p>')
    open('instant.html', 'w', encoding='utf-8').write(_html)
