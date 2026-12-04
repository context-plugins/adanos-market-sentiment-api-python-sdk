from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crypto_daily_trend_item import CryptoDailyTrendItem, CryptoDailyTrendItemDict
from .crypto_subreddit_count import CryptoSubredditCount, CryptoSubredditCountDict
from .crypto_top_mention import CryptoTopMention, CryptoTopMentionDict
from .enums.trend import TrendOrStr


class CryptoTokenSentiment(SdkBaseModel):
    """Detailed Reddit sentiment for a single crypto symbol."""

    symbol: str
    """Token symbol"""

    name: Optional[str] = UNSET
    """Token name"""

    found: bool
    """Legacy v1 data-availability flag. ``true`` means this service has qualifying data for this asset/window.
    ``false`` means the asset is supported, but this service has no qualifying data for the requested window. Planned
    for removal in v2."""

    buzz_score: Optional[float] = UNSET
    """Buzz score"""

    mentions: Optional[int] = UNSET
    """Attributed mentions in the selected period, including inherited thread-context mentions"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment"""

    positive_count: Optional[int] = UNSET
    """Deprecated. Prefer bullish_pct with mentions for public analysis; retained for v1 compatibility."""

    negative_count: Optional[int] = UNSET
    """Deprecated. Prefer bearish_pct with mentions for public analysis; retained for v1 compatibility."""

    neutral_count: Optional[int] = UNSET
    """Deprecated. Prefer bullish_pct, bearish_pct and mentions for public analysis; retained for v1 compatibility."""

    total_upvotes: Optional[int] = UNSET
    """Net upvotes (Reddit score) across attributed mentions; negative when downvotes prevail"""

    unique_posts: Optional[int] = UNSET
    """Distinct post count"""

    subreddit_count: Optional[int] = UNSET
    """Distinct subreddit count"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    bullish_pct: Optional[int] = UNSET
    """Bullish mention percentage"""

    bearish_pct: Optional[int] = UNSET
    """Bearish mention percentage"""

    period_days: Optional[int] = UNSET
    """Analysis period in days"""

    top_subreddits: Optional[list[CryptoSubredditCount]] = UNSET
    """Top subreddits by mentions"""

    daily_trend: Optional[list[CryptoDailyTrendItem]] = UNSET
    """Daily attributed mention breakdown for the selected period, with sentiment and buzz_score"""

    top_mentions: Optional[list[CryptoTopMention]] = UNSET
    """Top explicit mentions from the selected period, ranked by engagement"""


class CryptoTokenSentimentDict(TypedDict):
    symbol: str
    name: NotRequired[str]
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
    top_subreddits: NotRequired[list[CryptoSubredditCountDict]]
    daily_trend: NotRequired[list[CryptoDailyTrendItemDict]]
    top_mentions: NotRequired[list[CryptoTopMentionDict]]
