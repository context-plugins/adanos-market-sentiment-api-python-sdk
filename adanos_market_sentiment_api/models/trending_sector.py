from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.trend_variant_hzabpc import TrendVariantHzabpcOrStr


class TrendingSector(SdkBaseModel):
    """Trending sector with aggregated buzz metrics from Reddit."""

    buzz_score: float
    """Aggregated Buzz Score (0-100)"""

    trend: TrendVariantHzabpcOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Total attributed mentions, including inherited thread-context mentions"""

    unique_tickers: int
    """Number of unique tickers mentioned"""

    subreddit_count: int
    """Number of subreddits with mentions"""

    sentiment_score: float
    """Weighted average sentiment (-1 bearish to +1 bullish)"""

    bullish_pct: int
    """Percentage of sentiment-labeled mentions that are bullish"""

    bearish_pct: int
    """Percentage of sentiment-labeled mentions that are bearish"""

    total_upvotes: int
    """Total upvotes across attributed mentions"""

    trend_history: list[float]
    """Daily dimension buzz scores (oldest to newest). Length follows the resolved period, with a minimum of 7 values.
    Every slot describes only its UTC calendar day. The live final value describes today so far and can differ from
    period buzz_score. Closed historical windows end at ``to``."""

    top_tickers: list[str]
    """Top 5 tickers by mentions"""

    sector: str
    """Industry sector name"""


class TrendingSectorDict(TypedDict):
    buzz_score: float
    trend: TrendVariantHzabpcOrStr
    mentions: int
    unique_tickers: int
    subreddit_count: int
    sentiment_score: float
    bullish_pct: int
    bearish_pct: int
    total_upvotes: int
    trend_history: list[float]
    top_tickers: list[str]
    sector: str
