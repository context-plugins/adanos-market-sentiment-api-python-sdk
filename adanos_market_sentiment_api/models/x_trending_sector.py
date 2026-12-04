from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_variant_oqwhuq import TrendVariantOqwhuqOrStr


class XTrendingSector(SdkBaseModel):
    """Trending sector with aggregated buzz metrics from X/Twitter."""

    buzz_score: float
    """Aggregated Buzz Score (0-100) from X mentions"""

    trend: TrendVariantOqwhuqOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Total tweet mentions"""

    unique_tickers: int
    """Number of unique tickers mentioned"""

    unique_authors: int
    """Exact distinct author breadth across the selected UTC period"""

    sentiment_score: Optional[float] = UNSET
    """Weighted average sentiment (-1 bearish to +1 bullish)"""

    bullish_pct: Optional[int] = UNSET
    """Percentage of bullish mentions"""

    bearish_pct: Optional[int] = UNSET
    """Percentage of bearish mentions"""

    total_upvotes: Optional[int] = UNSET
    """Total likes across all mentions"""

    trend_history: list[float]
    """Daily dimension buzz scores (oldest to newest). Length follows the resolved period, with a minimum of 7 values.
    Every slot describes only its UTC calendar day. The live final value describes today so far and can differ from
    period buzz_score. Closed historical windows end at ``to``. Historical author breadth is rebuilt from daily
    author_distribution where available and may conservatively approximate exact cross-ticker author de-duplication."""

    top_tickers: list[str]
    """Top 5 tickers by mention count in this dimension"""

    sector: str
    """Industry sector name"""


class XTrendingSectorDict(TypedDict):
    buzz_score: float
    trend: TrendVariantOqwhuqOrStr
    mentions: int
    unique_tickers: int
    unique_authors: int
    sentiment_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    total_upvotes: NotRequired[int]
    trend_history: list[float]
    top_tickers: list[str]
    sector: str
