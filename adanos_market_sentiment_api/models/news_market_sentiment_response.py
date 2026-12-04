from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr
from .news_market_sentiment_driver import NewsMarketSentimentDriver, NewsMarketSentimentDriverDict


class NewsMarketSentimentResponse(SdkBaseModel):
    """Service-level News market sentiment across all tracked stocks."""

    buzz_score: float
    """Service-wide News heat score relative to the service's trailing 90-day baseline. Around 50 = normal coverage
    heat, higher values = hotter-than-usual coverage."""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """News mentions across the selected period"""

    unique_articles: int
    """Exact distinct article count across the selected UTC period"""

    source_count: int
    """Exact distinct news-source breadth across the selected UTC period"""

    active_tickers: int
    """Number of tickers with news activity in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Service-wide average news sentiment score"""

    positive_count: int
    """Deprecated. Prefer bullish_pct with mentions for public analysis; retained for v1 compatibility."""

    negative_count: int
    """Deprecated. Prefer bearish_pct with mentions for public analysis; retained for v1 compatibility."""

    neutral_count: int
    """Deprecated. Prefer bullish_pct, bearish_pct and mentions for public analysis; retained for v1 compatibility."""

    bullish_pct: int
    """Bullish news mention percentage"""

    bearish_pct: int
    """Bearish news mention percentage"""

    trend_history: Optional[list[float]] = UNSET
    """Daily service-wide buzz scores (oldest→newest) using the same relative baseline calibration. Length =
    max(requested_days, 7) for successful requests; windows before platform availability return HTTP 422."""

    drivers: Optional[list[NewsMarketSentimentDriver]] = UNSET
    """Top 5 stocks of the selected period by buzz_score. mentions and sentiment_score cover every day of the period."""


class NewsMarketSentimentResponseDict(TypedDict):
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    mentions: int
    unique_articles: int
    source_count: int
    active_tickers: int
    sentiment_score: NotRequired[float]
    positive_count: int
    negative_count: int
    neutral_count: int
    bullish_pct: int
    bearish_pct: int
    trend_history: NotRequired[list[float]]
    drivers: NotRequired[list[NewsMarketSentimentDriverDict]]
