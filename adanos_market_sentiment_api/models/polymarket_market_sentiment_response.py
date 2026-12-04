from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr
from .polymarket_market_sentiment_driver import PolymarketMarketSentimentDriver, PolymarketMarketSentimentDriverDict


class PolymarketMarketSentimentResponse(SdkBaseModel):
    """Service-level Polymarket market sentiment across all tracked stocks."""

    buzz_score: float
    """Service-wide Polymarket heat score relative to the service's trailing 90-day baseline. Around 50 = normal
    activity, higher values = hotter-than-usual Polymarket activity."""

    trend: Optional[TrendOrStr] = UNSET
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. Null when the selected window has no measurable Polymarket heat. For ``from``/``to``,
    anchors at ``to`` (or now when ``to`` is today)."""

    trade_count: int
    """Service-wide trade count in the selected period"""

    market_count: int
    """Sum of ticker-level catalog lifetime-overlap market counts in the selected UTC window; not a cross-ticker global
    condition-id union"""

    current_market_count: int
    """Sum of ticker-level currently open markets in the latest UTC-day snapshot; use this for live-only market
    breadth"""

    unique_traders: Optional[int] = UNSET
    """Exact service-wide observed participant/proxy-wallet union in the selected period; null when retained
    wallet-level trades do not fully cover the requested window"""

    total_liquidity: float
    """Windowed aggregated liquidity signal in USD over the selected period"""

    active_tickers: int
    """Number of tickers with market activity in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Service-wide weighted orderbook-aware implied sentiment score"""

    positive_count: int
    """Deprecated. Outcome-aware bullish market count retained for v1 compatibility; prefer bullish_pct with trade_count
    and market_count for public analysis."""

    negative_count: int
    """Deprecated. Outcome-aware bearish market count retained for v1 compatibility; prefer bearish_pct with trade_count
    and market_count for public analysis."""

    neutral_count: int
    """Deprecated. Outcome-aware neutral/unclassified market count retained for v1 compatibility; prefer bullish_pct,
    bearish_pct, trade_count and market_count for public analysis."""

    bullish_pct: int
    """Outcome-aware bullish market percentage"""

    bearish_pct: int
    """Outcome-aware bearish market percentage"""

    trend_history: Optional[list[float]] = UNSET
    """Daily service-wide buzz scores (oldest→newest) using the same relative baseline calibration. Length =
    max(requested_days, 7) for successful requests; windows before platform availability return HTTP 422."""

    drivers: Optional[list[PolymarketMarketSentimentDriver]] = UNSET
    """Top 5 stocks of the selected period by buzz_score. trade_count and sentiment_score cover every day of the
    period."""


class PolymarketMarketSentimentResponseDict(TypedDict):
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    trade_count: int
    market_count: int
    current_market_count: int
    unique_traders: NotRequired[int]
    total_liquidity: float
    active_tickers: int
    sentiment_score: NotRequired[float]
    positive_count: int
    negative_count: int
    neutral_count: int
    bullish_pct: int
    bearish_pct: int
    trend_history: NotRequired[list[float]]
    drivers: NotRequired[list[PolymarketMarketSentimentDriverDict]]
