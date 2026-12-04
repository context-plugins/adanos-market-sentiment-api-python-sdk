from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_variant_hzabpc import TrendVariantHzabpcOrStr


class TrendingStock(SdkBaseModel):
    """Trending stock with buzz metrics from Reddit."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name (null if unknown)"""

    buzz_score: float
    """Buzz Score (0-100). Asymptotic scaling above 50."""

    trend: TrendVariantHzabpcOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Total attributed mentions, including inherited thread-context mentions"""

    unique_posts: int
    """Number of unique posts"""

    subreddit_count: int
    """Number of subreddits with mentions"""

    sentiment_score: float
    """Average sentiment score (-1 bearish to +1 bullish)"""

    bullish_pct: int
    """Percentage of bullish mentions"""

    bearish_pct: int
    """Percentage of bearish mentions"""

    total_upvotes: int
    """Total upvotes across attributed mentions"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz scores (oldest→newest). Length follows the resolved period, with a minimum of 7 values. Values
    0-100."""


class TrendingStockDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: TrendVariantHzabpcOrStr
    mentions: int
    unique_posts: int
    subreddit_count: int
    sentiment_score: float
    bullish_pct: int
    bearish_pct: int
    total_upvotes: int
    trend_history: NotRequired[list[float]]
