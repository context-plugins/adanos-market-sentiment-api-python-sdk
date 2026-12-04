from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr
from .reddit_market_sentiment_driver import RedditMarketSentimentDriver, RedditMarketSentimentDriverDict


class RedditMarketSentimentResponse(SdkBaseModel):
    """Service-level Reddit market sentiment across all tracked stocks."""

    buzz_score: float
    """Service-wide Reddit heat score relative to the service's trailing 90-day baseline. Around 50 = normal activity,
    higher values = hotter-than-usual service activity."""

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
    """Number of tickers with qualifying attributed Reddit activity in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Service-wide average sentiment score across all qualifying mentions in the selected period"""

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
    """Daily service-wide buzz scores (oldest→newest) using the same relative baseline calibration. Length =
    max(requested_days, 7) for successful requests; windows before platform availability return HTTP 422."""

    drivers: Optional[list[RedditMarketSentimentDriver]] = UNSET
    """Top 5 stocks of the selected period by buzz_score. mentions and sentiment_score cover every day of the period."""


class RedditMarketSentimentResponseDict(TypedDict):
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
    drivers: NotRequired[list[RedditMarketSentimentDriverDict]]
