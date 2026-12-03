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
LOOKBACK = int(sys.argv[1]) if len(sys.argv) > 1 else 7
# Catch-up window: also report events from the previous week, so a single failed or skipped
# Saturday run never loses a recovery. Events older than LOOKBACK are tagged as a repeat.
CATCHUP = 2 * LOOKBACK


def main():
    today = datetime.now(timezone.utc).date()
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
    out = dict(run_date=str(today), since=str(since), recoveries=rec, new_episodes=new, ongoing=ongoing, early_warning=early,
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
            ('Live now (not yet confirmed)', lambda r: r.get('live', 'n/a'))]
    DESC = {'current': "CURRENT rules — drop ≤ −1% or ≥2 bars below, span ≥ 60 days; recovery = 1 completed close above the SMA.",
            'best': ("BEST rules (simulation) — 20-month: ≤ −2% or ≥2 bars, ≥30 days, 2 month-end closes above; "
                     "50-month: ≤ −1% or ≥2 bars, ≥30 days, 2 month-end closes; 200-week: ≤ −2% or ≥3 bars, no minimum span, 8 Friday closes above.")}
    def section(rn):
        f = lambda rows: [r for r in rows if r['rule'] == rn]
        R, N, O, E = f(rec), f(new), f(ongoing), f(early)
        return (f"<hr><h2>{'①' if rn == 'current' else '②'} {DESC[rn]}</h2>"
                f"<h3>✅ Recoveries this week ({len(R)})</h3>{tbl(R, cols)}"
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
                 "(a close 5% above the SMA must fall further to cross back). No evidence that ⭐ stocks beat unstarred ones over 12 months.</p>")
    # ETF status: always shown (ETFs have no rows above when they are all above their SMAs)
    def etf_cell(t, k):
        if t not in res: return '⚠ excluded'
        lv = res[t]['live'].get(k)
        if not lv: return 'n/a'
        below_best = any(not e['rec'] for e in res[t]['best'][k])
        return f"{'✅ above' if lv['above'] else '🔴 below'} ({lv['gap']:+.1%}){' · in episode' if below_best else ''}"
    etf_rows = ''.join(f"<tr><td><b>{t}</b></td><td>{(res[t]['live']['price'] if t in res else float('nan')):.2f}</td><td>{etf_cell(t, '20m')}</td><td>{etf_cell(t, '50m')}</td><td>{etf_cell(t, '200w')}</td></tr>" for t in ETF)
    etf_table = ("<h3>A. ETF status — all 10 ETFs (live price vs SMA)</h3>"
                 "<table border=1 cellpadding=5 style='border-collapse:collapse'><tr><th>ETF</th><th>Price</th><th>A2 · 20-month</th><th>A1 · 50-month</th><th>A3 · 200-week</th></tr>"
                 + etf_rows + "</table><p>ETFs appear in the tables below only when they have a recovery, new episode, ongoing episode or early warning.</p>")
    import engine as _eng
    probs = ("<h3>⚠ Data problems — excluded from this report (no alerts for these tickers)</h3><ul>"
             + ''.join(f"<li><b>{t}</b>: {html.escape(r)}</li>" for t, r in sorted(_eng.PROBLEMS.items())) + "</ul>") if _eng.PROBLEMS else "<p>Data check: all tickers passed.</p>"
    body = (f"<h2>Weekly SMA recovery monitor — {today} — two rule sets side by side</h2>"
            f"<p>Window: recoveries/new episodes closed after {since} (previous week re-shown as 'repeat'). Completed bars only "
            f"(last month-end {out['last_month_end']}, last week-end {out['last_week_end']}).</p>{summary}{probs}{star_note}{etf_table}"
            + section('current') + section('best') +
            "<p><i>Independent engine (Claude), raw Yahoo daily data. Signal history only — not investment advice.</i></p>")
    open('alert.html', 'w', encoding='utf-8').write(body)
    print(json.dumps({rn: {'recoveries': cnt(rec, rn), 'new': cnt(new, rn), 'ongoing': cnt(ongoing, rn), 'early_warning': cnt(early, rn)} for rn in ('current', 'best')}))


if __name__ == '__main__':
    main()
