from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class CryptoCompareTokenItem(SdkBaseModel):
    """Individual crypto token in a compare response."""

    symbol: str
    name: Optional[str] = UNSET
    buzz_score: float
    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Null when no
    qualifying data exists."""

    mentions: int
    """Attributed mentions in the selected period, including inherited thread-context mentions"""

    unique_posts: int
    """Unique Reddit post count"""

    subreddit_count: int
    """Unique subreddit count"""

    sentiment_score: Optional[float] = UNSET
    bullish_pct: Optional[int] = UNSET
    bearish_pct: Optional[int] = UNSET
    total_upvotes: int
    """Net upvotes (Reddit score) across attributed mentions; negative when downvotes prevail"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz scores (oldest to newest). Length follows the resolved period, with a minimum of 7 values when data
    exists. Empty when no qualifying data exists."""


class CryptoCompareTokenItemDict(TypedDict):
    symbol: str
    name: NotRequired[str]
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
