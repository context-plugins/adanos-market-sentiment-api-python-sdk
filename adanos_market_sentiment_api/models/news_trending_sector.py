from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.trend_variant_paybiv import TrendVariantPaybivOrStr


class NewsTrendingSector(SdkBaseModel):
    """Trending sector with aggregated buzz metrics from news."""

    buzz_score: float
    """Aggregated Buzz Score (0-100)"""

    trend: TrendVariantPaybivOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Total mentions"""

    unique_tickers: int
    """Number of unique tickers mentioned"""

    source_count: int
    """Number of distinct news sources with mentions"""

    sentiment_score: float
    """Weighted average sentiment (-1 bearish to +1 bullish)"""

    bullish_pct: int
    """Percentage of bullish mentions"""

    bearish_pct: int
    """Percentage of bearish mentions"""

    trend_history: list[float]
    """Daily dimension buzz scores (oldest to newest). Length follows the resolved period, with a minimum of 7 values.
    Every slot describes only its UTC calendar day. The live final value describes today so far and can differ from
    period buzz_score. Closed historical windows end at ``to``."""

    top_tickers: list[str]
    """Top 5 tickers by mentions"""

    sector: str
    """Industry sector name"""


class NewsTrendingSectorDict(TypedDict):
    buzz_score: float
    trend: TrendVariantPaybivOrStr
    mentions: int
    unique_tickers: int
    source_count: int
    sentiment_score: float
    bullish_pct: int
    bearish_pct: int
    trend_history: list[float]
    top_tickers: list[str]
    sector: str
