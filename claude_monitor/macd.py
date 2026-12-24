"""Weekly MACD alert (owner request 2026-12-12): MACD line (12, 26, 9 EMA on weekly closes, TradingView defaults)
rising and crossing above -0.75 on a COMPLETED week ("wait for timeframe closes"). ETFs only.
Information only. Note: MACD is in dollars, so -0.75 means a much smaller move for a $600 ETF than a $60 one."""
from datetime import date, timedelta
import alertlog

LEVEL = -0.75
# Backtest 2026-12-12 (13 ETFs, full Yahoo history): 131 signals, 79% higher 12 months later (median +15%, worst -48%)
# vs 77% for any week (median +11%); pre-2018 71%. Signals bunch into 59 months. No clear edge.
HISTORY_NOTE = ("<p><b>History (13 ETFs, all available data):</b> 131 past signals; 79% were higher 12 months later (median +15%, "
                "worst −48%) vs 77% for buying in any week (median +11%). Before 2018: 71%. Not clearly better than random.</p>")
ETFS_EXTRA = ['IJR']   # owner's chart (iShares Core S&P Small-Cap) — not in engine.ETF


def weekly(daily, today):
    """Last close of each Mon-Fri week whose Friday has been reached (today counts: runs after the close)."""
    last = {}
    for d, c in daily:
        last[d - timedelta(days=d.weekday())] = (d, c)
    from nyse_cal import period_complete   # holiday-aware (2026-12-24): Good-Friday weeks complete on Thursday's close
    return [last[k] for k in sorted(last) if period_complete(last[k][0], lambda x, k=k: x - timedelta(days=x.weekday()) == k, today)]


def _ema(xs, n):
    a, out, e = 2 / (n + 1), [], None
    for x in xs:
        e = x if e is None else a * x + (1 - a) * e
        out.append(e)
    return out


def macd(closes):
    m = [f - s for f, s in zip(_ema(closes, 12), _ema(closes, 26))]
    return m, _ema(m, 9)


def crosses(wk):
    """Weeks where MACD rose through LEVEL: previous week below, this week at/above."""
    m, sig = macd([c for _, c in wk])
    return [(wk[i][0], wk[i][1], m[i - 1], m[i], sig[i]) for i in range(30, len(wk)) if m[i - 1] < LEVEL <= m[i]]


def check(today, daily_map):
    """daily_map: ticker -> [(date, close)]. Returns alert HTML for crosses on the latest completed week, else None."""
    hits = []
    for t, daily in sorted(daily_map.items()):
        wk = weekly(daily, today)
        if len(wk) < 40:
            continue
        c = crosses(wk)
        if c and c[-1][0] == wk[-1][0]:
            hits.append((t,) + c[-1])
    if not hits:
        return None
    new = [h for h in hits if alertlog.append([dict(kind='macd_cross', ticker=h[0], ref_date=str(h[1]), price=h[2], macd=round(h[4], 4))], today)]
    if not new:
        return None
    rows = ''.join(f"<tr><td>{t}</td><td>{d}</td><td>{p:.2f}</td><td>{m0:.2f} → {m1:.2f}</td><td>{s:.2f}</td></tr>" for t, d, p, m0, m1, s in new)
    return ("<h2>📈 Weekly MACD crossed above −0.75 (rising)</h2><table border=1 cellpadding=4>"
            "<tr><th>ETF</th><th>Week close</th><th>Close</th><th>MACD last week → this week</th><th>Signal line</th></tr>" + rows +
            "</table><p>MACD 12/26/9 on weekly closes, completed weeks only. MACD is measured in dollars, so the same −0.75 level "
            "is a much smaller move for a high-priced ETF. Information only, not investment advice.</p>")


if __name__ == '__main__':
    import engine
    for t in engine.ETF + ETFS_EXTRA:
        wk = weekly(engine.fetch(t), date.today())
        m, _ = macd([c for _, c in wk])
        print(t, wk[-1][0], f"{wk[-1][1]:.2f}", f"MACD {m[-1]:.2f}", 'crosses:', len(crosses(wk)))


# ---- Monthly MACD alert (owner request 2026-12-14): MACD 12/26/9 on MONTHLY closes rising through -0.75,
# completed months only. All stocks + ETFs (+IJR). Not backtested. Information only.
def _last_weekday(y, m):
    """Last NYSE TRADING day of the month (holiday-aware fix 2026-12-24; name kept for callers)."""
    from nyse_cal import is_trading_day
    d = date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)
    while not is_trading_day(d): d -= timedelta(days=1)
    return d


def monthly(daily, today):
    """Last close of each completed month. The current month counts once its last weekday's close is in (month-end evening or the weekend after)."""
    last = {}
    for d, c in daily:
        last[(d.year, d.month)] = (d, c)
    out = []
    for k in sorted(last):
        if k < (today.year, today.month): out.append(last[k])
        elif k == (today.year, today.month) and last[k][0] >= _last_weekday(*k) and today >= last[k][0]: out.append(last[k])
    return out


def check_monthly(today, daily_map):
    hits = []
    for t, daily in sorted(daily_map.items()):
        mo = monthly(daily, today)
        if len(mo) < 40: continue
        c = crosses(mo)
        if c and c[-1][0] == mo[-1][0] and (today - mo[-1][0]).days <= 40:
            hits.append((t,) + c[-1])
    new = [h for h in hits if alertlog.append([dict(kind='macd_cross_monthly', ticker=h[0], ref_date=str(h[1]), price=h[2], macd=round(h[4], 4))], today)]
    if not new: return None
    rows = ''.join(f"<tr><td>{t}</td><td>{d}</td><td>{p:.2f}</td><td>{m0:.2f} → {m1:.2f}</td><td>{s:.2f}</td></tr>" for t, d, p, m0, m1, s in new)
    return ("<h2>📈 Monthly MACD crossed above −0.75 (rising)</h2><table border=1 cellpadding=4>"
            "<tr><th>Ticker</th><th>Month close</th><th>Close</th><th>MACD last month → this month</th><th>Signal line</th></tr>" + rows +
            "</table><p>MACD 12/26/9 on monthly closes, completed months only. MACD is in dollars, so −0.75 is a tiny move for a "
            "high-priced stock and a big one for a cheap one. Not backtested. Information only, not investment advice.</p>")


# ---- Weekly + monthly MACD double cross (owner request 2026-12-15): in the same calendar month the MACD line crossed
# ABOVE its signal line on the weekly chart AND on the monthly chart (12/26/9, completed bars only). All tickers. Not backtested.
def sig_crosses(bars):
    """Bars (date, close) where MACD crossed above its signal line."""
    m, s = macd([c for _, c in bars])
    return [bars[i] for i in range(35, len(bars)) if m[i - 1] <= s[i - 1] and m[i] > s[i]]


GAP_DAYS = 42   # weekly and monthly crosses count as "together" if within 6 weeks of each other (either order)


def double_crosses(daily, today):
    """Events (date, close) when the 2nd of a weekly + monthly bullish MACD/signal cross pair completes."""
    mo, wk = monthly(daily, today), weekly(daily, today)
    if len(mo) < 40: return []
    wx, mx = sig_crosses(wk), sig_crosses(mo)
    ev = {}
    for md, mc in mx:
        for wd, wc in wx:
            if abs((md - wd).days) <= GAP_DAYS:
                e = (md, mc) if md >= wd else (wd, wc)
                ev[e[0]] = e
    return [ev[k] for k in sorted(ev)]


def check_double(today, daily_map):
    hits = []
    for t, daily in sorted(daily_map.items()):
        bars = monthly(daily, today)[-1:] + weekly(daily, today)[-1:]
        dc = double_crosses(daily, today)
        if dc and any(dc[-1][0] == b[0] for b in bars) and (today - dc[-1][0]).days <= 10:
            hits.append((t,) + dc[-1])
    new = [h for h in hits if alertlog.append([dict(kind='macd_double_cross', ticker=h[0], ref_date=str(h[1]), price=h[2])], today)]
    if not new: return None
    rows = ''.join(f"<tr><td>{t}</td><td>{d}</td><td>{p:.2f}</td></tr>" for t, d, p in new)
    return ("<h2>📈 MACD crossed above its signal line on BOTH the weekly and monthly chart (within 6 weeks)</h2><table border=1 cellpadding=4>"
            "<tr><th>Ticker</th><th>Month close</th><th>Close</th></tr>" + rows +
            "</table><p>MACD 12/26/9, completed weeks and months only. Not backtested. Information only, not investment advice.</p>")
