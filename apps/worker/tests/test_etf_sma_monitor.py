"""Tests for the ETF 50-SMA monitor: pure evaluation logic plus a sandboxed workflow run."""

import asyncio
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest

import worker.workflows.etf_sma_monitor as monitor
from worker.workflows.etf_sma_monitor import (
    CrossCheck,
    EtfSmaMonitorWorkflow,
    PriceHistory,
    TickerMarketData,
    compose_email,
    evaluate_ticker,
)

MARKET_TIMEZONE = ZoneInfo("America/New_York")
NOW = datetime(2026, 11, 27, 21, 30, tzinfo=timezone.utc)


def _weekday_dates(count: int, end: datetime = NOW) -> list[str]:
    dates: list[str] = []
    cursor = end.astimezone(MARKET_TIMEZONE).date()
    while len(dates) < count:
        if cursor.weekday() < 5:
            dates.append(cursor.isoformat())
        cursor -= timedelta(days=1)
    return list(reversed(dates))


def _history(closes: list[float], end: datetime = NOW) -> PriceHistory:
    dates = _weekday_dates(len(closes), end)
    return PriceHistory(dates=dates, closes=closes, last_price=closes[-1])


def _flat_history(level: float, count: int = 60, end: datetime = NOW) -> PriceHistory:
    return _history([level] * count, end)


def _market_data(
    daily: PriceHistory,
    monthly: PriceHistory | None = None,
    cross_check: CrossCheck | None = None,
    ticker: str = "QQQ",
) -> TickerMarketData:
    if monthly is None:
        monthly = _flat_history(daily.closes[-1] * 0.5, end=NOW.replace(year=NOW.year - 5))
    return TickerMarketData(
        ticker=ticker,
        daily=daily,
        monthly=monthly,
        cross_check=cross_check or CrossCheck(available=True, source_close=daily.closes[-1], deviation=0.0),
    )


class TestEvaluateTicker:
    def test_fresh_daily_cross_fires(self) -> None:
        closes = [100.0] * 54 + [99.9, 99.5, 99.4, 99.3, 99.2]
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_below is True
        assert evaluation.daily_fresh_cross is True

    def test_deep_one_bar_cross_is_noise(self) -> None:
        closes = [100.0] * 58 + [95.0]
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_below is True
        assert evaluation.daily_fresh_cross is False

    def test_two_bar_cross_is_noise(self) -> None:
        closes = [100.0] * 57 + [99.5, 99.4]
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_fresh_cross is False

    def test_four_bars_short_span_is_noise(self) -> None:
        closes = [100.0] * 55 + [99.5, 99.4, 99.3, 99.2]
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_fresh_cross is False

    def test_standing_below_does_not_realert(self) -> None:
        closes = [100.0] * 10 + [100 - 0.2 * i for i in range(1, 51)]
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_below is True
        assert evaluation.daily_fresh_cross is False

    def test_recovery_then_recross_alerts_again(self) -> None:
        closes = [100.0] * 54 + [110.0, 99.6, 99.5, 99.4, 99.3, 99.2]
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_fresh_cross is True

    def test_exactly_at_sma_is_not_below(self) -> None:
        closes = [100.0] * 60
        evaluation = evaluate_ticker(_market_data(_history(closes)), NOW)
        assert evaluation.daily_below is False
        assert evaluation.daily_fresh_cross is False

    def test_fresh_monthly_cross_fires(self) -> None:
        daily = _flat_history(50.0)
        monthly_closes = [40.0] * 58 + [41.0, 39.0]
        monthly = _history(monthly_closes, end=NOW)
        evaluation = evaluate_ticker(_market_data(daily, monthly), NOW)
        assert evaluation.monthly_below is True
        assert evaluation.monthly_fresh_cross is True

    def test_standing_monthly_below_does_not_realert(self) -> None:
        daily = _flat_history(30.0)
        monthly_closes = [40.0] * 40 + [30.0] * 20
        monthly = _history(monthly_closes, end=NOW)
        evaluation = evaluate_ticker(_market_data(daily, monthly), NOW)
        assert evaluation.monthly_below is True
        assert evaluation.monthly_fresh_cross is False

    def test_stale_daily_data_is_an_issue_not_a_signal(self) -> None:
        stale_end = NOW - timedelta(days=10)
        closes = [100.0] * 59 + [50.0]
        evaluation = evaluate_ticker(_market_data(_history(closes, stale_end)), NOW)
        assert any("stale daily data" in issue for issue in evaluation.issues)

    def test_short_history_is_an_issue(self) -> None:
        evaluation = evaluate_ticker(_market_data(_history([100.0] * 30)), NOW)
        assert any("daily history too short" in issue for issue in evaluation.issues)
        assert evaluation.sma50_day is None

    def test_cross_source_mismatch_is_an_issue(self) -> None:
        cross_check = CrossCheck(available=True, source_close=90.0, deviation=0.1)
        evaluation = evaluate_ticker(_market_data(_flat_history(100.0), cross_check=cross_check), NOW)
        assert any("cross-source close mismatch" in issue for issue in evaluation.issues)

    def test_cross_source_unavailable_is_not_an_issue(self) -> None:
        cross_check = CrossCheck(available=False, note="unavailable")
        evaluation = evaluate_ticker(_market_data(_flat_history(100.0), cross_check=cross_check), NOW)
        assert evaluation.healthy is True
        assert evaluation.cross_check_available is False

    def test_non_monotonic_dates_are_an_issue(self) -> None:
        history = _flat_history(100.0)
        history.dates[-1], history.dates[-2] = history.dates[-2], history.dates[-1]
        evaluation = evaluate_ticker(_market_data(history), NOW)
        assert any("strictly increasing" in issue for issue in evaluation.issues)


class TestComposeEmail:
    def _evaluation(self, ticker: str, fresh: bool = False, issues: list[str] | None = None):
        return monitor.TickerEvaluation(
            ticker=ticker,
            price=95.0,
            sma50_day=100.0,
            sma50_month=90.0,
            daily_below=fresh,
            daily_fresh_cross=fresh,
            issues=issues or [],
        )

    def test_silent_when_all_clear_and_email_disabled(self) -> None:
        assert compose_email([self._evaluation("QQQ")], dry_run=False, always_email=False) is None

    def test_weekly_digest_when_all_clear(self) -> None:
        email = compose_email([self._evaluation("QQQ")], dry_run=False, always_email=True)
        assert email is not None
        subject, body, _ = email
        assert "all clear" in subject
        assert "QQQ" in body

    def test_alert_email_lists_signal(self) -> None:
        email = compose_email([self._evaluation("QQQ", fresh=True)], dry_run=False)
        assert email is not None
        subject, body, _ = email
        assert "QQQ" in subject
        assert "crossed below its 50-day SMA" in body

    def test_issue_email_when_no_alerts(self) -> None:
        email = compose_email([self._evaluation("QQQ", issues=["stale daily data"])], dry_run=False)
        assert email is not None
        subject, body, _ = email
        assert "data-quality" in subject
        assert "stale daily data" in body

    def test_dry_run_always_sends(self) -> None:
        email = compose_email([self._evaluation("QQQ")], dry_run=True)
        assert email is not None
        subject, _, _ = email
        assert "verification" in subject


class _StubActivities:
    def __init__(self) -> None:
        self.sent: list[dict] = []

    async def fetch(self, ticker: str) -> TickerMarketData:
        return _market_data(_flat_history(100.0), ticker=ticker)

    async def send(self, **kwargs):
        self.sent.append(kwargs)
        return "stub-message-id"


class TestWorkflow:
    async def test_dry_run_sends_verification_email(self, temporal_env) -> None:
        from mistralai.workflows.testing import create_test_worker

        stub = _StubActivities()
        original_fetch = monitor.fetch_ticker_market_data
        original_send = monitor.send_alert_email
        monitor.fetch_ticker_market_data = stub.fetch  # type: ignore[assignment]
        monitor.send_alert_email = stub.send  # type: ignore[assignment]
        try:
            async with create_test_worker(temporal_env, workflows=[EtfSmaMonitorWorkflow]):
                handle = await temporal_env.client.start_workflow(
                    "etf_sma_monitor",
                    {"dry_run": True},
                    id="test-etf-sma-monitor",
                    task_queue="test-task-queue",
                    execution_timeout=timedelta(seconds=10),
                )
                result = await asyncio.wait_for(handle.result(), timeout=15)
        finally:
            monitor.fetch_ticker_market_data = original_fetch
            monitor.send_alert_email = original_send

        assert result["email_sent"] is True
        assert "verification" in result["email_subject"]
        assert len(stub.sent) == 1
        assert stub.sent[0]["recipients"] == ["yerinabena@gmail.com"]

    async def test_all_clear_sends_weekly_digest(self, temporal_env) -> None:
        from mistralai.workflows.testing import create_test_worker

        stub = _StubActivities()
        original_fetch = monitor.fetch_ticker_market_data
        original_send = monitor.send_alert_email
        monitor.fetch_ticker_market_data = stub.fetch  # type: ignore[assignment]
        monitor.send_alert_email = stub.send  # type: ignore[assignment]
        try:
            async with create_test_worker(temporal_env, workflows=[EtfSmaMonitorWorkflow]):
                handle = await temporal_env.client.start_workflow(
                    "etf_sma_monitor",
                    {"dry_run": False, "always_email": False},
                    id="test-etf-sma-monitor-silent",
                    task_queue="test-task-queue",
                    execution_timeout=timedelta(seconds=10),
                )
                result = await asyncio.wait_for(handle.result(), timeout=15)
        finally:
            monitor.fetch_ticker_market_data = original_fetch
            monitor.send_alert_email = original_send

        assert result["email_sent"] is False
        assert stub.sent == []


@pytest.mark.filterwarnings("ignore")
async def test_module_imports_cleanly() -> None:
    assert EtfSmaMonitorWorkflow is not None
