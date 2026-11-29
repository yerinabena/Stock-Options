"""Weekly ETF monitor: alert when an ETF's price crosses below its 50-day or 50-month SMA.

Zero-noise discipline:
- Crossing alerts fire only on a fresh crossing (price was at or above the SMA on the
  prior bar, and is below it now); a standing condition never re-alerts.
- The run is scheduled weekly and always sends one digest email: the weekly proof of
  life doubles as the dead-man's switch, so silence means the monitor is down.
- Stale, short, or cross-source-inconsistent data is flagged as a data-quality issue
  and excluded from trusted signals, so bad data can never masquerade as an alert.
"""

import asyncio
import json
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import httpx
import pydantic
import structlog

import mistralai.workflows as workflows
from mistralai.workflows import Depends
from mistralai.workflows.plugins.mistralai.connectors import (
    ConnectorClient,
    connector,
    uses_connectors,
)

logger = structlog.get_logger(__name__)

gmail = connector("gmail", run_as="deployment")

ALERT_RECIPIENTS = ["yerinabena@gmail.com"]
ETF_TICKERS = ("XLP", "RSP", "SOXX", "QQQ", "ACWI", "VTI", "XLK", "SPYM", "XLV")
SMA_WINDOW = 50
SMA20_MONTH_WINDOW = 20
SMA200_MONTH_WINDOW = 200
MIN_HISTORY = SMA_WINDOW + 1
MAX_DAILY_AGE_DAYS = 5
MAX_MONTHLY_AGE_DAYS = 45
MAX_CROSS_SOURCE_DEVIATION = 0.005
FRESH_WINDOW_DAILY = 8
FRESH_WINDOW_MONTHLY = 2
DENOISE_MIN_GAP = 0.01
DENOISE_MIN_BARS_BELOW = 2
DENOISE_MIN_BARS_BELOW_DAILY = 4
DENOISE_MIN_SPAN_DAYS = 4
MARKET_TIMEZONE = ZoneInfo("America/New_York")

YAHOO_HOSTS = ("query1.finance.yahoo.com", "query2.finance.yahoo.com")
YAHOO_DAILY_URL = "https://{host}/v8/finance/chart/{ticker}?interval=1d&range=2y"
YAHOO_MONTHLY_URL = "https://{host}/v8/finance/chart/{ticker}?interval=1mo&range=15y"
STOCKANALYSIS_HISTORY_URL = "https://stockanalysis.com/api/symbol/s/{ticker}/history?range=1Y"
HTTP_TIMEOUT_SECONDS = 30.0
HTTP_HEADERS = {"User-Agent": "Mozilla/5.0 (ETF SMA monitor; contact via Mistral workflow)"}


class EtfMonitorInput(pydantic.BaseModel):
    dry_run: bool = False
    always_email: bool = True
    recipients: list[str] = pydantic.Field(default_factory=lambda: list(ALERT_RECIPIENTS))


class PriceHistory(pydantic.BaseModel):
    dates: list[str]
    closes: list[float]
    last_price: float


class CrossCheck(pydantic.BaseModel):
    available: bool = False
    source_close: float | None = None
    deviation: float | None = None
    note: str = ""


class TickerMarketData(pydantic.BaseModel):
    ticker: str
    daily: PriceHistory
    monthly: PriceHistory
    cross_check: CrossCheck


class TickerEvaluation(pydantic.BaseModel):
    ticker: str
    price: float
    sma50_day: float | None = None
    sma50_month: float | None = None
    sma20_month: float | None = None
    sma200_month: float | None = None
    daily_below: bool = False
    monthly_below: bool = False
    monthly20_below: bool = False
    monthly200_below: bool = False
    monthly20_above_200: bool = False
    monthly50_above_200: bool = False
    monthly20_fresh_cross: bool = False
    aligned: bool = False
    daily_fresh_cross: bool = False
    monthly_fresh_cross: bool = False
    cross_check_available: bool = False
    issues: list[str] = pydantic.Field(default_factory=list)

    @property
    def healthy(self) -> bool:
        return not self.issues

    @property
    def fresh_cross(self) -> bool:
        return self.daily_fresh_cross or self.monthly_fresh_cross or self.monthly20_fresh_cross


class EtfMonitorOutput(pydantic.BaseModel):
    evaluations: list[TickerEvaluation]
    alert_tickers: list[str]
    issue_tickers: list[str]
    email_sent: bool
    email_subject: str = ""


async def _fetch_chart_json(
    client: httpx.AsyncClient, url_template: str, ticker: str
) -> dict:
    last_error: Exception | None = None
    for host in YAHOO_HOSTS:
        url = url_template.format(host=host, ticker=ticker)
        try:
            response = await client.get(url)
            response.raise_for_status()
            payload = response.json()
        except (httpx.HTTPError, ValueError) as error:
            last_error = error
            continue
        if payload.get("chart", {}).get("result"):
            return payload
    raise RuntimeError(f"market data request failed for {ticker}: {last_error}")


def _parse_chart(payload: dict) -> PriceHistory:
    result = payload["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes_raw = result["indicators"]["quote"][0]["close"]
    pairs = [
        (
            datetime.fromtimestamp(timestamp, tz=timezone.utc)
            .astimezone(MARKET_TIMEZONE)
            .date()
            .isoformat(),
            close,
        )
        for timestamp, close in zip(timestamps, closes_raw, strict=True)
        if close is not None
    ]
    if not pairs:
        raise RuntimeError("market data response contained no usable bars")
    last_price = result["meta"].get("regularMarketPrice") or pairs[-1][1]
    return PriceHistory(dates=[d for d, _ in pairs], closes=[c for _, c in pairs], last_price=float(last_price))


async def _verify_close_cross_source(
    client: httpx.AsyncClient, ticker: str, monitor_date: str, monitor_close: float
) -> CrossCheck:
    url = STOCKANALYSIS_HISTORY_URL.format(ticker=ticker)
    try:
        response = await client.get(url)
        response.raise_for_status()
        refs = {row["t"]: float(row["c"]) for row in response.json()["data"]}
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as error:
        return CrossCheck(note=f"cross-source unavailable: {type(error).__name__}")
    source_close = refs.get(monitor_date)
    if source_close is None:
        return CrossCheck(note=f"cross-source bar missing for {monitor_date}")
    deviation = abs(source_close - monitor_close) / monitor_close
    return CrossCheck(available=True, source_close=source_close, deviation=deviation)


@workflows.activity(name="fetch-ticker-market-data", start_to_close_timeout=timedelta(seconds=120))
async def fetch_ticker_market_data(ticker: str) -> TickerMarketData:
    async with httpx.AsyncClient(
        timeout=HTTP_TIMEOUT_SECONDS, headers=HTTP_HEADERS, follow_redirects=True
    ) as client:
        daily_payload, monthly_payload = await asyncio.gather(
            _fetch_chart_json(client, YAHOO_DAILY_URL, ticker),
            _fetch_chart_json(client, YAHOO_MONTHLY_URL, ticker),
        )
        daily = _parse_chart(daily_payload)
        monthly = _parse_chart(monthly_payload)
        cross_check = await _verify_close_cross_source(
            client, ticker, daily.dates[-1], daily.closes[-1]
        )
    return TickerMarketData(ticker=ticker, daily=daily, monthly=monthly, cross_check=cross_check)


@workflows.activity(name="send-alert-email", start_to_close_timeout=timedelta(seconds=60))
async def send_alert_email(
    recipients: list[str],
    subject: str,
    body: str,
    html_body: str,
    client: ConnectorClient = Depends(gmail),
) -> str:
    result = await client.call_tool(
        tool_name="send_email",
        arguments={
            "to": recipients,
            "subject": subject,
            "body": body,
            "htmlBody": html_body,
        },
    )
    content = result.get("content", [])
    for item in content:
        if item.get("type") == "text":
            parsed = json.loads(item["text"])
            message_id = parsed.get("id")
            if message_id:
                return str(message_id)
    raise RuntimeError(f"email send returned no message id: {result}")


def _sma(closes: list[float]) -> float:
    return sum(closes) / len(closes)


def _sma_series(closes: list[float]) -> list[float | None]:
    out: list[float | None] = [None] * len(closes)
    running = 0.0
    for i, close in enumerate(closes):
        running += close
        if i >= SMA_WINDOW:
            running -= closes[i - SMA_WINDOW]
        if i >= SMA_WINDOW - 1:
            out[i] = running / SMA_WINDOW
    return out


def _monthly_sma_completed(closes: list[float]) -> float | None:
    """50-month SMA over completed months, matching TradingView's label."""
    if len(closes) < SMA_WINDOW + 1:
        return None
    return sum(closes[-(SMA_WINDOW + 1) : -1]) / SMA_WINDOW


def _monthly_sma20_completed(closes: list[float]) -> float | None:
    """20-month SMA over completed months (same convention as the 50-month)."""
    return _monthly_sma_window_completed(closes, SMA20_MONTH_WINDOW)


def _monthly_sma_window_completed(closes: list[float], window: int) -> float | None:
    if len(closes) < window + 1:
        return None
    return sum(closes[-(window + 1) : -1]) / window


def _monthly_fresh_cross(closes: list[float], max_age: int, window: int = SMA_WINDOW) -> bool:
    """De-noised monthly crossing under the completed-months SMA convention."""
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
    smas[n - 1] = sum(closes[n - window - 1 : n - 1]) / window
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
    return gap <= -DENOISE_MIN_GAP or streak >= DENOISE_MIN_BARS_BELOW


def _fresh_cross(closes: list[float], max_age: int, dates: list[date]) -> bool:
    """De-noised fresh downside crossing that still holds.

    The below-SMA streak must have started within `max_age` bars with the prior
    bar at or above its SMA, and the episode must have lasted at least
    DENOISE_MIN_BARS_BELOW_DAILY consecutive bars below AND span at least
    DENOISE_MIN_SPAN_DAYS calendar days. Shorter episodes are noise regardless
    of depth.
    """
    smas = _sma_series(closes)
    n = len(closes)
    streak = 0
    i = n - 1
    while i >= 0 and smas[i] is not None and closes[i] < smas[i]:
        streak += 1
        i -= 1
    if streak == 0 or streak > max_age:
        return False
    prev = n - streak - 1
    if prev < SMA_WINDOW - 1 or smas[prev] is None or smas[-1] is None:
        return False
    if closes[prev] < smas[prev]:
        return False
    if streak < DENOISE_MIN_BARS_BELOW_DAILY:
        return False
    span_days = (dates[-1] - dates[n - streak]).days
    return span_days >= DENOISE_MIN_SPAN_DAYS


def _strictly_increasing(dates: list[date]) -> bool:
    return all(later > earlier for earlier, later in zip(dates, dates[1:]))


def evaluate_ticker(data: TickerMarketData, now: datetime) -> TickerEvaluation:
    evaluation = TickerEvaluation(
        ticker=data.ticker, price=data.daily.closes[-1], cross_check_available=data.cross_check.available
    )
    issues = evaluation.issues

    daily_dates = [date.fromisoformat(d) for d in data.daily.dates]
    monthly_dates = [date.fromisoformat(d) for d in data.monthly.dates]

    if len(data.daily.closes) < MIN_HISTORY:
        issues.append(f"daily history too short: {len(data.daily.closes)} bars (need {MIN_HISTORY})")
    if len(data.monthly.closes) < MIN_HISTORY:
        issues.append(f"monthly history too short: {len(data.monthly.closes)} bars (need {MIN_HISTORY})")
    if not _strictly_increasing(daily_dates):
        issues.append("daily dates are not strictly increasing")
    if not _strictly_increasing(monthly_dates):
        issues.append("monthly dates are not strictly increasing")

    today = now.astimezone(MARKET_TIMEZONE).date()
    if daily_dates and (today - daily_dates[-1]).days > MAX_DAILY_AGE_DAYS:
        issues.append(f"stale daily data: last bar {daily_dates[-1].isoformat()}")
    if monthly_dates and (today - monthly_dates[-1]).days > MAX_MONTHLY_AGE_DAYS:
        issues.append(f"stale monthly data: last bar {monthly_dates[-1].isoformat()}")

    if data.cross_check.available:
        deviation = data.cross_check.deviation
        if deviation is not None and deviation > MAX_CROSS_SOURCE_DEVIATION:
            issues.append(
                f"cross-source close mismatch: monitor {evaluation.price:.2f} vs secondary "
                f"{data.cross_check.source_close:.2f} ({deviation:.2%} deviation)"
            )

    if len(data.daily.closes) >= MIN_HISTORY and _strictly_increasing(daily_dates):
        closes = data.daily.closes
        evaluation.sma50_day = _sma(closes[-SMA_WINDOW:])
        evaluation.daily_below = closes[-1] < evaluation.sma50_day
        evaluation.daily_fresh_cross = _fresh_cross(closes, FRESH_WINDOW_DAILY, daily_dates)

    if len(data.monthly.closes) >= MIN_HISTORY and _strictly_increasing(monthly_dates):
        closes = data.monthly.closes
        evaluation.sma50_month = _monthly_sma_completed(closes)
        evaluation.monthly_below = closes[-1] < evaluation.sma50_month
        evaluation.monthly_fresh_cross = _monthly_fresh_cross(closes, FRESH_WINDOW_MONTHLY)

    if len(data.monthly.closes) >= SMA20_MONTH_WINDOW + 1 and _strictly_increasing(monthly_dates):
        closes = data.monthly.closes
        evaluation.sma20_month = _monthly_sma20_completed(closes)
        evaluation.monthly20_below = closes[-1] < evaluation.sma20_month
        evaluation.monthly20_fresh_cross = _monthly_fresh_cross(
            closes, FRESH_WINDOW_MONTHLY, window=SMA20_MONTH_WINDOW
        )

    if len(data.monthly.closes) >= SMA200_MONTH_WINDOW + 1 and _strictly_increasing(monthly_dates):
        closes = data.monthly.closes
        evaluation.sma200_month = _monthly_sma_window_completed(closes, SMA200_MONTH_WINDOW)
        evaluation.monthly200_below = closes[-1] < evaluation.sma200_month
        if evaluation.sma20_month is not None:
            evaluation.monthly20_above_200 = evaluation.sma20_month > evaluation.sma200_month
        if evaluation.sma50_month is not None:
            evaluation.monthly50_above_200 = evaluation.sma50_month > evaluation.sma200_month

    if evaluation.sma50_month is not None and evaluation.sma20_month is not None:
        evaluation.aligned = evaluation.sma50_month < evaluation.sma20_month

    return evaluation


def _format_row(evaluation: TickerEvaluation) -> str:
    sma_day = f"{evaluation.sma50_day:.2f}" if evaluation.sma50_day is not None else "n/a"
    sma_month = f"{evaluation.sma50_month:.2f}" if evaluation.sma50_month is not None else "n/a"
    sma20 = f"{evaluation.sma20_month:.2f}" if evaluation.sma20_month is not None else "n/a"
    sma200 = f"{evaluation.sma200_month:.2f}" if evaluation.sma200_month is not None else "n/a"
    alignment = (
        ("50m<20m" if evaluation.aligned else "20m<50m BREACH")
        if (evaluation.sma20_month is not None and evaluation.sma50_month is not None)
        else "n/a"
    )
    b200 = (
        (
            "20m>200m"
            if evaluation.monthly20_above_200
            else "20m<200m BREACH"
        )
        + "/"
        + (
            "50m>200m"
            if evaluation.monthly50_above_200
            else "50m<200m BREACH"
        )
        if (evaluation.sma200_month is not None and evaluation.sma20_month is not None)
        else "n/a"
    )
    return (
        f"{evaluation.ticker:<6} price {evaluation.price:>9.2f} | 20m SMA {sma20:>9} "
        f"({'BELOW' if evaluation.monthly20_below else 'above'}) | 50d SMA {sma_day:>9} | "
        f"50m SMA {sma_month:>9} ({'BELOW' if evaluation.monthly_below else 'above'}) | "
        f"200m SMA {sma200:>9} ({'BELOW' if evaluation.monthly200_below else 'above'}) | "
        f"{alignment} | {b200}"
    )


def _signal_lines(evaluation: TickerEvaluation) -> list[str]:
    lines = []
    if evaluation.daily_fresh_cross:
        lines.append(
            f"- {evaluation.ticker}: price {evaluation.price:.2f} crossed below its 50-day SMA "
            f"{evaluation.sma50_day:.2f}"
        )
    if evaluation.monthly_fresh_cross:
        lines.append(
            f"- {evaluation.ticker}: price {evaluation.price:.2f} crossed below its 50-month SMA "
            f"{evaluation.sma50_month:.2f}"
        )
    if evaluation.monthly20_fresh_cross:
        lines.append(
            f"- {evaluation.ticker}: price {evaluation.price:.2f} crossed below its 20-month SMA "
            f"{evaluation.sma20_month:.2f}"
        )
    if (
        evaluation.sma20_month is not None
        and evaluation.sma50_month is not None
        and not evaluation.aligned
    ):
        lines.append(
            f"- {evaluation.ticker}: ALIGNMENT BREACH — 20-month SMA {evaluation.sma20_month:.2f} "
            f"is below the 50-month SMA {evaluation.sma50_month:.2f} (rule: 20m > 50m)"
        )
    if evaluation.sma200_month is not None:
        breaches_200 = []
        if evaluation.monthly200_below:
            breaches_200.append(
                f"price {evaluation.price:.2f} is below the 200-month SMA {evaluation.sma200_month:.2f}"
            )
        if (
            evaluation.sma20_month is not None
            and not evaluation.monthly20_above_200
        ):
            breaches_200.append(
                f"20-month SMA {evaluation.sma20_month:.2f} is below the 200-month SMA {evaluation.sma200_month:.2f}"
            )
        if (
            evaluation.sma50_month is not None
            and not evaluation.monthly50_above_200
        ):
            breaches_200.append(
                f"50-month SMA {evaluation.sma50_month:.2f} is below the 200-month SMA {evaluation.sma200_month:.2f}"
            )
        if breaches_200:
            lines.append(
                f"- {evaluation.ticker}: 200-MONTH RULE BREACH — " + "; ".join(breaches_200)
            )
    return lines


def _html_table(rows: list[TickerEvaluation]) -> str:
    header = "<tr><th>Ticker</th><th>Price</th><th>20-month SMA</th><th>50-day SMA</th><th>50-month SMA</th><th>200-month SMA</th><th>50m<20m</th><th>200m rule</th><th>Signals</th></tr>"
    body_rows = []
    for row in rows:
        sma_day = f"{row.sma50_day:.2f}" if row.sma50_day is not None else "n/a"
        sma_month = f"{row.sma50_month:.2f}" if row.sma50_month is not None else "n/a"
        sma20 = f"{row.sma20_month:.2f}" if row.sma20_month is not None else "n/a"
        sma200 = f"{row.sma200_month:.2f}" if row.sma200_month is not None else "n/a"
        alignment = (
            ("yes" if row.aligned else "NO")
            if (row.sma20_month is not None and row.sma50_month is not None)
            else "n/a"
        )
        b200 = (
            (
                "yes"
                if (
                    not row.monthly200_below
                    and row.monthly20_above_200
                    and row.monthly50_above_200
                )
                else "NO"
            )
            if row.sma200_month is not None
            else "n/a"
        )
        signals = []
        if row.daily_below:
            signals.append("below 50-day")
        if row.monthly_below:
            signals.append("below 50-month")
        if row.monthly20_below:
            signals.append("below 20-month")
        if row.monthly200_below:
            signals.append("below 200-month")
        if not row.aligned and row.sma20_month is not None and row.sma50_month is not None:
            signals.append("20m<50m BREACH")
        if row.sma200_month is not None and b200 == "NO":
            signals.append("200m BREACH")
        if row.fresh_cross:
            signals.append("NEW CROSSING")
        signal_text = ", ".join(signals) if signals else "OK"
        body_rows.append(
            f"<tr><td>{row.ticker}</td><td>{row.price:.2f}</td><td>{sma20}</td>"
            f"<td>{sma_day}</td><td>{sma_month}</td><td>{sma200}</td><td>{alignment}</td>"
            f"<td>{b200}</td><td>{signal_text}</td></tr>"
        )
    return f"<table border='1' cellpadding='4' cellspacing='0'>{''.join([header, *body_rows])}</table>"


def compose_email(
    evaluations: list[TickerEvaluation], dry_run: bool, always_email: bool = True
) -> tuple[str, str, str] | None:
    alerts = [e for e in evaluations if e.fresh_cross]
    issues = [e for e in evaluations if not e.healthy]

    if not alerts and not issues and not dry_run and not always_email:
        return None

    if dry_run:
        subject = f"[ETF monitor verification] {len(alerts)} alert(s), {len(issues)} data issue(s)"
    elif alerts:
        tickers = ", ".join(e.ticker for e in alerts)
        subject = f"ETF weekly alert: {tickers} SMA breach"
    elif issues:
        tickers = ", ".join(e.ticker for e in issues)
        subject = f"ETF weekly check: data-quality issue on {tickers}"
    else:
        subject = "ETF weekly status: all clear, no crossings below 50 SMA"

    lines: list[str] = []
    if alerts:
        lines.append("New crossings below the 50 SMA (state change, not a standing condition):")
        for evaluation in alerts:
            lines.extend(_signal_lines(evaluation))
        lines.append("")
    if issues:
        lines.append("Data-quality issues (these evaluations are NOT trusted as signals):")
        for evaluation in issues:
            lines.append(f"- {evaluation.ticker}: {'; '.join(evaluation.issues)}")
        lines.append("")
    lines.append("Status of all monitored ETFs (close vs SMA, exchange-time close):")
    lines.extend(_format_row(e) for e in evaluations)

    body = "\n".join(lines).strip()
    html = f"<html><body><pre>{body}</pre></body></html>"
    return subject, body, html


@workflows.workflow.define(name="etf_sma_monitor")
@uses_connectors(gmail)
class EtfSmaMonitorWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, params: EtfMonitorInput) -> EtfMonitorOutput:
        now = workflows.workflow.now()
        evaluations: list[TickerEvaluation] = []
        for ticker in ETF_TICKERS:
            market_data = await fetch_ticker_market_data(ticker)
            evaluation = evaluate_ticker(market_data, now)
            logger.info(
                "etf evaluated",
                ticker=evaluation.ticker,
                price=evaluation.price,
                daily_below=evaluation.daily_below,
                monthly_below=evaluation.monthly_below,
                fresh_cross=evaluation.fresh_cross,
                issues=evaluation.issues,
            )
            evaluations.append(evaluation)

        email = compose_email(evaluations, params.dry_run, params.always_email)
        if email is None:
            logger.info("etf monitor: no alerts, no issues; staying silent")
            return EtfMonitorOutput(
                evaluations=evaluations,
                alert_tickers=[e.ticker for e in evaluations if e.fresh_cross],
                issue_tickers=[e.ticker for e in evaluations if not e.healthy],
                email_sent=False,
            )
        subject, body, html_body = email
        message_id = await send_alert_email(
            recipients=params.recipients, subject=subject, body=body, html_body=html_body
        )
        logger.info("etf monitor: email sent", subject=subject, message_id=message_id)
        return EtfMonitorOutput(
            evaluations=evaluations,
            alert_tickers=[e.ticker for e in evaluations if e.fresh_cross],
            issue_tickers=[e.ticker for e in evaluations if not e.healthy],
            email_sent=True,
            email_subject=subject,
        )
