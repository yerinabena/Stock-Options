"""Leading-alert math + historical calibration.
At any day inside a period, the close needed at period end for close >= SMA(n) is the mean of the
previous n-1 completed closes (exact). Odds use a random-walk model with the stock's recent volatility."""
import math, statistics
def norm_cdf(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def odds_close_above(price, required, daily_vol, days_left):
    """Rough chance (random-walk assumption) that the period-end close is >= required."""
    if days_left <= 0: return 1.0 if price >= required else 0.0
    sd = daily_vol * math.sqrt(days_left)
    return 1 - norm_cdf(math.log(required / price) / sd) if sd > 0 else float(price >= required)
def daily_vol(closes, n=60):
    r = [math.log(closes[i] / closes[i-1]) for i in range(max(1, len(closes)-n), len(closes))]
    return statistics.pstdev(r) if len(r) > 5 else 0.02
if __name__ == '__main__':
    import pickle
    from datetime import date
    from engine import STK, ETF, period_ends
    data = pickle.load(open('daily_cache.pkl', 'rb'))
    # calibration: for every ticker, every month 2018-2026, 10 trading days before month-end,
    # predict P(month-end close >= 20m SMA) and compare with what happened. Only cases currently BELOW the SMA
    # (recovery odds) and currently ABOVE (break-below odds) are scored separately.
    buckets = {'recover': {}, 'break': {}}
    for t in ETF + STK:
        d = data[t]; m = period_ends(d, lambda x: (x.year, x.month)); mcl = [c for _, c in m]
        idx = {dd: i for i, (dd, _) in enumerate(d)}
        for k in range(20, len(m) - 1):
            me_date = m[k][0]
            if me_date < date(2018, 1, 1): continue
            i_me = idx[me_date]
            month_days = [x for x in d if (x[0].year, x[0].month) == (me_date.year, me_date.month)]
            if len(month_days) < 12: continue
            j = idx[month_days[-11][0]]                      # 10 trading days before month-end
            price = d[j][1]; required = sum(mcl[k-19:k]) / 19
            sma_now = (sum(mcl[k-19:k]) + price) / 20
            p = odds_close_above(price, required, daily_vol([c for _, c in d[:j+1]]), 10)
            happened = mcl[k] >= sum(mcl[k-19:k+1]) / 20
            side = 'recover' if price < sma_now else 'break'
            outcome = happened if side == 'recover' else (not happened)
            prob = p if side == 'recover' else 1 - p
            b = min(int(prob * 10), 9)
            buckets[side].setdefault(b, []).append((prob, outcome))
    for side, B in buckets.items():
        print(f"\n== {side.upper()} odds (10 trading days before month-end, 20-month SMA, 101 tickers 2018-2026)")
        print("  predicted range | cases | avg predicted | actually happened")
        for b in sorted(B):
            v = B[b]; print(f"  {b*10:>3}-{b*10+10:<3}%     | {len(v):>5} | {statistics.mean(p for p,_ in v):>6.0%}        | {sum(o for _,o in v)/len(v):>6.0%}")
