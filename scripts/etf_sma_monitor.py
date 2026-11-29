"""Standalone weekly ETF 50-SMA monitor. Stdlib only, runs on GitHub Actions.

Fetches daily and monthly closes per ticker from Yahoo's chart API, cross-checks
the latest daily close against stockanalysis.com (same trading date), applies
data-quality guards, and emails a weekly digest via Gmail SMTP. Signals are fresh
crossings only: below the 50 SMA now, at or above it on the prior bar, and on
the daily tier the episode has lasted 4+ trading bars below over a 4+ calendar-
day span; the monthly tier requires depth <= -1% or 2+ months below. Guard
violations are reported as issues, never converted into signals.

Drift guard: the fetched monthly series is checked bar-by-bar against the
sealed baseline snapshot (data/baseline/month_end_closes.json, append-only,
maintained by scripts/seal_baseline.py). Any sealed bar that goes missing or
changes value beyond tolerance is a DRIFT ALARM and disqualifies the signal
(fail-closed) — sealed history can never silently mutate.
"""

from __future__ import annotations

import json
import os
import smtplib
import ssl
import statistics
import sys
import urllib.request
from datetime import date, datetime, timezone
from email.message import EmailMessage

from drift_guard import drift_alarms, load as load_baseline

ETF_TICKERS = ("XLP", "RSP", "SOXX", "QQQ", "ACWI", "VTI", "XLK", "SPYM", "XLV")
TICKER_NAMES = {
    "XLP": "Consumer Staples Select Sector SPDR Fund",
    "RSP": "Invesco S&P 500 Equal Weight ETF",
    "SOXX": "iShares Semiconductor ETF",
    "QQQ": "Invesco QQQ Trust",
    "ACWI": "iShares MSCI ACWI ETF",
    "VTI": "Vanguard Total Stock Market ETF",
    "XLK": "Technology Select Sector SPDR Fund",
    "SPYM": "SPDR Portfolio S&P 500 ETF",
    "XLV": "Health Care Select Sector SPDR Fund",
}
SMA_WINDOW = 50
SMA20_MONTH_WINDOW = 20
SMA200_MONTH_WINDOW = 200
MIN_HISTORY = 51
MAX_DAILY_AGE_DAYS = 5
MAX_MONTHLY_AGE_DAYS = 45
MAX_CROSS_SOURCE_DEVIATION = 0.005
FRESH_WINDOW_DAILY = 8
FRESH_WINDOW_MONTHLY = 2
DENOISE_MIN_GAP = 0.01
DENOISE_MIN_BARS_BELOW = 2
DENOISE_MIN_BARS_BELOW_DAILY = 4
DENOISE_MIN_SPAN_DAYS = 4
USER_AGENT = "Mozilla/5.0 (compatible; etf-sma-monitor/1.0)"


def fetch_yahoo_closes(ticker: str, interval: str, rng: str) -> list[tuple[date, float]]:
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?interval={interval}&range={rng}"
    )
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    result = payload["chart"]["result"][0]
    stamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    series: list[tuple[date, float]] = []
    for stamp, close in zip(stamps, closes):
        if close is None:
            continue
        series.append(
            (datetime.fromtimestamp(stamp, tz=timezone.utc).date(), float(close))
        )
    return series


def fetch_stockanalysis_closes(ticker: str) -> dict[date, float] | None:
    url = f"https://stockanalysis.com/api/symbol/s/{ticker}/history?range=1Y"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.load(response)
    except (OSError, ValueError, KeyError, IndexError):
        return None
    try:
        return {date.fromisoformat(row["t"]): float(row["c"]) for row in payload["data"]}
    except (ValueError, KeyError, TypeError):
        return None


def sma(closes: list[float]) -> float:
    return statistics.fmean(closes)


def sma_series(closes: list[float], window: int = SMA_WINDOW) -> list[float | None]:
    out: list[float | None] = [None] * len(closes)
    running = 0.0
    for i, close in enumerate(closes):
        running += close
        if i >= window:
            running -= closes[i - window]
        if i >= window - 1:
            out[i] = running / window
    return out


def monthly_sma_completed(closes: list[float]) -> float | None:
    """50-month SMA over COMPLETED months, matching TradingView's label.

    Yahoo's monthly series ends with the live (partial) month bar whose close is
    the current price. The verified TradingView convention (validated against
    the user's screenshots: XLP 78.71, QQQ 494.54, both within 0.06%) computes
    the SMA from the last 50 completed month-end closes, excluding the live
    month.
    """
    if len(closes) < SMA_WINDOW + 1:
        return None
    return statistics.fmean(closes[-SMA_WINDOW - 1 : -1])


def monthly_sma20_completed(closes: list[float]) -> float | None:
    """20-month SMA over completed months (same convention as the 50-month)."""
    if len(closes) < SMA20_MONTH_WINDOW + 1:
        return None
    return statistics.fmean(closes[-SMA20_MONTH_WINDOW - 1 : -1])


def monthly_sma_window_completed(closes: list[float], window: int) -> float | None:
    """Completed-months SMA for any window (200-month rule uses 200)."""
    if len(closes) < window + 1:
        return None
    return statistics.fmean(closes[-window - 1 : -1])


def monthly_fresh_cross(
    closes: list[float],
    max_age: int = FRESH_WINDOW_MONTHLY,
    min_gap: float = DENOISE_MIN_GAP,
    min_bars: int = DENOISE_MIN_BARS_BELOW,
    window: int = SMA_WINDOW,
) -> bool:
    """De-noised monthly downside crossing under the completed-months SMA.

    Historical bars use the standard rolling SMA (each completed bar includes
    itself, as TradingView plots it); the live month is compared against the
    SMA of the `window` completed months. The crossing must have started within
    `max_age` months, the prior bar must have been at or above its SMA, and the
    event must be deep or persistent to count.
    """
    n = len(closes)
    if n < window + 1:
        return False
    smas: list[float | None] = [None] * n
    running = 0.0
    for i, close in enumerate(closes):
        running += close
        if i >= window:
            running -= closes[i - window]
        if i >= window - 1 and i < n - 1:
            smas[i] = running / window
    smas[n - 1] = statistics.fmean(closes[n - window - 1 : n - 1])
    streak = 0
    i = n - 1
    while i >= 0 and smas[i] is not None and closes[i] < smas[i]:
        streak += 1
        i -= 1
    if streak == 0 or streak > max_age:
        return False
    prev = n - streak - 1
    if prev < window - 1 or smas[prev] is None:
        return False
    if closes[prev] < smas[prev]:
        return False
    gap = (closes[-1] - smas[-1]) / smas[-1]
    return gap <= -min_gap or streak >= min_bars


def fresh_cross(
    closes: list[float],
    max_age: int,
    dates: list[date] | None = None,
    min_gap: float = DENOISE_MIN_GAP,
    min_bars: int = DENOISE_MIN_BARS_BELOW,
) -> bool:
    """True when a de-noised downside crossing still holds.

    A crossing qualifies when the below-SMA streak started within `max_age`
    bars and the bar before the streak was at or above its SMA. With `dates`
    (the daily tier) the episode must also have lasted at least
    DENOISE_MIN_BARS_BELOW_DAILY consecutive bars below AND span at least
    DENOISE_MIN_SPAN_DAYS calendar days; anything shorter is noise regardless
    of depth. Without `dates` (the monthly tier) the event qualifies when it
    is either deep (latest close at least `min_gap` below the SMA) or
    persistent (below for at least `min_bars` consecutive bars).
    """
    smas = sma_series(closes)
    n = len(closes)
    streak = 0
    i = n - 1
    while i >= 0 and smas[i] is not None and closes[i] < smas[i]:
        streak += 1
        i -= 1
    if streak == 0 or streak > max_age:
        return False
    prev = n - streak - 1
    if prev < SMA_WINDOW - 1 or smas[prev] is None:
        return False
    if closes[prev] < smas[prev]:
        return False
    if smas[-1] is None:
        return False
    if dates is not None:
        if streak < DENOISE_MIN_BARS_BELOW_DAILY:
            return False
        span_days = (dates[-1] - dates[n - streak]).days
        return span_days >= DENOISE_MIN_SPAN_DAYS
    gap = (closes[-1] - smas[-1]) / smas[-1]
    return gap <= -min_gap or streak >= min_bars


def evaluate_ticker(
    ticker: str,
    daily: list[tuple[date, float]],
    monthly: list[tuple[date, float]],
    today: date,
    ref_closes: dict[date, float] | None,
    drift_alarm_list: list[str] | None = None,
    sealed_monthly: dict | None = None,
) -> dict:
    issues: list[str] = []
    if drift_alarm_list:
        issues.extend(drift_alarm_list)

    if len(daily) < MIN_HISTORY:
        issues.append(f"daily history too short ({len(daily)} bars, need {MIN_HISTORY})")
    daily_dates = [d for d, _ in daily]
    if any(b <= a for a, b in zip(daily_dates, daily_dates[1:])):
        issues.append("daily dates not strictly increasing")
    if daily:
        daily_age = (today - daily[-1][0]).days
        if daily_age > MAX_DAILY_AGE_DAYS:
            issues.append(f"daily data stale ({daily_age} days old)")

    if len(monthly) < MIN_HISTORY:
        issues.append(f"monthly history too short ({len(monthly)} bars, need {MIN_HISTORY})")
    monthly_dates = [d for d, _ in monthly]
    if any(b <= a for a, b in zip(monthly_dates, monthly_dates[1:])):
        issues.append("monthly dates not strictly increasing")
    if monthly:
        monthly_age = (today - monthly[-1][0]).days
        if monthly_age > MAX_MONTHLY_AGE_DAYS:
            issues.append(f"monthly data stale ({monthly_age} days old)")

    close = daily[-1][1] if daily else float("nan")
    ref_close = ref_closes.get(daily[-1][0]) if (ref_closes and daily) else None
    if ref_closes is None:
        issues.append("cross-source check unavailable (stockanalysis)")
    elif daily and ref_close is None:
        issues.append(f"cross-source bar missing for {daily[-1][0].isoformat()}")
    elif ref_close is not None and abs(close - ref_close) / ref_close > MAX_CROSS_SOURCE_DEVIATION:
        issues.append(
            f"cross-source deviation {abs(close - ref_close) / ref_close:.2%} "
            f"exceeds {MAX_CROSS_SOURCE_DEVIATION:.2%}"
        )

    daily_closes = [c for _, c in daily]
    monthly_closes = [c for _, c in monthly]
    sma50d = sma(daily_closes[-SMA_WINDOW:]) if len(daily_closes) >= SMA_WINDOW else None
    sma50m = monthly_sma_completed(monthly_closes)
    sma20m = monthly_sma20_completed(monthly_closes)
    sma200m = monthly_sma_window_completed(monthly_closes, SMA200_MONTH_WINDOW)
    below_d = bool(sma50d is not None and close < sma50d)
    below_m = bool(sma50m is not None and close < sma50m)
    below_m20 = bool(sma20m is not None and close < sma20m)
    aligned = bool(sma50m is not None and sma20m is not None and sma50m < sma20m)
    m20_above_200 = bool(sma20m is not None and sma200m is not None and sma20m > sma200m)
    m50_above_200 = bool(sma50m is not None and sma200m is not None and sma50m > sma200m)
    below_200 = bool(sma200m is not None and close < sma200m)
    stacked = bool(
        aligned
        and (sma200m is None or (m20_above_200 and m50_above_200))
    )

    fresh_d = False
    fresh_m = False
    fresh_m20 = False
    if len(daily_closes) >= MIN_HISTORY:
        fresh_d = fresh_cross(daily_closes, FRESH_WINDOW_DAILY, daily_dates)
    if len(monthly_closes) >= MIN_HISTORY:
        fresh_m = monthly_fresh_cross(monthly_closes)
    if len(monthly_closes) >= SMA20_MONTH_WINDOW + 1:
        fresh_m20 = monthly_fresh_cross(monthly_closes, window=SMA20_MONTH_WINDOW)

    fresh = (fresh_d or fresh_m or fresh_m20) and not issues
    return {
        "ticker": ticker,
        "close": close,
        "close_date": daily[-1][0] if daily else None,
        "sma50d": sma50d,
        "sma50m": sma50m,
        "sma20m": sma20m,
        "sma200m": sma200m,
        "below_d": below_d,
        "below_m": below_m,
        "below_m20": below_m20,
        "aligned": aligned,
        "m20_above_200": m20_above_200,
        "m50_above_200": m50_above_200,
        "below_200": below_200,
        "stacked": stacked,
        "fresh_d": fresh_d,
        "fresh_m": fresh_m,
        "fresh_m20": fresh_m20,
        "fresh": fresh,
        "issues": issues,
    }


def collect(ticker: str, sealed_monthly: dict | None = None, sealed_daily: dict | None = None) -> dict:
    daily = fetch_yahoo_closes(ticker, "1d", "2y")
    monthly = fetch_yahoo_closes(ticker, "1mo", "max")
    ref_closes = fetch_stockanalysis_closes(ticker)
    alarms = drift_alarms(ticker, monthly, sealed_monthly or {})
    alarms += drift_alarms(ticker, daily, sealed_daily or {}, flag_missing=False)
    return {
        "daily": daily,
        "monthly": monthly,
        "ref_closes": ref_closes,
        "drift_alarms": alarms,
    }


def compose_email(evaluations: list[dict]) -> tuple[str, str]:
    fresh = [e for e in evaluations if e["fresh"]]
    with_issues = [e for e in evaluations if e["issues"]]
    if fresh:
        subject = "ETF weekly alert: " + ", ".join(e["ticker"] for e in fresh) + " SMA breach"
    elif with_issues:
        subject = (
            "ETF weekly check: data-quality issue on "
            + ", ".join(e["ticker"] for e in with_issues)
        )
    else:
        subject = "ETF weekly status: all clear"

    lines = ["ETF 50-SMA weekly monitor", ""]
    lines.append(
        "Ticker | Close (date) | 20m SMA | <20m | 50m SMA | <50m | <200m | 50m<20m | 200m SMA | 20m>200m | 50m>200m | Fresh cross | Issues"
    )
    lines.append("--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---")
    for e in evaluations:
        close_date = e["close_date"].isoformat() if e["close_date"] else "n/a"
        sma20 = f"{e['sma20m']:.2f}" if e["sma20m"] is not None else "n/a"
        sma50 = f"{e['sma50m']:.2f}" if e["sma50m"] is not None else "n/a"
        sma200 = f"{e['sma200m']:.2f}" if e["sma200m"] is not None else "n/a"
        alignment = (
            ("yes" if e["aligned"] else "NO — 20m BELOW 50m")
            if (e["sma20m"] is not None and e["sma50m"] is not None)
            else "n/a"
        )
        b200_20 = (
            ("yes" if e["m20_above_200"] else "NO — BELOW 200m")
            if (e["sma20m"] is not None and e["sma200m"] is not None)
            else "n/a"
        )
        b200_50 = (
            ("yes" if e["m50_above_200"] else "NO — BELOW 200m")
            if (e["sma50m"] is not None and e["sma200m"] is not None)
            else "n/a"
        )
        lines.append(
            f"{e['ticker']} | {e['close']:.2f} ({close_date}) | {sma20} | "
            f"{'YES' if e['below_m20'] else 'no'} | {sma50} | "
            f"{'YES' if e['below_m'] else 'no'} | {'YES' if e['below_200'] else 'no'} | "
            f"{alignment} | {sma200} | "
            f"{b200_20} | {b200_50} | "
            f"{'YES' if e['fresh'] else 'no'} | {', '.join(e['issues']) or '-'}"
        )
    lines.append("")
    if fresh:
        lines.append(
            "FRESH CROSSINGS: "
            + ", ".join(
                f"{e['ticker']} (20m: {e['close']:.2f} vs {e['sma20m']:.2f}; "
                f"50m: {e['close']:.2f} vs {e['sma50m']:.2f}; "
                f"50d: {e['close']:.2f} vs {e['sma50d']:.2f})"
                for e in fresh
            )
        )
    else:
        lines.append("No fresh crossings this week.")
    misaligned = [e["ticker"] for e in evaluations if e["sma20m"] is not None and e["sma50m"] is not None and not e["aligned"]]
    if misaligned:
        lines.append("")
        lines.append(
            "ALIGNMENT BREACH (20-month SMA is BELOW the 50-month SMA — rule requires 20m > 50m): "
            + ", ".join(misaligned)
        )
    above_200 = [
        e["ticker"]
        for e in evaluations
        if e["sma200m"] is not None
        and (
            e["below_200"]
            or (e["sma20m"] is not None and not e["m20_above_200"])
            or (e["sma50m"] is not None and not e["m50_above_200"])
        )
    ]
    if above_200:
        lines.append("")
        lines.append(
            "200-MONTH RULE BREACH (rule: price must be ABOVE the 200m SMA, and the "
            "20m and 50m SMAs must both be ABOVE the 200m SMA): "
            + ", ".join(above_200)
        )
    if with_issues:
        lines.append("")
        lines.append("Data-quality issues (excluded from signals):")
        for e in with_issues:
            lines.append(f"  {e['ticker']}: " + "; ".join(e["issues"]))
    lines.append("")
    lines.append(
        "Monitored: " + ", ".join(f"{t} ({TICKER_NAMES[t]})" for t in ETF_TICKERS)
    )
    return subject, "\n".join(lines)


def send_email(subject: str, body: str) -> None:
    address = os.environ["GMAIL_ADDRESS"]
    password = os.environ["GMAIL_APP_PASSWORD"]
    recipient = os.environ.get("RECIPIENT", address)
    message = EmailMessage()
    message["From"] = address
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(address, password)
        server.send_message(message)


TRACKING_TITLE = "ETF 50-SMA weekly monitor log"


def github_request(method: str, path: str, token: str, payload: dict | None = None) -> dict:
    request = urllib.request.Request(
        f"https://api.github.com{path}",
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
        },
        method=method,
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read().decode()
    return json.loads(raw) if raw else {}


def list_open_issues(repo: str, token: str) -> list[dict]:
    issues = github_request(
        "GET", f"/repos/{repo}/issues?state=open&per_page=100", token
    )
    return [i for i in issues if "pull_request" not in i]


def deliver_github(subject: str, body: str) -> None:
    token = os.environ["GITHUB_TOKEN"]
    repo = os.environ["GITHUB_REPOSITORY"]
    if subject.startswith("ETF weekly alert:"):
        alert_title = subject.replace("ETF weekly alert:", "ALERT:", 1).strip()
        existing = {i["title"] for i in list_open_issues(repo, token)}
        if alert_title not in existing:
            github_request(
                "POST",
                f"/repos/{repo}/issues",
                token,
                {"title": alert_title, "body": body},
            )
            print(f"opened alert issue: {alert_title}")
    issues = list_open_issues(repo, token)
    tracking = next((i for i in issues if i["title"] == TRACKING_TITLE), None)
    entry = f"**{subject}**\n\n{body}"
    if tracking is None:
        github_request(
            "POST",
            f"/repos/{repo}/issues",
            token,
            {"title": TRACKING_TITLE, "body": entry},
        )
        print("created tracking issue with first digest")
    else:
        github_request(
            "POST",
            f"/repos/{repo}/issues/{tracking['number']}/comments",
            token,
            {"body": entry},
        )
        print(f"commented digest on issue #{tracking['number']}")


def selftest() -> int:
    from datetime import timedelta

    day = date(2026, 11, 27)

    def series(closes: list[float]) -> list[tuple[date, float]]:
        return [(day - timedelta(days=len(closes) - 1 - i), c) for i, c in enumerate(closes)]

    deep_one_bar = series([100.0] * 58 + [95.0])
    standing_below = series([100.0] * 10 + [100.0 - 0.2 * i for i in range(1, 50)])
    shallow_one_bar = series([100.0] * 58 + [99.5])
    shallow_two_bars = series([100.0] * 57 + [99.5, 99.4])
    short_span_four_bars = series([100.0] * 55 + [99.5, 99.4, 99.3, 99.2])
    persistent_cross = series([100.0] * 54 + [99.9, 99.5, 99.4, 99.3, 99.2])
    monthly = [
        (day - timedelta(days=30 * (50 - i)), 40.0) for i in range(50)
    ] + [(day, 39.0)]

    deep = evaluate_ticker("TEST", deep_one_bar, monthly, day, {day: 95.0})
    assert deep["below_d"], "expected below 50d SMA"
    assert not deep["fresh_d"], "episode under 4 bars must not alert even when deep"
    standing = evaluate_ticker("TEST2", standing_below, monthly, day, None)
    assert standing["below_d"], "expected standing below 50d SMA"
    assert not standing["fresh_d"], "standing-below must not be a fresh cross"
    assert standing["issues"], "cross-source unavailable must be an issue"
    assert not standing["fresh"], "issues must disqualify signals"
    shallow1 = evaluate_ticker("TEST3", shallow_one_bar, monthly, day, {day: 99.5})
    assert not shallow1["fresh_d"], "shallow one-bar wiggle must not alert"
    shallow2 = evaluate_ticker("TEST4", shallow_two_bars, monthly, day, {day: 99.4})
    assert not shallow2["fresh_d"], "two-bar cross must not alert"
    shortspan = evaluate_ticker("TEST5", short_span_four_bars, monthly, day, {day: 99.2})
    assert not shortspan["fresh_d"], "4 bars with a 3-day span must not alert"
    persistent = evaluate_ticker("TEST6", persistent_cross, monthly, day, {day: 99.2})
    assert persistent["fresh_d"], "4+ bars over a 4+ day span must alert"
    assert persistent["fresh_m20"], "fresh deep 20m crossing must alert"
    assert not persistent["below_m20"], "daily close above the 20m SMA must not be flagged"
    assert not persistent["aligned"], "flat 40s SMAs must not count as 50m < 20m"
    rising = series([100.0] * 58)
    rising_monthly = [
        (day - timedelta(days=30 * (50 - i)), 40.0 + i) for i in range(50)
    ] + [(day, 90.0 + 50)]
    bull = evaluate_ticker("TEST7", rising, rising_monthly, day, {day: 100.0})
    assert bull["aligned"], "rising market must keep the 50m SMA below the 20m SMA"
    assert not bull["below_m20"], "price 100 above the 20m SMA must not be flagged"
    assert not bull["fresh"], "no crossing in a clean uptrend"
    long_monthly = [
        (day - timedelta(days=30 * (210 - i)), 40.0 if i < 190 else 40.0 + 4.0 * (i - 190))
        for i in range(210)
    ] + [(day, 150.0)]
    stack = evaluate_ticker("TEST8", series([150.0] * 58), long_monthly, day, {day: 150.0})
    assert stack["sma200m"] is not None, "210 monthly bars must yield a 200m SMA"
    assert stack["m20_above_200"], "20m SMA (78) must sit above the 200m SMA (~43.8) in this fixture"
    assert stack["m50_above_200"], "50m SMA (~55.2) must sit above the 200m SMA (~43.8) in this fixture"
    assert stack["aligned"], "fixture keeps 50m < 20m"
    assert stack["stacked"], "full stack (20m>50m, both above 200m) must hold"
    assert not stack["below_200"], "live close 150 above the ~44 200m SMA must not flag"
    flat_monthly = [(day - timedelta(days=30 * (210 - i)), 40.0) for i in range(210)] + [(day, 39.0)]
    flat = evaluate_ticker("TEST9", series([39.0] * 58), flat_monthly, day, {day: 39.0})
    assert flat["sma200m"] is not None and not flat["stacked"], "flat 40s must fail the 200m rule"
    assert not flat["m20_above_200"] and not flat["m50_above_200"], "flat 40s have 20m/50m not above 200m"
    assert flat["below_200"], "close 39 below the 40 200m SMA must flag below_200"
    subject, _ = compose_email([persistent, standing])
    assert subject.startswith("ETF weekly alert:"), subject
    subject2, _ = compose_email([standing])
    assert subject2.startswith("ETF weekly check:"), subject2
    print("selftest: all checks passed")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    dry_run = bool(os.environ.get("DRY_RUN"))
    has_github = bool(os.environ.get("GITHUB_TOKEN") and os.environ.get("GITHUB_REPOSITORY"))
    has_gmail = bool(os.environ.get("GMAIL_ADDRESS") and os.environ.get("GMAIL_APP_PASSWORD"))
    if not dry_run and not has_github and not has_gmail:
        print(
            "No delivery configured: set GITHUB_TOKEN+GITHUB_REPOSITORY (Actions "
            "provide these automatically) or GMAIL_ADDRESS+GMAIL_APP_PASSWORD."
        )
        return 1
    today = datetime.now(timezone.utc).date()
    baseline = load_baseline()
    sealed_monthly = baseline.get("yahoo_monthly", {})
    sealed_daily = baseline.get("daily", {})
    evaluations = []
    for ticker in ETF_TICKERS:
        try:
            data = collect(ticker, sealed_monthly.get(ticker), sealed_daily.get(ticker))
        except (OSError, KeyError, IndexError, ValueError) as error:
            evaluations.append(
                {
                    "ticker": ticker,
                    "close": float("nan"),
                    "close_date": None,
                    "sma50d": None,
                    "sma50m": None,
                    "sma20m": None,
                    "sma200m": None,
                    "below_d": False,
                    "below_m": False,
                    "below_m20": False,
                    "aligned": False,
                    "m20_above_200": False,
                    "m50_above_200": False,
                    "below_200": False,
                    "stacked": False,
                    "fresh_d": False,
                    "fresh_m": False,
                    "fresh_m20": False,
                    "fresh": False,
                    "issues": [f"fetch failed: {error}"],
                }
            )
            continue
        evaluations.append(
            evaluate_ticker(
                ticker,
                data["daily"],
                data["monthly"],
                today,
                data["ref_closes"],
                drift_alarm_list=data["drift_alarms"],
            )
        )
        for alarm in data["drift_alarms"]:
            print(f"DRIFT ALARM: {alarm}")

    subject, body = compose_email(evaluations)
    if dry_run:
        print("DRY RUN — delivery target: " + ("GitHub issues" if has_github else "Gmail" if has_gmail else "stdout"))
        print(subject)
        print(body)
        return 0
    delivered = False
    if has_gmail:
        send_email(subject, body)
        print("emailed digest to " + os.environ.get("RECIPIENT", os.environ["GMAIL_ADDRESS"]))
        delivered = True
    if has_github:
        deliver_github(subject, body)
        delivered = True
    if not delivered:
        send_email(subject, body)
    print(f"delivered: {subject}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
