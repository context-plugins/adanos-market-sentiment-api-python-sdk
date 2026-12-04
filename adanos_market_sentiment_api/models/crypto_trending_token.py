from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_crypto_trending_token import TrendCryptoTrendingTokenOrStr


class CryptoTrendingToken(SdkBaseModel):
    """Trending crypto token summary."""

    symbol: str
    """Token symbol"""

    name: Optional[str] = UNSET
    """Token name"""

    buzz_score: float
    """Buzz score (0-100)"""

    trend: TrendCryptoTrendingTokenOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Attributed mention count, including inherited thread-context mentions"""

    unique_posts: int
    """Unique Reddit post count"""

    subreddit_count: int
    """Unique subreddit count"""

    sentiment_score: float
    """Average sentiment score"""

    bullish_pct: int
    """Bullish mention percentage"""

    bearish_pct: int
    """Bearish mention percentage"""

    total_upvotes: int
    """Net upvotes (Reddit score) across attributed mentions; negative when downvotes prevail"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz scores (oldest to newest). Length follows the resolved period, with a minimum of 7 values."""


class CryptoTrendingTokenDict(TypedDict):
    symbol: str
    name: NotRequired[str]
    buzz_score: float
    trend: TrendCryptoTrendingTokenOrStr
    mentions: int
    unique_posts: int
    subreddit_count: int
    sentiment_score: float
    bullish_pct: int
    bearish_pct: int
    total_upvotes: int
    trend_history: NotRequired[list[float]]
