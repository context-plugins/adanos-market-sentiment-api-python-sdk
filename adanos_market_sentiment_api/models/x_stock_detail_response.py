from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr
from .x_daily_trend_item import XDailyTrendItem, XDailyTrendItemDict
from .x_top_author import XTopAuthor, XTopAuthorDict
from .x_top_tweet import XTopTweet, XTopTweetDict


class XStockDetailResponse(SdkBaseModel):
    """Detailed X/Twitter data for a single stock, in the same format as the Reddit API."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name"""

    found: bool = True
    """Legacy v1 data-availability flag. ``true`` means this service has qualifying data for this asset/window.
    ``false`` means the asset is supported, but this service has no qualifying data for the requested window. Planned
    for removal in v2."""

    buzz_score: Optional[float] = UNSET
    """Buzz score (0-100) from tweet activity, including author diversity (null if not found)"""

    mentions: Optional[int] = UNSET
    """Total tweet mentions within the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score from tweet analysis (-1 to +1)"""

    positive_count: Optional[int] = UNSET
    """Deprecated. Prefer bullish_pct with mentions for public analysis; retained for v1 compatibility."""

    negative_count: Optional[int] = UNSET
    """Deprecated. Prefer bearish_pct with mentions for public analysis; retained for v1 compatibility."""

    neutral_count: Optional[int] = UNSET
    """Deprecated. Prefer bullish_pct, bearish_pct and mentions for public analysis; retained for v1 compatibility."""

    total_upvotes: Optional[int] = UNSET
    """Total likes across all tweet mentions"""

    unique_tweets: Optional[int] = UNSET
    """Number of unique tweets (distinct tweet_id)"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    bullish_pct: Optional[int] = UNSET
    """Percentage of bullish tweet mentions"""

    bearish_pct: Optional[int] = UNSET
    """Percentage of bearish tweet mentions"""

    period_days: Optional[int] = UNSET
    """Analysis period in days"""

    daily_trend: Optional[list[XDailyTrendItem]] = UNSET
    """Daily mention breakdown for the selected period"""

    top_tweets: Optional[list[XTopTweet]] = UNSET
    """Top tweets from the selected period, ranked by engagement (likes + retweets)"""

    top_authors: Optional[list[XTopAuthor]] = UNSET
    """Top X authors in the selected period with mentions, sentiment_score, buzz_score and deprecated count alias"""


class XStockDetailResponseDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    found: NotRequired[bool]
    buzz_score: NotRequired[float]
    mentions: NotRequired[int]
    sentiment_score: NotRequired[float]
    positive_count: NotRequired[int]
    negative_count: NotRequired[int]
    neutral_count: NotRequired[int]
    total_upvotes: NotRequired[int]
    unique_tweets: NotRequired[int]
    trend: NotRequired[TrendOrStr]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    period_days: NotRequired[int]
    daily_trend: NotRequired[list[XDailyTrendItemDict]]
    top_tweets: NotRequired[list[XTopTweetDict]]
    top_authors: NotRequired[list[XTopAuthorDict]]
