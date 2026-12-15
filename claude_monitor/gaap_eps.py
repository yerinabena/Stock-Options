"""GAAP diluted EPS growth, last 12 months vs the 12 months before, from SEC companyfacts (owner rule 2026-12-14).
Computed two independent ways; if they disagree the result is None (screen counts it as a fail).
  A: sum of the last 4 fiscal quarters (Q4 = full year - 9-month YTD)
  B: full year, or YTD + prior full year - prior YTD
Each period uses its LATEST-filed value, so stock splits are restated. Prior 12-month EPS <= 0 -> None (growth undefined)."""
from datetime import date, timedelta
D = date.fromisoformat
def _days(k): return (D(k[1]) - D(k[0])).days
def _near(a, b, tol=7): return abs((D(a) - D(b)).days) <= tol
def periods(us_gaap):
    best = {}
    for r in us_gaap.get('EarningsPerShareDiluted', {}).get('units', {}).get('USD/shares', []):
        if r.get('form') not in ('10-K', '10-Q', '10-K/A', '10-Q/A') or 'start' not in r: continue
        k = (r['start'], r['end'])
        if k not in best or r['filed'] > best[k][1]: best[k] = (r['val'], r['filed'])
    return {k: v[0] for k, v in best.items()}
def _quarters(P):
    Q = {k[1]: v for k, v in P.items() if 80 <= _days(k) <= 100}
    for k, v in P.items():
        if 350 <= _days(k) <= 380 and k[1] not in Q:
            nine = next((v2 for k2, v2 in P.items() if _near(k2[0], k[0]) and 260 <= _days(k2) <= 285), None)
            if nine is not None: Q[k[1]] = v - nine
    return Q
def _ttm_a(Q, end):
    ends = [e for e in Q if D(end) - timedelta(days=350) < D(e) <= D(end) + timedelta(days=7)]
    return sum(Q[e] for e in ends) if len(ends) == 4 else None
def _ttm_b(P, end):
    for k, v in P.items():
        if _near(k[1], end, 3) and 350 <= _days(k) <= 380: return v
    for k, v in P.items():
        if not _near(k[1], end, 3) or _days(k) > 300: continue
        S = D(k[0])
        fy = next((v2 for k2, v2 in P.items() if _near(k2[1], str(S - timedelta(days=1))) and 350 <= _days(k2) <= 380), None)
        py = next((v2 for k2, v2 in P.items() if _near(k2[0], str(S - timedelta(days=365))) and _near(k2[1], str(D(k[1]) - timedelta(days=365)))), None)
        if fy is not None and py is not None: return fy + v - py
    return None
def _agree(x, y): return x is not None and y is not None and abs(x - y) <= max(0.02, 0.01 * abs(x))
def growth(us_gaap):
    """Returns (growth or None, detail dict)."""
    P = periods(us_gaap)
    if not P: return None, {'why': 'no us-gaap diluted EPS'}
    Q = _quarters(P); end = max(k[1] for k in P)
    prev = min({k[1] for k in P}, key=lambda e: abs((D(e) - (D(end) - timedelta(days=365))).days))
    if not _near(prev, str(D(end) - timedelta(days=365)), 10): return None, {'why': 'no year-ago period'}
    a1, a0, b1, b0 = _ttm_a(Q, end), _ttm_a(Q, prev), _ttm_b(P, end), _ttm_b(P, prev)
    d = dict(end=end, A=(a1, a0), B=(b1, b0))
    if not (_agree(a1, b1) and _agree(a0, b0)): d['why'] = 'methods disagree'; return None, d
    if a0 <= 0: d['why'] = 'prior 12-month EPS <= 0'; return None, d
    return a1 / a0 - 1, d
def ttm(us_gaap):
    """Current 12-month GAAP diluted EPS ($/share), two methods must agree, else None (owner rule 2026-12-14: > $5)."""
    P = periods(us_gaap)
    if not P: return None
    end = max(k[1] for k in P); a, b = _ttm_a(_quarters(P), end), _ttm_b(P, end)
    return a if _agree(a, b) else None
