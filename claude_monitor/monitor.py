"""Weekly recovery monitor (Claude's independent engine).

Ledgers: A1-A3 ETFs (50m, 20m, 200w) and B1-B3 stocks (20m, 50m, 200w).
Stateless: a RECOVERY is an episode whose recovery bar closed in the last
LOOKBACK days; a NEW episode is one whose crossing bar closed in that window
(it may still fail the de-noise rule later). Writes alert.json + alert.html.
"""
import json, html, sys
from datetime import date, datetime, timedelta, timezone
from engine import run_all, ETF, STK, UNVERIFIED

LEDGERS = [('A1', 'ETFs · 50-month SMA', ETF, '50m'), ('A2', 'ETFs · 20-month SMA', ETF, '20m'),
           ('A3', 'ETFs · 200-week SMA', ETF, '200w'), ('B1', 'Stocks · 20-month SMA', STK, '20m'),
           ('B2', 'Stocks · 50-month SMA', STK, '50m'), ('B3', 'Stocks · 200-week SMA', STK, '200w')]
GATE_NOTE = "<p><b>Alert screen (owner rule, 2026-12-10):</b> a STOCK alert is sent only if it passes all 8 conditions: Technology sector, market cap over $10B, EPS growth next year above 10%, revenue growth next year above 10% or net profit margin growth next year above 10%, GAAP EPS over the last 12 months above $5 a share (SEC filings, checked two ways), ROIC over 10%, beta over 1, average volume over $1M a day. ETFs skip the screen. Missing data counts as a fail. Values come from Yahoo and SEC filings and approximate Finviz's definitions. The screen has not been backtested (no point-in-time fundamentals).</p>"
LOOKBACK = int(sys.argv[1]) if len(sys.argv) > 1 else 7
# Catch-up window: also report events from the previous week, so a single failed or skipped
# Saturday run never loses a recovery. Events older than LOOKBACK are tagged as a repeat.
CATCHUP = 2 * LOOKBACK


def main():
    from engine import market_today
    today = market_today()
    since = today - timedelta(days=LOOKBACK)
    since_catch = today - timedelta(days=CATCHUP)
    res = run_all()
    import engine, selftest
    print(selftest.run(res, engine.LAST_DAILY))
    rec, new, ongoing, early = [], [], [], []
    for rname in ('current', 'best'):
        for code, title, tks, k in LEDGERS:
            for t in tks:
                if t not in res: continue
                lv = res[t]['live'].get(k)
                live = (f"{'ABOVE' if lv['above'] else 'below'} ({lv['gap']:+.1%}) @ {res[t]['live']['date']}" if lv else 'n/a')
                for e in res[t][rname][k]:
                    row = dict(rule=rname, ledger=code, title=title, ticker=t, live=live, **{x: str(v) for x, v in e.items()})
                    if e['rec'] and e['rec'] > since_catch: row['repeat'] = e['rec'] <= since; rec.append(row)
                    if e['qdate'] > since_catch: row['repeat'] = e['qdate'] <= since; new.append(row)
                    if not e['rec']: ongoing.append(row)
                for e in res[t][rname]['pending'][k]:
                    early.append(dict(rule=rname, ledger=code, title=title, ticker=t, live=live, **{x: str(v) for x, v in e.items()}))
    # ---- ALERT SCREEN (owner 2026-12-10): stock recoveries must pass screen.py; failures listed, not alerted
    import screen as _scr
    _scr.DAILY.update(engine.LAST_DAILY)
    screened_out, keep = [], []
    for r in rec:
        if r['ticker'] in ETF: keep.append(r); continue
        s_ = _scr.screen_cached(r['ticker'])
        if s_['passed']: r['screen'] = 'passed'; keep.append(r)
        else: r['screen_fails'] = '; '.join(s_['fails']); screened_out.append(r)
    rec = keep
    out = dict(run_date=str(today), since=str(since), recoveries=rec, screened_out=screened_out, new_episodes=new, ongoing=ongoing, early_warning=early,
               last_month_end=res[ETF[0]]['last_month_end'], last_week_end=res[ETF[0]]['last_week_end'])
    json.dump(out, open('alert.json', 'w'), indent=1)
    def tbl(rows, cols):
        if not rows: return '<p><i>None.</i></p>'
        h = ''.join(f'<th>{c}</th>' for c, _ in cols)
        b = ''.join('<tr>' + ''.join(f'<td>{html.escape(f(r))}</td>' for _, f in cols) + '</tr>' for r in rows)
        return f'<table border="1" cellpadding="5" style="border-collapse:collapse">{"<tr>"+h+"</tr>"}{b}</table>'
    pc = lambda x: f"{float(x)*100:+.2f}%"
    cols = [('Rule', lambda r: r['rule'].upper()), ('Ledger', lambda r: f"{r['ledger']} {r['title']}"), ('Ticker', lambda r: ('⭐ ' if r.get('star') == 'True' else '') + r['ticker'] + (' (repeat — reported last week)' if r.get('repeat') else '') + (' ⚠ UNVERIFIED — confirm on chart' if r['ticker'] in UNVERIFIED else '')),
            ('Slid below', lambda r: r['date']), ('Gap at cross', lambda r: pc(r['gap'])),
            ('Bars below', lambda r: r['bars']), ('Deepest', lambda r: f"{pc(r['deep'])} ({r['deepd']})"),
            ('First close above', lambda r: r.get('first_above', 'n/a') if r.get('first_above') != 'None' else '—'),
            ('Recovered', lambda r: f"{r['rec']} ({pc(r['recgap'])})" if r['rec'] != 'None' else 'ONGOING'),
            ('Beat market 6m', lambda r: (f"{float(r['rs']):+.1%}" if r.get('rs') not in (None, 'None') else 'n/a')),
            ('Volume vs before (info)', lambda r: (f"{float(r['vol_ratio']):.2f}x" if r.get('vol_ratio') not in (None, 'None') else 'n/a')),
            ('Rise from dip low (tag)', lambda r: (('⚠️ Weak bounce: ' if r.get('weak') in (True, 'True') else '') + f"{float(r['bounce']):+.1%}") if r.get('bounce') not in (None, 'None') else 'n/a'),
            ('Live now (not yet confirmed)', lambda r: r.get('live', 'n/a'))]
    DESC = {'current': "CURRENT rules — drop ≤ −1% or ≥2 bars below, span ≥ 60 days; recovery = 1 completed close above the SMA.",
            'best': ("BEST rules (simulation) — 20-month: ≤ −2% or ≥2 bars, ≥30 days, 2 month-end closes above; "
                     "50-month: ≤ −1% or ≥2 bars, ≥30 days, 2 month-end closes; 200-week: 14-day bars, 100-bar SMA (≈200 weeks), ≤ −2% or ≥3 bars, no minimum span, 4 consecutive 14-day closes above (≈8 weeks).")}
    def section(rn):
        f = lambda rows: [r for r in rows if r['rule'] == rn]
        R, N, O, E = f(rec), f(new), f(ongoing), f(early)
        return (f"<hr><h2>{'①' if rn == 'current' else '②'} {DESC[rn]}</h2>"
                f"<h3>✅ ETF recoveries this week ({len([r for r in R if r['ticker'] in ETF])})</h3>{tbl([r for r in R if r['ticker'] in ETF], cols)}"
                f"<h3>ℹ️ Stock recoveries this week — information only, no proven edge ({len([r for r in R if r['ticker'] not in ETF])})</h3>{tbl([r for r in R if r['ticker'] not in ETF], cols)}"
                f"<h3>⚠️ New episodes this week ({len(N)})</h3>{tbl(N, cols)}"
                f"<h3>Still below — recovery watch ({len(O)})</h3>{tbl(O, cols)}"
                f"<h3>👀 Early warning — crossed below, not yet confirmed ({len(E)})</h3>{tbl(E, cols)}")
    cnt = lambda rows, rn: sum(1 for r in rows if r['rule'] == rn)
    summary = ("<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th></th><th>Recoveries</th><th>New episodes</th><th>Still below</th><th>Early warning</th></tr>"
               + ''.join(f"<tr><td><b>{rn.upper()}</b></td><td>{cnt(rec, rn)}</td><td>{cnt(new, rn)}</td><td>{cnt(ongoing, rn)}</td><td>{cnt(early, rn)}</td></tr>" for rn in ('current', 'best'))
               + "</table>")
    star_note = ("<p>⭐ = recovery closed ≥5% above the SMA <b>and</b> the stock beat the market (VTI) over the prior 6 months. "
                 "In 2018–2026 data on today's stocks (in-sample; ⭐ was chosen after testing about 20 filters on the same data), ⭐ recoveries fell back "
                 "below the SMA within 3 months (13 weeks for 200w) 20% of the time vs 41% for unstarred. Part of this is mechanical "
                 "(a close 5% above the SMA must fall further to cross back). No evidence that ⭐ stocks beat unstarred ones over 12 months.</p>"
                 "<p><b>⚠️ Weak bounce (information only):</b> the recovery close is less than 25% above the lowest close of the dip. "
                 "Backtest (330 unique BEST stock recoveries, 2018–2025, in-sample thresholds): weak bounces were higher 12 months later 67% of the time (95% range 57–77%, same as random entry); "
                 "bounces of 50%+ were higher 84% (78–90%). Tracked live.</p>")
    # ETF status: always shown (ETFs have no rows above when they are all above their SMAs)
    def etf_cell(t, k):
        if t not in res: return '⚠ excluded'
        lv = res[t]['live'].get(k)
        if not lv: return 'n/a'
        below_best = any(not e['rec'] for e in res[t]['best'][k])
        return f"{'✅ above' if lv['above'] else '🔴 below'} ({lv['gap']:+.1%}){' · in episode' if below_best else ''}"
    from engine import BROAD
    def touch_cell(t):
        if t not in res or t not in BROAD: return '—'
        parts = []
        for lab in ('this month', 'last month'):
            x = res[t]['touch'].get(lab)
            if x: parts.append(f"{lab}: low {x['low_gap']:+.1%}" + (' 🟡 touched, ' + ('held' if x['close_above'] else 'closed below') if x['touched'] else ''))
        return '<br>'.join(parts)
    etf_rows = ''.join(f"<tr><td><b>{t}</b>{' (broad)' if t in BROAD else ''}</td><td>{(res[t]['live']['price'] if t in res else float('nan')):.2f}</td><td>{etf_cell(t, '20m')}</td><td>{etf_cell(t, '50m')}</td><td>{etf_cell(t, '200w')}</td><td>{touch_cell(t)}</td></tr>" for t in ETF)
    etf_table = ("<h3>A. ETF status — all 10 ETFs (live price vs SMA)</h3>"
                 "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>ETF</th><th>Price</th><th>A2 · 20-month</th><th>A1 · 50-month</th><th>A3 · 200-week</th><th>20-month SMA support test (broad ETFs, info only)</th></tr>"
                 + etf_rows + "</table><p>🟡 = the month's low came within 1% of (or below) the 20-month SMA. Broad ETFs 2003–2026: after a touch, 82% were higher 12 months later vs 81% for any random month (no edge), and 19% fell more than 20% within the year vs 13% random. The confirmed close-based recovery was stronger: 92% higher, worst −27% (51 cases). ETFs appear in the tables below only when they have a recovery, new episode, ongoing episode or early warning.</p>")
    # ---------- LEADING ALERTS (before the close that decides) ----------
    import calendar
    import engine as _eng
    pend_end = {}
    for kk in ('20m', '50m'):
        pend_end[kk] = date(today.year, today.month, calendar.monthrange(today.year, today.month)[1])
    pend_end['200w'] = _eng.BIWEEK_EPOCH + timedelta(days=14 * ((today - _eng.BIWEEK_EPOCH).days // 14 + 1) - 3)  # last Friday of the 14-day block (fix 2026-12-04)
    KEYN = {'20m': 2, '50m': 2, '200w': 4}
    approach, risk = [], []
    for code, title, tks, k in LEDGERS:
        for t in tks:
            if t not in res or k not in res[t]['prox']: continue
            px_ = res[t]['prox'][k]; in_ep = any(not e['rec'] for e in res[t]['best'][k])
            p = px_['p_above']
            if in_ep and p >= 0.20:
                approach.append(dict(kind='approach', rule='best', ledger=code, ledger_key=k, ticker=t, ref_date=str(today), price=px_['price'],
                                     required=px_['required'], gap=px_['gap'], days_left=px_['days_left'], odds=p, streak=px_['streak'],
                                     need=KEYN[k], period_end=str(pend_end[k])))
            elif not in_ep and px_['gap'] < 0 and (1 - p) >= 0.20:
                risk.append(dict(kind='breakdown_risk', rule='best', ledger=code, ledger_key=k, ticker=t, ref_date=str(today), price=px_['price'],
                                 required=px_['required'], gap=px_['gap'], days_left=px_['days_left'], odds=1 - p, period_end=str(pend_end[k])))
    approach_out = []
    for a_ in list(approach):
        if a_['ticker'] in ETF: continue
        s_ = _scr.screen_cached(a_['ticker'])
        if not s_['passed']: approach.remove(a_); approach_out.append(dict(a_, screen_fails='; '.join(s_['fails'])))
    approach.sort(key=lambda x: -x['odds']); risk.sort(key=lambda x: -x['odds'])
    def lead_tbl(rows, odds_label):
        if not rows: return '<p><i>None.</i></p>'
        h = ''.join(f'<th>{c}</th>' for c in ('List', 'Ticker', 'Price now', 'Close needed at period end', 'Distance', 'Trading days left', odds_label, 'Closes above so far'))
        b = ''.join(f"<tr><td>{r['ledger']}</td><td><b>{r['ticker']}</b></td><td>{r['price']:.2f}</td><td>{r['required']:.2f}</td><td>{r['gap']:+.1%}</td>"
                    f"<td>{r['days_left']} (to {r['period_end']})</td><td>{r['odds']:.0%}</td><td>{str(r.get('streak', '—')) + ' of ' + str(r['need']) if 'need' in r else '—'}</td></tr>" for r in rows)
        return f"<table border=1 cellpadding=5 style='border-collapse:collapse'><tr>{h}</tr>{b}</table>"
    leading_html = ("<hr><h2>🔭 Leading alerts — BEST rules (before the deciding close)</h2>"
        "<p>'Close needed' is exact: the SMA at period end includes that close, so the stock is at/above the SMA if it closes at or above the average of the previous n−1 completed closes. "
        "Odds are rough (random-walk model with the stock's own 60-day volatility). Checked against 2018–2026: predictions matched outcomes within 0–9 points, "
        "and were slightly optimistic in the 10–40% range. A recovery still needs 2 consecutive month-end closes (4 consecutive 14-day closes for 200-week).</p>"
        f"<h3>📈 Approaching recovery ({len(approach)}) — in an episode, odds ≥ 20% of closing above the SMA this period</h3>{lead_tbl(approach, 'Odds of closing above')}")
    # ---------- ALERT LOG (permanent) + live scorecard ----------
    import alertlog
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
    log_rows = [dict(kind='recovery', rule=r['rule'], ledger=r['ledger'], ticker=r['ticker'], ref_date=r['rec'], price=res[r['ticker']]['live']['price'] if False else None,
                     star=r.get('star'), bounce=r.get('bounce'), weak=r.get('weak')) for r in rec if not r.get('repeat')]
    log_rows += [dict(kind='screened_out', rule=r['rule'], ledger=r['ledger'], ticker=r['ticker'], ref_date=r['rec'], fails=r['screen_fails'], via='weekly')
                 for r in screened_out if not r.get('repeat')]
    for lr in log_rows:   # price at the confirming close
        t = lr['ticker']; lr['price'] = next((c for dd, c in _eng.LAST_DAILY[t] if str(dd) == lr['ref_date']), None)
    log_rows += [dict(kind='new_episode', rule=r['rule'], ledger=r['ledger'], ticker=r['ticker'], ref_date=r['qdate']) for r in new if not r.get('repeat')]
    log_rows += approach   # breakdown_risk removed from report and log (owner 2026-12-17)
    for lr in log_rows: lr.update(MOOD)
    added = alertlog.append(log_rows, today)
    def _above_at(t, k):
        def f(day):
            bars = res[t]['_mbars'] if k != '200w' else res[t]['_wbars']
            n = {'20m': 20, '50m': 50, '200w': 100}[k]; ds = [x for x, _ in bars]
            idx = [i for i, x in enumerate(ds) if x <= day]
            if not idx or ds[idx[-1]] < day - timedelta(days=7): return None
            i = idx[-1]; cl = [c for _, c in bars]
            return cl[i] >= sum(cl[i - n + 1:i + 1]) / n if i >= n - 1 else None
        return f
    alertlog.resolve_leading({(t, k): _above_at(t, k) for t in res for k in ('20m', '50m', '200w')}, today)
    sc = alertlog.scorecard(_eng.LAST_DAILY, _eng.LAST_DAILY.get('VTI', []), today)
    sc_rows = ''.join(f"<tr><td>{k}</td><td>{v['n']}</td><td>{v['higher']:.0%}</td><td>{v['median']:+.1%}</td><td>{v['beat_market']:.0%}</td></tr>" for k, v in sorted(sc['recovery'].items()))
    # ---------- RECOVERY FOLLOW-THROUGH (info only, added 2026-12-04) ----------
    # Every BEST recovery from the last 182 days: support = the SMA on the recovery bar; flag if any daily
    # close since has been <= support x 1.03. Backtest (175 stock recoveries 2018-25, in-sample): no fall-back
    # 88% higher at 12 months (median +51%) vs fell back 76% (median +15%). Caution flag, not a sell signal.
    NBARS = {'20m': 20, '50m': 50, '200w': 100}
    ft = []
    for code, title, tks, k in LEDGERS:
        for t in tks:
            if t not in res: continue
            bars = res[t]['_wbars'] if k == '200w' else res[t]['_mbars']; bd = [b[0] for b in bars]
            for e in res[t]['best'][k]:
                if not e['rec'] or (today - e['rec']).days > 182 or e['rec'] not in bd: continue
                i = bd.index(e['rec']); n = NBARS[k]
                if i < n - 1: continue
                sup = sum(c for _, c in bars[i-n+1:i+1]) / n
                after = [(dd, c) for dd, c in engine.LAST_DAILY.get(t, []) if dd > e['rec']]
                low = min(after, key=lambda x: x[1]) if after else None
                hit = next(((dd, c) for dd, c in after if c <= sup * 1.03), None)
                ft.append((code, t, e['rec'], sup, low, hit, (today - e['rec']).days))
    ft.sort(key=lambda r: (r[5] is None, r[0], r[1]))
    ft_rows = ''.join(f"<tr><td>{c}</td><td><b>{t}</b></td><td>{r}</td><td>{s:.2f}</td><td>{(f'{lo[1]:.2f} ({lo[0]})') if lo else 'no closes yet'}</td>"
                      f"<td>{'⚠️ Fell back to SMA zone on ' + str(h[0]) if h else '✅ Holding'}</td><td>{d}</td></tr>" for c, t, r, s, lo, h, d in ft)
    follow_html = ("<hr><h2>🧭 Recovery follow-through — BEST recoveries from the last 6 months</h2>"
        "<p>Support = the SMA on the day the recovery was confirmed. ⚠️ = a daily close has come back to within 3% of that support. "
        "Backtest (175 stock recoveries, 2018–2025, in-sample on today's stocks): recoveries that held were higher 12 months later 88% of the time "
        "(median +51%) vs 76% (median +15%) for those that fell back. A caution flag only — selling on dips made results worse in testing.</p>"
        + (f"<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>List</th><th>Ticker</th><th>Recovered</th><th>Support (SMA)</th>"
           f"<th>Lowest close since</th><th>Status</th><th>Days since</th></tr>{ft_rows}</table>" if ft else "<p><i>No BEST recoveries in the last 6 months.</i></p>"))
    log_html = (f"<hr><h2>📒 Alert log — real alerts, scored as they mature</h2><p>{sc['logged_total'] - sc['by_kind'].get('breakdown_risk', 0)} alerts logged permanently so far "
                f"({', '.join(f'{k}: {v}' for k, v in sc['by_kind'].items() if k != 'breakdown_risk')}); {added} added this run. Recovery alerts are scored at 3, 6 and 12 months; "
                "leading alerts are scored when their period ends.</p>"
                + (f"<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>Rule · horizon</th><th>Scored</th><th>Higher</th><th>Median</th><th>Beat market</th></tr>{sc_rows}</table>"
                   if sc_rows else "<p><i>No logged recovery is old enough to score yet (first scores arrive 3 months after the first logged recovery).</i></p>"))
    import engine as _eng
    probs = ("<h3>⚠ Data problems — excluded from this report (no alerts for these tickers)</h3><ul>"
             + ''.join(f"<li><b>{t}</b>: {html.escape(r)}</li>" for t, r in sorted(_eng.PROBLEMS.items())) + "</ul>") if _eng.PROBLEMS else "<p>Data check: all tickers passed.</p>"
    so_rows = [(r['rule'].upper(), f"{r['ledger']} {r['title']}", r['ticker'], 'Recovered ' + r['rec'], r['screen_fails']) for r in screened_out if not r.get('repeat')] +               [('BEST', a_['ledger'], a_['ticker'], f"Approaching recovery ({a_['odds']:.0%} odds)", a_['screen_fails']) for a_ in approach_out]
    screen_html = (GATE_NOTE + f"<h3>🚫 Failed the alert screen — not alerted ({len(so_rows)})</h3>" +
                   ("<p><i>None.</i></p>" if not so_rows else "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>Rule</th><th>List</th><th>Ticker</th><th>Event</th><th>Failed</th></tr>"
                    + ''.join(f"<tr><td>{a}</td><td>{b}</td><td><b>{c}</b></td><td>{d}</td><td>{html.escape(e)}</td></tr>" for a, b, c, d, e in so_rows) + "</table>"))
    # Friday alerts folded into this Saturday report (owner 2026-12-14): weekly MACD (ETFs + IJR) and the panic check for Friday's close.
    EXTRA_HTML = ''
    try:
        import engine, macd
        _dm = {t: engine.LAST_DAILY[t] for t in ETF if t in engine.LAST_DAILY}
        for _t in macd.ETFS_EXTRA: _dm[_t] = engine.fetch(_t)
        _mh = macd.check(today, _dm)
        EXTRA_HTML += (_mh + macd.HISTORY_NOTE) if _mh else "<p><b>📈 Weekly MACD (ETFs + IJR, rising through −0.75):</b> no new crosses this week.</p>"
    except Exception as _e:
        EXTRA_HTML += f"<h2>⚠️ Weekly MACD check failed: {html.escape(str(_e))}</h2>"
    try:   # monthly MACD catch-up (alert log stops repeats from the month-end instant email)
        _dmm = dict(engine.LAST_DAILY); _dmm.update({_t: engine.fetch(_t) for _t in macd.ETFS_EXTRA})
        EXTRA_HTML += macd.check_monthly(today, _dmm) or "<p><b>📈 Monthly MACD (all tickers, rising through −0.75):</b> no new crosses.</p>"
        EXTRA_HTML += macd.check_double(today, _dmm) or "<p><b>📈 Weekly + monthly MACD crossed above signal (all tickers, within 6 weeks):</b> none new.</p>"
    except Exception as _e:
        EXTRA_HTML += f"<h2>⚠️ Monthly MACD check failed: {html.escape(str(_e))}</h2>"
    try:
        import panic
        EXTRA_HTML += panic.check(today) or ''
    except Exception as _e:
        EXTRA_HTML += f"<h2>⚠️ Panic check failed: {html.escape(str(_e))}</h2>"
    def _tk(rows): return ', '.join(sorted({r['ticker'] for r in rows})) or 'none'
    _best = [r for r in rec if r['rule'] == 'best' and not r.get('repeat')]
    _etf_r = [r for r in _best if r['ticker'] in ETF]; _stk_r = [r for r in _best if r['ticker'] not in ETF]
    _new = [r for r in new if r['rule'] == 'best' and not r.get('repeat')]
    _ft_warn = [r for r in ft if r[5]]
    _appr = ', '.join(f"{a_['ticker']} {a_['odds']:.0%}" for a_ in approach[:8])
    _scored = sum(v['n'] for v in sc['recovery'].values())
    EXEC = ("<div style='border:2px solid #1f3864;padding:12px;margin-bottom:16px'>"
            f"<h2 style='margin-top:0'>Executive summary — week ending {out['last_week_end']}</h2><table cellpadding=6 style='border-collapse:collapse'>"
            f"<tr><td><b>ETF recoveries (main signal)</b></td><td>{len(_etf_r)}</td><td>{_tk(_etf_r)}</td></tr>"
            f"<tr><td><b>Stock recoveries passing the screen</b> (information only)</td><td>{len(_stk_r)}</td><td>{_tk(_stk_r)}</td></tr>"
            f"<tr><td><b>New declines below the average</b></td><td>{len(_new)}</td><td>{_tk(_new)}</td></tr>"
            f"<tr><td><b>Approaching recovery</b> (≥20% odds this period)</td><td>{len(approach)}</td><td>{_appr or 'none'}</td></tr>"
            f"<tr><td><b>Recent recoveries slipping back</b></td><td>{len({r[1] for r in _ft_warn})}</td><td>{', '.join(sorted({r[1] for r in _ft_warn})) or 'none'}</td></tr>"
            f"<tr><td><b>Data problems</b></td><td>{len(_eng.PROBLEMS)}</td><td>{', '.join(sorted(_eng.PROBLEMS)) or 'all tickers passed'}</td></tr>"
            f"<tr><td><b>Track record</b></td><td>{_scored}</td><td>{'recovery checks scored so far' if _scored else 'none scored yet — first 3-month results due 3 months after the first logged recovery'}</td></tr>"
            "</table><p><b>Bottom line:</b> on data the rules never saw, ETF recoveries were higher 12 months later in 14 of 18 market episodes (78%), not clearly better than random; "
            "stock signals have no proven edge and are information only. MACD and market-mood items are below. Not investment advice.</p></div>"
            "<h2>Detail</h2>")
    body = (f"{EXEC}<h2>Weekly SMA recovery monitor — {today} — two rule sets side by side</h2>"
            f"<p>Window: recoveries/new episodes closed after {since} (previous week re-shown as 'repeat'). Completed bars only "
            f"(last month-end {out['last_month_end']}, last week-end {out['last_week_end']}).</p>{MOOD_HTML}{EXTRA_HTML}<p><b>Tested on data the rules never saw (2000–2017):</b> ETF recoveries won 86% at 12 months vs 73% for random entry, but counted by market episode it is 14 of 18 (78%, 95% range 56–94%) — not clearly better than random. <b>Stock recoveries won 64% vs 65% random (750 recoveries) — no proven edge; stock signals are information only.</b> The stock edge appears only in 2018–2025, the years the rules were picked on.</p>{summary}{screen_html}{probs}{star_note}{etf_table}{leading_html}{follow_html}"
            + section('current') + section('best') +
            log_html + "<p><i>Independent engine (Claude), raw Yahoo daily data. Signal history only — not investment advice.</i></p>")
    open('alert.html', 'w', encoding='utf-8').write(body)
    print(json.dumps({rn: {'recoveries': cnt(rec, rn), 'new': cnt(new, rn), 'ongoing': cnt(ongoing, rn), 'early_warning': cnt(early, rn)} for rn in ('current', 'best')}))


if __name__ == '__main__':
    main()
