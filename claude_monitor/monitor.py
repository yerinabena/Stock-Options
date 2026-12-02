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
    rec, new, ongoing, early = [], [], [], []
    for code, title, tks, k in LEDGERS:
        for t in tks:
            for e in res[t][k]:
                row = dict(ledger=code, title=title, ticker=t, **{x: str(v) for x, v in e.items()})
                lv = res[t]['live'].get(k); row['live'] = (f"{'ABOVE' if lv['above'] else 'below'} ({lv['gap']:+.1%}) @ {res[t]['live']['date']}" if lv else 'n/a')
                if e['rec'] and e['rec'] > since_catch: row['repeat'] = e['rec'] <= since; rec.append(row)
                if e['qdate'] > since_catch: row['repeat'] = e['qdate'] <= since; new.append(row)   # first met the de-noise rule this week
                if not e['rec']: ongoing.append(row)
            for e in res[t]['pending'][k]:                # crossed below, not yet confirmed
                row = dict(ledger=code, title=title, ticker=t, **{x: str(v) for x, v in e.items()})
                lv = res[t]['live'].get(k); row['live'] = (f"{'ABOVE' if lv['above'] else 'below'} ({lv['gap']:+.1%}) @ {res[t]['live']['date']}" if lv else 'n/a')
                early.append(row)
    out = dict(run_date=str(today), since=str(since), recoveries=rec, new_episodes=new, ongoing=ongoing, early_warning=early,
               last_month_end=res[ETF[0]]['last_month_end'], last_week_end=res[ETF[0]]['last_week_end'])
    json.dump(out, open('alert.json', 'w'), indent=1)
    def tbl(rows, cols):
        if not rows: return '<p><i>None.</i></p>'
        h = ''.join(f'<th>{c}</th>' for c, _ in cols)
        b = ''.join('<tr>' + ''.join(f'<td>{html.escape(f(r))}</td>' for _, f in cols) + '</tr>' for r in rows)
        return f'<table border="1" cellpadding="5" style="border-collapse:collapse">{"<tr>"+h+"</tr>"}{b}</table>'
    pc = lambda x: f"{float(x)*100:+.2f}%"
    cols = [('Ledger', lambda r: f"{r['ledger']} {r['title']}"), ('Ticker', lambda r: r['ticker'] + (' (repeat — reported last week)' if r.get('repeat') else '') + (' ⚠ UNVERIFIED — confirm on chart' if r['ticker'] in UNVERIFIED else '')),
            ('Slid below', lambda r: r['date']), ('Gap at cross', lambda r: pc(r['gap'])),
            ('Bars below', lambda r: r['bars']), ('Deepest', lambda r: f"{pc(r['deep'])} ({r['deepd']})"),
            ('Recovered', lambda r: f"{r['rec']} ({pc(r['recgap'])})" if r['rec'] != 'None' else 'ONGOING'),
            ('Live now (not yet confirmed)', lambda r: r.get('live', 'n/a'))]
    body = (f"<h2>Weekly SMA recovery monitor — {today}</h2>"
            f"<p>Window: recoveries/new episodes closed after {since}. Completed bars only "
            f"(last month-end {out['last_month_end']}, last week-end {out['last_week_end']}).</p>"
            f"<h3>✅ Recoveries this week ({len(rec)})</h3>{tbl(rec, cols)}"
            f"<h3>⚠️ New episodes this week ({len(new)})</h3>{tbl(new, cols)}"
            f"<h3>Still below — recovery watch ({len(ongoing)})</h3>{tbl(ongoing, cols)}"
            f"<h3>👀 Early warning — crossed below, not yet confirmed ({len(early)})</h3>{tbl(early, cols)}"
            "<p><i>Independent engine (Claude), raw Yahoo daily data. Signal history only — not investment advice.</i></p>")
    open('alert.html', 'w', encoding='utf-8').write(body)
    print(json.dumps({'recoveries': len(rec), 'new': len(new), 'ongoing': len(ongoing), 'early_warning': len(early)}))


if __name__ == '__main__':
    main()
