from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crypto_market_sentiment_driver import CryptoMarketSentimentDriver, CryptoMarketSentimentDriverDict
from .enums.trend import TrendOrStr


class CryptoMarketSentimentResponse(SdkBaseModel):
    """Service-level Reddit Crypto market sentiment across all tracked assets."""

    buzz_score: float
    """Service-wide Reddit Crypto heat score relative to the trailing 90-day baseline for the selected period"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Total Reddit mentions across the selected period, including inherited thread-context mentions"""

    unique_posts: int
    """Exact distinct Reddit post count across the selected UTC period"""

    subreddit_count: int
    """Distinct subreddits contributing in the selected period"""

    total_upvotes: int
    """Total upvotes across attributed mentions in the selected period"""

    active_tickers: int
    """Number of crypto symbols with activity in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Service-wide average sentiment score across the selected period"""

    positive_count: int
    """Deprecated. Prefer bullish_pct with mentions for public analysis; retained for v1 compatibility."""

    negative_count: int
    """Deprecated. Prefer bearish_pct with mentions for public analysis; retained for v1 compatibility."""

    neutral_count: int
    """Deprecated. Prefer bullish_pct, bearish_pct and mentions for public analysis; retained for v1 compatibility."""

    bullish_pct: int
    """Bullish mention percentage"""

    bearish_pct: int
    """Bearish mention percentage"""

    trend_history: Optional[list[float]] = UNSET
    """Daily service-wide Reddit Crypto heat scores (oldest→newest), each calibrated relative to the trailing 90-day
    baseline. Length = max(requested_days, 7) for successful requests; windows before platform availability return HTTP
    422."""

    drivers: Optional[list[CryptoMarketSentimentDriver]] = UNSET
    """Top 5 tokens of the selected period by buzz_score. mentions and sentiment_score cover every day of the period."""


class CryptoMarketSentimentResponseDict(TypedDict):
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    mentions: int
    unique_posts: int
    subreddit_count: int
    total_upvotes: int
    active_tickers: int
    sentiment_score: NotRequired[float]
    positive_count: int
    negative_count: int
    neutral_count: int
    bullish_pct: int
    bearish_pct: int
    trend_history: NotRequired[list[float]]
    drivers: NotRequired[list[CryptoMarketSentimentDriverDict]]
