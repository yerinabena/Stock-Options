"""Permanent alert log (append-only JSONL) + live scorecard from REAL alerts (not backtests)."""
import json, os, statistics
from datetime import date, timedelta
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alert_log.jsonl')
def _key(e): return (e['kind'], e.get('rule'), e.get('ledger'), e['ticker'], e.get('ref_date'))
def load():
    if not os.path.exists(LOG): return []
    return [json.loads(l) for l in open(LOG, encoding='utf-8') if l.strip()]
def append(entries, logged_on):
    seen = {_key(e) for e in load()}; new = []
    for e in entries:
        e = dict(e, logged_on=str(logged_on))
        if _key(e) not in seen: new.append(e); seen.add(_key(e))
    with open(LOG, 'a', encoding='utf-8') as f:
        for e in new: f.write(json.dumps(e, default=str) + '\n')
    return len(new)
def _px(series, d):  # first close on/after d
    for dd, c in series:
        if dd >= d: return c
def scorecard(daily, vti, today):
    """Score logged alerts whose horizon has passed. daily: ticker -> [(date, close)]."""
    L = load(); rows = []
    for e in L:
        if e['kind'] in ('recovery', 'screened_out') and e.get('price') and e['ticker'] in daily:
            d0 = date.fromisoformat(e['ref_date']); p0 = float(e['price'])
            for h, days in (('3m', 91), ('6m', 182), ('12m', 365)):
                if d0 + timedelta(days=days) <= today:
                    p1 = _px(daily[e['ticker']], d0 + timedelta(days=days)); v0 = _px(vti, d0); v1 = _px(vti, d0 + timedelta(days=days))
                    if p1 and v0 and v1: rows.append((e['kind'], e.get('rule'), h, p1 / p0 - 1, (p1 / p0) - (v1 / v0)))
        if e['kind'] in ('approach', 'breakdown_risk') and e.get('period_end') and date.fromisoformat(e['period_end']) < today and 'outcome' in e:
            rows.append((e['kind'], e.get('rule'), 'odds', float(e['odds']), float(e['outcome'])))
    out = {'logged_total': len(L), 'by_kind': {}}
    for e in L: out['by_kind'][e['kind']] = out['by_kind'].get(e['kind'], 0) + 1
    rec = {}
    for kind, rule, h, r, x in rows:
        if kind == 'recovery': rec.setdefault((rule, h), []).append((r, x))
        if kind == 'screened_out': rec.setdefault((f'{rule} SCREENED-OUT', h), []).append((r, x))   # did the screen block winners or losers?
    out['recovery'] = {f'{k[0]} {k[1]}': dict(n=len(v), higher=sum(r > 0 for r, _ in v) / len(v), median=statistics.median(r for r, _ in v),
                                             beat_market=sum(x > 0 for _, x in v) / len(v)) for k, v in rec.items()}
    return out
def resolve_leading(bars_by_ticker_key, today):
    """After a leading alert's period ends, record what actually happened (close >= SMA at period end)."""
    L = load(); changed = False
    for e in L:
        if e['kind'] in ('approach', 'breakdown_risk') and 'outcome' not in e and date.fromisoformat(e['period_end']) < today:
            res = bars_by_ticker_key.get((e['ticker'], e['ledger_key']))
            if res is None: continue
            above = res(date.fromisoformat(e['period_end']))
            if above is None: continue
            e['outcome'] = int(above) if e['kind'] == 'approach' else int(not above); changed = True
    if changed:
        with open(LOG, 'w', encoding='utf-8') as f:
            for e in L: f.write(json.dumps(e, default=str) + '\n')
