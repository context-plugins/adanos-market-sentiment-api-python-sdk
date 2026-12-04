from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class XCompareStockItem(SdkBaseModel):
    """Individual stock in X/Twitter comparison."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name"""

    buzz_score: float
    """Aggregated Buzz Score (0-100) from X mentions"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days, not price movement. Null when no qualifying
    X data exists."""

    mentions: int
    """Total tweet mentions"""

    unique_tweets: int
    """Number of unique tweets mentioning this ticker (distinct tweet_id)"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score from tweet analysis (-1 to +1)"""

    bullish_pct: Optional[int] = UNSET
    """Percentage of bullish tweet mentions"""

    bearish_pct: Optional[int] = UNSET
    """Percentage of bearish tweet mentions"""

    total_upvotes: int
    """Total likes across all tweet mentions"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz history (oldest to newest). Length follows the resolved period, with a minimum of 7 values when data
    exists. Closed historical windows end at ``to``. Empty when no qualifying data exists."""


class XCompareStockItemDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    mentions: int
    unique_tweets: int
    sentiment_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    total_upvotes: int
    trend_history: NotRequired[list[float]]
