"""Self-test run before any alert is produced. Any failure raises -> no alert, a FAILED email instead."""
from datetime import date
from engine import period_ends, PROBLEMS, RULESETS
KNOWN = {  # verified answers (2026-12-02): (ticker, ruleset, ledger) -> {slid-below date: recovery date or None}
    ('AAPL', 'best', '20m'): {'2018-12-31': '2019-04-30', '2019-05-31': '2019-07-31', '2022-06-30': '2022-08-31',
                              '2022-09-30': '2023-04-28', '2025-05-30': '2025-09-30'},
    ('GEN', 'best', '20m'): {'2026-09-30': '2026-11-30'},
    ('XLP', 'current', '50m'): {'2018-04-30': '2018-06-29'},
    ('XLI', 'current', '50m'): {'2020-03-31': '2020-07-31'},
    ('XLP', 'best', '200w'): {'2018-03-23': '2018-08-24', '2020-03-20': '2020-05-29'},   # 14-day bars, 100-bar SMA, 4 closes
}
def run(res, daily_all=None):
    errs = []
    # 1. invariants on every episode
    for t, r in res.items():
        for rn in RULESETS:
            for key in ('20m', '50m', '200w'):
                eps = sorted(r[rn][key], key=lambda e: e['date']); prev_end = None
                for e in eps:
                    if e['rec'] and not e['rec'] > e['date']: errs.append(f'{t} {rn} {key} {e["date"]}: recovery not after crossing')
                    if e['qdate'] and e['qdate'] < e['date']: errs.append(f'{t} {rn} {key} {e["date"]}: qualified before crossing')
                    if e['deep'] > 0: errs.append(f'{t} {rn} {key} {e["date"]}: deepest gap positive')
                    if e['first_above'] and e['rec'] and e['first_above'] > e['rec']: errs.append(f'{t} {rn} {key}: first close above after recovery')
                    if e.get('star') and not (e['recgap'] is not None and e['recgap'] >= 0.05): errs.append(f'{t} {rn} {key}: star without 5% margin')
                    if prev_end is not None and e['date'] <= prev_end: errs.append(f'{t} {rn} {key} {e["date"]}: overlapping episodes')
                    prev_end = e['rec'] or date.max
    # 2. known answers (dates only; skipped if the ticker was quarantined this run)
    for (t, rn, key), exp in KNOWN.items():
        if t not in res: continue
        got = {str(e['date']): (str(e['rec']) if e['rec'] else None) for e in res[t][rn][key]}
        for slid, rec in exp.items():
            if got.get(slid, 'MISSING') != rec: errs.append(f'known answer {t} {rn} {key} {slid}: expected {rec}, got {got.get(slid, "MISSING")}')
    # 3. independent SMA recomputation for 3 tickers (no shared helper)
    if daily_all:
        for t in ('AAPL', 'QQQ', 'MSFT'):
            if t not in daily_all or t not in res: continue
            last = {}
            for dd, c in daily_all[t]: last[(dd.year, dd.month)] = c
            cl = [last[k] for k in sorted(last)]
            mine = sum(cl[-20:]) / 20; eng = res[t]['live'].get('20m', {}).get('sma')
            if eng is None or abs(mine - eng) / mine > 1e-9: errs.append(f'SMA mismatch {t}: independent {mine} vs engine {eng}')
    if errs: raise AssertionError('SELF-TEST FAILED:\n' + '\n'.join(errs[:30]))
    return f'self-test passed ({len(res)} tickers, {len(KNOWN)} known answers, invariants, SMA recheck)'
