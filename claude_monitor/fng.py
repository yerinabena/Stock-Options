"""Simulated Fear & Greed (0-100), modeled on CNN's published 7-signal method with free Yahoo data.
Each signal is scored 0-100 as its percentile vs the prior 2 years (504 trading days); the index is the average.
  1 Momentum      S&P 500 vs its 125-day average                         (^GSPC)
  2 Strength      sector ETFs near 52-week highs minus near lows          (11 SPDR sectors; CNN uses NYSE new highs/lows)
  3 Breadth       equal-weight vs cap-weight S&P, 20-day                  (RSP/SPY; CNN uses McClellan volume summation)
  4 Options fear  VIX 9-day vs 30-day (inverted)                          (^VIX9D/^VIX; CNN uses the put/call ratio)
  5 Junk bonds    high-yield vs investment-grade, 20-day                  (HYG/LQD)
  6 Volatility    VIX vs its 50-day average (inverted)                    (^VIX)
  7 Safe haven    stocks vs Treasuries, 20-day                            (SPY vs IEF)
Not CNN's number: 3 of the 7 signals use stand-ins. Bands follow CNN: 0-25 Extreme Fear, 25-45 Fear,
45-55 Neutral, 55-75 Greed, 75-100 Extreme Greed."""
import json, time, urllib.request
from datetime import datetime, timezone, timedelta, date
E0 = datetime(1970, 1, 1, tzinfo=timezone.utc)
TICK = ['^GSPC', '^VIX', '^VIX9D', 'SPY', 'RSP', 'HYG', 'LQD', 'IEF',
        'XLB', 'XLE', 'XLF', 'XLI', 'XLK', 'XLP', 'XLU', 'XLV', 'XLY', 'XLRE', 'XLC']


def closes(t):
    u = (f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(t)}"
         f"?period1=1104537600&period2={int(time.time())}&interval=1d")
    for i in range(3):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60))['chart']['result'][0]
            return {(E0 + timedelta(seconds=s)).date(): c for s, c in zip(r['timestamp'], r['indicators']['quote'][0]['close']) if c}
        except Exception:
            if i == 2:
                raise
            time.sleep(3)


def band(x):
    return 'Extreme Fear' if x < 25 else 'Fear' if x < 45 else 'Neutral' if x <= 55 else 'Greed' if x <= 75 else 'Extreme Greed'


EMOJI = {'Extreme Fear': '😱', 'Fear': '😨', 'Neutral': '😐', 'Greed': '😎', 'Extreme Greed': '🤑'}


def build():
    """Returns ({date: (score, n_signals)}, {date: vix_close})."""
    D = {t: closes(t) for t in TICK}
    days = sorted(d for d in D['^GSPC'] if all(d in D[t] for t in ('^VIX', 'SPY', 'RSP', 'HYG', 'LQD', 'IEF')))
    s = lambda t: [D[t].get(d) for d in days]
    g, vix, v9, spy, rsp, hyg, lqd, ief = (s(t) for t in ('^GSPC', '^VIX', '^VIX9D', 'SPY', 'RSP', 'HYG', 'LQD', 'IEF'))
    sec = [s(t) for t in TICK[8:]]
    raw = {k: [None] * len(days) for k in range(1, 8)}
    for i in range(252, len(days)):
        raw[1][i] = g[i] / (sum(g[i - 124:i + 1]) / 125) - 1
        hi = lo = n = 0
        for c in sec:
            w = [x for x in c[i - 251:i + 1] if x]
            if len(w) < 200 or not c[i]:
                continue
            n += 1; hi += c[i] >= max(w) * 0.95; lo += c[i] <= min(w) * 1.05
        raw[2][i] = (hi - lo) / n if n else None
        raw[3][i] = (rsp[i] / rsp[i - 20]) - (spy[i] / spy[i - 20])
        raw[4][i] = -(v9[i] / vix[i]) if v9[i] else None
        raw[5][i] = (hyg[i] / hyg[i - 20]) - (lqd[i] / lqd[i - 20])
        raw[6][i] = -(vix[i] / (sum(vix[i - 49:i + 1]) / 50))
        raw[7][i] = (spy[i] / spy[i - 20]) - (ief[i] / ief[i - 20])
    out = {}
    for i in range(756, len(days)):
        sc = []
        for k in range(1, 8):
            x = raw[k][i]
            if x is None:
                continue
            hist = [y for y in raw[k][i - 504:i] if y is not None]
            if len(hist) < 250:
                continue
            sc.append(100 * sum(y <= x for y in hist) / len(hist))
        if len(sc) >= 5:
            out[days[i]] = (round(sum(sc) / len(sc), 1), len(sc))
    return out, D['^VIX']


def latest():
    """(date, score, band, emoji, vix) for the most recent close; raises on data failure."""
    F, V = build()
    d = max(F); sc = F[d][0]; b = band(sc)
    return d, sc, b, EMOJI[b], V.get(d)


if __name__ == '__main__':
    F, V = build()
    json.dump({str(k): v for k, v in F.items()}, open('fng_sim.json', 'w'))
    for d in ('2018-01-26', '2018-12-24', '2020-03-16', '2021-11-08', '2022-06-16', '2022-10-12', '2023-07-31', '2024-08-05', '2025-04-08'):
        k = min(F, key=lambda x: abs((x - date.fromisoformat(d)).days)); print(d, F[k][0], band(F[k][0]))
    k = max(F); print('latest', k, F[k], band(F[k][0]), 'VIX', V.get(k))
