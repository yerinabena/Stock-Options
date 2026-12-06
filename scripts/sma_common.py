"""Shared foundation for the SMA monitor and all backtests.

Canonical implementations of everything that used to be duplicated across
etf_sma_monitor.py, backtest_50sma.py, backtest_20sma.py and
backtest_20sma_etf.py: HTTP fetching (Yahoo chart API, stockanalysis.com),
SMA math, the ticker universe, the month-end series builder, the 2-green-bar
rising check and the 20m > 50m > 200m pass rule. One copy means one less
drift channel.

Dependency direction (no cycles): sma_common -> drift_guard (for
completed_months); drift_guard -> sma_common only lazily inside verify_ref.
"""

from __future__ import annotations

import json
import smtplib
import statistics
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone

from drift_guard import completed_months

USER_AGENT = "Mozilla/5.0 (compatible; etf-sma-monitor/1.0)"
MAX_CROSS_SOURCE_DEVIATION = 0.005
SMA_WINDOW = 50
WINDOW = 20
SMA20_MONTH_WINDOW = 20
SMA200_MONTH_WINDOW = 200
SMA200_WEEK_WINDOW = 200
OVERLAP_MAX_DEVIATION = 0.005

MIN_HISTORY = 51
MAX_DAILY_AGE_DAYS = 5
MAX_MONTHLY_AGE_DAYS = 45
FRESH_WINDOW_DAILY = 8
FRESH_WINDOW_MONTHLY = 2
DENOISE_MIN_GAP = 0.01
DENOISE_MIN_BARS_BELOW = 2
DENOISE_MIN_BARS_BELOW_DAILY = 4
DENOISE_MIN_SPAN_DAYS = 4
DENOISE_MIN_SPAN_DAYS_MONTHLY = 60

SMTP_ATTEMPTS = 3
SMTP_BACKOFF_SECONDS = 5

ETF_TICKERS = ("XLP", "RSP", "SOXX", "QQQ", "ACWI", "VTI", "XLK", "SPYM", "XLV", "XLI")
TICKER_NAMES = {
    "XLP": "Consumer Staples Select Sector SPDR Fund",
    "XLI": "Industrial Select Sector SPDR Fund",
    "RSP": "Invesco S&P 500 Equal Weight ETF",
    "SOXX": "iShares Semiconductor ETF",
    "QQQ": "Invesco QQQ Trust",
    "ACWI": "iShares MSCI ACWI ETF",
    "VTI": "Vanguard Total Stock Market ETF",
    "XLK": "Technology Select Sector SPDR Fund",
    "SPYM": "SPDR Portfolio S&P 500 ETF",
    "XLV": "Health Care Select Sector SPDR Fund",
}
STOCKS = (
    "AAPL", "ALAB", "AMAT", "AMD", "ANET", "AVGO", "BSY", "CDNS",
    "CHYM", "CRWD", "CSCO", "DDOG", "DELL", "ENTG", "FTNT", "GLW",
    "IBM", "IOT", "LRCX", "LSCC", "MDB", "MSFT", "MU", "NVDA",
    "OKTA", "ORCL", "PANW", "PLTR", "SKHY", "TSM", "TWLO", "TXN",
)
STOCK_NAMES = {
    "AAPL": "Apple Inc.",
    "AMAT": "Applied Materials Inc.",
    "AMD": "Advanced Micro Devices Inc.",
    "ANET": "Arista Networks Inc.",
    "AVGO": "Broadcom Inc.",
    "CRWD": "CrowdStrike Holdings Inc.",
    "CSCO": "Cisco Systems Inc.",
    "DELL": "Dell Technologies Inc.",
    "IBM": "International Business Machines Corp.",
    "LRCX": "Lam Research Corp.",
    "MSFT": "Microsoft Corp.",
    "MU": "Micron Technology Inc.",
    "NVDA": "NVIDIA Corp.",
    "ORCL": "Oracle Corp.",
    "PLTR": "Palantir Technologies Inc.",
    "SKHY": "SKHY (as provided by user)",
    "TSM": "Taiwan Semiconductor Manufacturing ADR",
    "TXN": "Texas Instruments Inc.",
    # 2026-12 universe expansion: finviz technology screener additions
    "ALAB": "Astera Labs Inc.",
    "BSY": "Bentley Systems Inc.",
    "CDNS": "Cadence Design Systems Inc.",
    "CHYM": "Chime Financial Inc.",
    "DDOG": "Datadog Inc.",
    "ENTG": "Entegris Inc.",
    "FTNT": "Fortinet Inc.",
    "GLW": "Corning Inc.",
    "IOT": "Samsara Inc.",
    "LSCC": "Lattice Semiconductor Corp.",
    "MDB": "MongoDB Inc.",
    "OKTA": "Okta Inc.",
    "PANW": "Palo Alto Networks Inc.",
    "TWLO": "Twilio Inc.",
}


HTTP_ATTEMPTS = 3
HTTP_BACKOFF_SECONDS = 2
_TRANSIENT_HTTP_CODES = frozenset({429, 500, 502, 503, 504})


def http_get_json(
    url: str,
    timeout: int = 60,
    attempts: int = HTTP_ATTEMPTS,
    sleep=time.sleep,
    opener=None,
) -> dict | list:
    """GET a JSON URL with transient-failure retry (end-to-end smoothing).

    Retries URLError / TimeoutError / OSError and HTTP 429 + 5xx with linear
    backoff (2s, 4s, ...).  Permanent HTTP errors (other 4xx) raise
    immediately \u2014 fail-closed, no pointless retries.  Every consumer of
    this module (nightly monitor, Friday digest, all four backtests, the
    double-bottom report) inherits the retry for free.  `opener` is the
    injectable urlopen used by the selftests.
    """
    open_url = opener if opener is not None else urllib.request.urlopen
    last_exc: Exception | None = None
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with open_url(request, timeout=timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code not in _TRANSIENT_HTTP_CODES:
                raise  # permanent client error: fail closed immediately
            last_exc = exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
        if attempt + 1 < attempts:
            sleep(HTTP_BACKOFF_SECONDS * (attempt + 1))
    raise RuntimeError(
        f"GET failed {attempts}x in a row (transient network): "
        f"{last_exc!r} for {url}"
    )


def fetch_yahoo_closes(ticker: str, interval: str, rng: str) -> list[tuple[date, float]]:
    payload = http_get_json(
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?interval={interval}&range={rng}",
        timeout=30,
    )
    result = payload["chart"]["result"][0]
    stamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    series: list[tuple[date, float]] = []
    for stamp, close in zip(stamps, closes):
        if close is None:
            continue
        series.append(
            (
                datetime.fromtimestamp(stamp, tz=timezone.utc).date(),
                float(close),
            )
        )
    return series


def fetch_stockanalysis_closes(ticker: str, want_from: date) -> tuple[dict[date, float], str]:
    """Best-effort full-history cross-source fetch; returns (closes, range_used)."""
    best: dict[date, float] = {}
    best_range = ""
    for rng in ("MAX", "max", "ALL", "20Y", "10Y", "5Y"):
        try:
            payload = http_get_json(
                f"https://stockanalysis.com/api/symbol/s/{ticker}/history?range={rng}",
                timeout=60,
            )
            out = {
                date.fromisoformat(row["t"]): float(row["c"])
                for row in payload["data"]
            }
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if out and (not best or min(out) < min(best)):
            best, best_range = out, rng
        if best and min(best) <= want_from:
            break
    return best, best_range


def fetch_stockanalysis_closes_1y(ticker: str) -> dict[date, float] | None:
    """Recent cross-source closes for the last-bar check; None when unavailable."""
    try:
        payload = http_get_json(
            f"https://stockanalysis.com/api/symbol/s/{ticker}/history?range=1Y",
            timeout=30,
        )
        return {
            date.fromisoformat(row["t"]): float(row["c"])
            for row in payload["data"]
        }
    except (OSError, ValueError, KeyError, TypeError, IndexError):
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


def monthly_sma_completed_window(closes: list[float], window: int) -> float | None:
    """Completed-months SMA for any window (the TradingView-verified convention)."""
    if len(closes) < window + 1:
        return None
    return statistics.fmean(closes[-window - 1 : -1])


def monthly_sma_completed(closes: list[float]) -> float | None:
    return monthly_sma_completed_window(closes, SMA_WINDOW)


def monthly_sma20_completed(closes: list[float]) -> float | None:
    return monthly_sma_completed_window(closes, WINDOW)


def month_end_map(daily: list[tuple[date, float]]) -> dict[tuple[int, int], tuple[date, float]]:
    month_end: dict[tuple[int, int], tuple[date, float]] = {}
    for d, c in daily:
        key = (d.year, d.month)
        if key not in month_end or d > month_end[key][0]:
            month_end[key] = (d, c)
    return month_end


def build_monthly_series(
    daily: list[tuple[date, float]],
    monthly: list[tuple[date, float]],
) -> tuple[list[tuple[date, float]], list[str]]:
    """Authoritative month-end close series.

    Daily-derived month-end closes win wherever daily data exists; Yahoo
    monthly bars fill only the older history. Every Yahoo monthly bar inside
    daily coverage is cross-checked against the daily-derived month-end close
    and deviations are reported as an autopsy.
    """
    month_end = month_end_map(daily)
    yahoo_by_key: dict[tuple[int, int], tuple[date, float]] = {}
    duplicate_months: list[tuple[int, int]] = []
    for d, c in monthly:
        key = (d.year, d.month)
        if key in yahoo_by_key:
            duplicate_months.append(key)
        yahoo_by_key[key] = (d, c)

    autopsy: list[str] = []
    if duplicate_months:
        uniq = sorted(set(duplicate_months))
        sample = ", ".join(f"{y}-{m:02d}" for y, m in uniq[:8])
        autopsy.append(
            f"yahoo monthly series has {len(duplicate_months)} extra bar(s) in "
            f"already-seen months (e.g. {sample}) — not one bar per month; "
            "excluded in favour of daily-derived month-ends"
        )
    overlap_total = 0
    overlap_bad = 0
    examples: list[str] = []
    for key in sorted(yahoo_by_key):
        if key not in month_end:
            continue
        md, mc = yahoo_by_key[key]
        dd, dc = month_end[key]
        overlap_total += 1
        deviation = abs(mc - dc) / dc
        if deviation > OVERLAP_MAX_DEVIATION:
            overlap_bad += 1
            if len(examples) < 6:
                examples.append(
                    f"{md.isoformat()} yahoo {mc:.2f} vs daily month-end {dc:.2f} ({deviation:.2%})"
                )
    if overlap_total:
        line = (
            f"yahoo monthly vs daily-derived month-end overlap: "
            f"{overlap_bad}/{overlap_total} bars deviate > "
            f"{OVERLAP_MAX_DEVIATION:.1%}"
        )
        if examples:
            line += " (e.g. " + "; ".join(examples) + ")"
        autopsy.append(line)

    first_daily_key = min(month_end)
    series: list[tuple[date, float]] = []
    for key in sorted(yahoo_by_key):
        if key < first_daily_key:
            md, mc = yahoo_by_key[key]
            series.append((md, mc))
    for key in sorted(month_end):
        dd, dc = month_end[key]
        series.append((dd, dc))
    return series, autopsy


def completed_weeks(series: list[tuple[date, float]]) -> list[tuple[date, float]]:
    """Drop the live (partial) week — its close changes until the week ends.

    UTC-pinned ISO week boundary, the exact weekly analogue of
    completed_months: a run just after midnight UTC can never flip a week's
    completeness relative to any other run.
    """
    current = datetime.now(timezone.utc).date().isocalendar()[:2]
    return [(d, c) for d, c in series if d.isocalendar()[:2] < current]


def week_end_map(daily: list[tuple[date, float]]) -> dict[tuple[int, int], tuple[date, float]]:
    """Last trading day of each ISO week wins — the week-end close bar."""
    week_end: dict[tuple[int, int], tuple[date, float]] = {}
    for d, c in daily:
        key = d.isocalendar()[:2]
        if key not in week_end or d > week_end[key][0]:
            week_end[key] = (d, c)
    return week_end


def build_weekly_series(
    daily: list[tuple[date, float]],
    weekly: list[tuple[date, float]],
) -> tuple[list[tuple[date, float]], list[str]]:
    """Authoritative week-end close series, mirroring build_monthly_series.

    Daily-derived week-end closes win wherever daily data exists. Yahoo
    weekly bars are stamped at the week START, so overlap matching is by
    ISO week key, never by date; every overlapping Yahoo weekly close is
    cross-checked against the daily-derived week-end close and deviations
    over OVERLAP_MAX_DEVIATION are reported as an autopsy.
    """
    week_end = week_end_map(daily)
    yahoo_by_key: dict[tuple[int, int], tuple[date, float]] = {}
    duplicate_weeks: list[tuple[int, int]] = []
    for d, c in weekly:
        key = d.isocalendar()[:2]
        if key in yahoo_by_key:
            duplicate_weeks.append(key)
        yahoo_by_key[key] = (d, c)

    autopsy: list[str] = []
    if duplicate_weeks:
        uniq = sorted(set(duplicate_weeks))
        sample = ", ".join(f"{y}-W{w:02d}" for y, w in uniq[:8])
        autopsy.append(
            f"yahoo weekly series has {len(duplicate_weeks)} extra bar(s) in "
            f"already-seen weeks (e.g. {sample}) — not one bar per week; "
            "excluded in favour of daily-derived week-ends"
        )
    overlap_total = 0
    overlap_bad = 0
    examples: list[str] = []
    for key in sorted(yahoo_by_key):
        if key not in week_end:
            continue
        _, wc = yahoo_by_key[key]
        dd, dc = week_end[key]
        overlap_total += 1
        deviation = abs(wc - dc) / dc
        if deviation > OVERLAP_MAX_DEVIATION:
            overlap_bad += 1
            if len(examples) < 6:
                examples.append(
                    f"{dd.isoformat()} yahoo weekly {wc:.2f} vs daily week-end "
                    f"{dc:.2f} ({deviation:.2%})"
                )
    if overlap_total:
        line = (
            f"yahoo weekly vs daily-derived week-end overlap: "
            f"{overlap_bad}/{overlap_total} bars deviate > "
            f"{OVERLAP_MAX_DEVIATION:.1%}"
        )
        if examples:
            line += " (e.g. " + "; ".join(examples) + ")"
        autopsy.append(line)

    return sorted(week_end.values()), autopsy


def rising_check(series: list[tuple[date, float]]) -> tuple[bool | None, str]:
    """Last 2 completed monthly bars both green (each above the prior one).

    Uses completed months only (the live month's close changes daily and
    would make the gate non-deterministic). Returns (None, note) when there
    is not enough completed history.
    """
    comp = completed_months(series)
    closes = [c for _, c in comp]
    if len(closes) < 3:
        return None, (
            f"insufficient completed months for the 2-bar rising check ({len(closes)})"
        )
    if closes[-1] > closes[-2] > closes[-3]:
        return True, ""
    chg1 = (closes[-1] - closes[-2]) / closes[-2]
    chg2 = (closes[-2] - closes[-3]) / closes[-3]
    return False, f"last 2 monthly bars not both green ({chg2:+.2%} then {chg1:+.2%})"


def rising_changes(
    series: list[tuple[date, float]],
) -> tuple[float, float] | None:
    """Percent changes of the last 2 completed monthly bars (m-1 then last)."""
    comp = completed_months(series)
    closes = [c for _, c in comp]
    if len(closes) < 3:
        return None
    return (
        (closes[-2] - closes[-3]) / closes[-3],
        (closes[-1] - closes[-2]) / closes[-2],
    )


def rule_gate(
    sma20: float | None,
    sma50: float | None,
    sma200: float | None,
    close: float,
    rising2: bool | None = True,
    rising_note: str = "",
) -> tuple[list[str], list[str], bool]:
    """Evaluate the pass rule for one ticker.

    The removal trigger is the PRICE: it must be ABOVE the 20m, 50m and 200m
    SMAs of the 20m > 50m > 200m stack. The stocks ledgers additionally pass
    rising2/rising_note from rising_check(): the last 2 completed monthly
    bars must be rising (green). Failing either (or insufficient history)
    removes the ticker from the consolidated analysis. SMA-vs-SMA ordering
    violations (20m below 50m, 20m/50m below 200m) FAIL the rule and remove
    the ticker: the pass rule requires the full 20m > 50m > 200m stack order
    (simulation-verified: zero current passers are affected). A missing
    200m SMA (young listing) passes with a caveat instead of failing.
    Callers that omit rising2 get the price-only gate (ETF ledgers).

    Returns (failed_conditions, ordering_warnings, caveat_200_missing).
    """
    failed: list[str] = []
    warnings: list[str] = []
    if sma20 is None:
        return [f"insufficient history (< {WINDOW + 1} monthly bars)"], [], False
    if not (close > sma20):
        failed.append("price below 20m SMA")
    if sma50 is None:
        failed.append("insufficient history for 50m SMA (< 51 monthly bars)")
    elif not (close > sma50):
        failed.append("price below 50m SMA")
    if rising2 is False:
        failed.append(rising_note)
    elif rising2 is None:
        failed.append(rising_note)
    if sma200 is None:
        return failed, warnings, True
    if not (close > sma200):
        failed.append("price below 200m SMA")
    if sma50 is not None:
        if not (sma20 > sma50):
            failed.append("20m SMA below 50m SMA")
        if not (sma50 > sma200):
            failed.append("50m SMA below 200m SMA")
    if not (sma20 > sma200):
        failed.append("20m SMA below 200m SMA")
    return failed, [], False


# --- Gmail SMTP delivery (shared by the monitor digest and the ledger email) ---


def smtp_send_with_retry(
    send_once,
    attempts: int = SMTP_ATTEMPTS,
    sleep=time.sleep,
) -> None:
    """Run send_once() (connect + login + send) with transient-failure retry.

    Autopsy, Friday 2026-12-04: the weekly ledger email died with
    ``smtplib.SMTPServerDisconnected: Connection unexpectedly closed`` raised
    ~0.25s into ``server.login()``. Connection-level drops are retried with
    linear backoff; credential rejections fail immediately with a message
    that names the exact secret to fix (a 16-character App Password, no
    spaces/quotes). A persistent disconnect is reported as "most likely an
    invalid/revoked App Password or a Google sign-in block" because Gmail
    sometimes drops the connection at AUTH instead of sending 535 — the two
    causes are indistinguishable from outside.
    """
    last: Exception | None = None
    for i in range(attempts):
        try:
            send_once()
            return
        except smtplib.SMTPAuthenticationError as exc:
            raise RuntimeError(
                "Gmail REJECTED the credentials (SMTPAuthenticationError "
                f"{exc.smtp_code}: {exc.smtp_error}). GMAIL_APP_PASSWORD must "
                "be a 16-character App Password for this account — generate "
                "one at https://myaccount.google.com/apppasswords and paste "
                "it into the repo secret WITHOUT spaces or quotes."
            ) from exc
        except (smtplib.SMTPServerDisconnected, TimeoutError, OSError) as exc:
            last = exc
            if i + 1 < attempts:
                sleep(SMTP_BACKOFF_SECONDS * (i + 1))
    raise RuntimeError(
        f"Gmail SMTP connection dropped {attempts}x in a row "
        f"({type(last).__name__}: {last}). Most likely an invalid/revoked "
        "GMAIL_APP_PASSWORD or a Google sign-in block (check "
        "https://accounts.google.com/Notifications for a blocked sign-in) — "
        "if both check out, it was a transient Gmail/network outage; re-run "
        "the workflow."
    ) from last
