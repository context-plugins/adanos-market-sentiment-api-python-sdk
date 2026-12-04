from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_x_trending_stock import TrendXTrendingStockOrStr


class XTrendingStock(SdkBaseModel):
    """Trending stock on X/Twitter, in the same format as the Reddit API.

    Metrics come from tweets and replies that mention the ticker. Author diversity rewards discussion spread across many
    accounts."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name"""

    buzz_score: float
    """Buzz score from tweet activity. Components: mentions (20), sentiment (20), quality (10), author diversity (14)
    and trend (-10 to +20). Asymptotic scaling caps at 100."""

    trend: TrendXTrendingStockOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days, not price movement."""

    mentions: int
    """Number of tweets mentioning the ticker"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score from tweet analysis (-1 to +1)"""

    bullish_pct: Optional[int] = UNSET
    """Percentage of bullish tweet mentions"""

    bearish_pct: Optional[int] = UNSET
    """Percentage of bearish tweet mentions"""

    total_upvotes: Optional[int] = UNSET
    """Total likes across all tweet mentions"""

    unique_tweets: Optional[int] = UNSET
    """Number of unique tweets mentioning this ticker (distinct tweet_id)"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz scores (oldest→newest). Length follows the resolved period, with a minimum of 7 values. For live
    windows, the final value is the current live buzz_score; closed historical windows end at ``to``."""


class XTrendingStockDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: TrendXTrendingStockOrStr
    mentions: int
    sentiment_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    total_upvotes: NotRequired[int]
    unique_tweets: NotRequired[int]
    trend_history: NotRequired[list[float]]
