from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daily_trend_item import DailyTrendItem, DailyTrendItemDict
from .enums.trend import TrendOrStr
from .subreddit_count_model import SubredditCountModel, SubredditCountModelDict
from .top_mention import TopMention, TopMentionDict


class StockSentiment(SdkBaseModel):
    """Detailed sentiment analysis for a specific stock ticker."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name (null if unknown)"""

    found: bool
    """Legacy v1 data-availability flag. ``true`` means this service has qualifying data for this asset/window.
    ``false`` means the asset is supported, but this service has no qualifying data for the requested window. Planned
    for removal in v2."""

    buzz_score: Optional[float] = UNSET
    """Buzz Score (0-100). Asymptotic scaling above 50."""

    mentions: Optional[int] = UNSET
    """Total attributed mentions in the selected period, including inherited thread-context mentions"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score (-1 bearish to +1 bullish)"""

    positive_count: Optional[int] = UNSET
    """Deprecated. Prefer bullish_pct with mentions for public analysis; retained for v1 compatibility."""

    negative_count: Optional[int] = UNSET
    """Deprecated. Prefer bearish_pct with mentions for public analysis; retained for v1 compatibility."""

    neutral_count: Optional[int] = UNSET
    """Deprecated. Prefer bullish_pct, bearish_pct and mentions for public analysis; retained for v1 compatibility."""

    total_upvotes: Optional[int] = UNSET
    """Total upvotes across attributed mentions"""

    unique_posts: Optional[int] = UNSET
    """Number of unique posts"""

    subreddit_count: Optional[int] = UNSET
    """Number of subreddits with mentions"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    bullish_pct: Optional[int] = UNSET
    """Percentage of bullish mentions"""

    bearish_pct: Optional[int] = UNSET
    """Percentage of bearish mentions"""

    period_days: Optional[int] = UNSET
    """Analysis period in days"""

    top_subreddits: Optional[list[SubredditCountModel]] = UNSET
    """Top subreddits by attributed mention count"""

    daily_trend: Optional[list[DailyTrendItem]] = UNSET
    """Daily attributed mention breakdown for the selected period, with sentiment and buzz_score"""

    top_mentions: Optional[list[TopMention]] = UNSET
    """Top explicit mentions from the selected period, ranked by upvotes"""


class StockSentimentDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    found: bool
    buzz_score: NotRequired[float]
    mentions: NotRequired[int]
    sentiment_score: NotRequired[float]
    positive_count: NotRequired[int]
    negative_count: NotRequired[int]
    neutral_count: NotRequired[int]
    total_upvotes: NotRequired[int]
    unique_posts: NotRequired[int]
    subreddit_count: NotRequired[int]
    trend: NotRequired[TrendOrStr]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    period_days: NotRequired[int]
    top_subreddits: NotRequired[list[SubredditCountModelDict]]
    daily_trend: NotRequired[list[DailyTrendItemDict]]
    top_mentions: NotRequired[list[TopMentionDict]]
