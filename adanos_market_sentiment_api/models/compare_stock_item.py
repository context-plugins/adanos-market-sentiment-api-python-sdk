from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class CompareStockItem(SdkBaseModel):
    """Individual stock in comparison."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name"""

    buzz_score: float
    """Buzz Score (0-100). Asymptotic scaling above 50."""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Null when no
    qualifying Reddit data exists."""

    mentions: int
    """Total attributed mentions in period, including inherited thread-context mentions"""

    unique_posts: int
    """Number of unique posts in period"""

    subreddit_count: int
    """Number of subreddits with mentions in period"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment (-1 to +1, null if no mentions)"""

    bullish_pct: Optional[int] = UNSET
    """Percentage of bullish mentions"""

    bearish_pct: Optional[int] = UNSET
    """Percentage of bearish mentions"""

    total_upvotes: int
    """Total upvotes from attributed mentions"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz scores (oldest→newest). Length follows the resolved period, with a minimum of 7 values when data
    exists. Empty when no qualifying data exists."""


class CompareStockItemDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    mentions: int
    unique_posts: int
    subreddit_count: int
    sentiment_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    total_upvotes: int
    trend_history: NotRequired[list[float]]
