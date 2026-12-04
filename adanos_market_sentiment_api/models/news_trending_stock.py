from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_variant_paybiv import TrendVariantPaybivOrStr


class NewsTrendingStock(SdkBaseModel):
    """Trending stock with buzz metrics from news sources."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company or fund name from resolved instrument metadata or the Legacy reference (null if unavailable)"""

    buzz_score: float
    """Buzz Score (0-100). Asymptotic scaling above 50."""

    trend: TrendVariantPaybivOrStr
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    mentions: int
    """Total number of mentions"""

    source_count: int
    """Number of distinct news sources with mentions"""

    sentiment_score: float
    """Average sentiment score (-1 bearish to +1 bullish)"""

    bullish_pct: int
    """Percentage of bullish mentions"""

    bearish_pct: int
    """Percentage of bearish mentions"""

    trend_history: Optional[list[float]] = UNSET
    """Daily buzz scores (oldest→newest). Length follows the resolved period, with a minimum of 7 values. Values
    0-100."""


class NewsTrendingStockDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: TrendVariantPaybivOrStr
    mentions: int
    source_count: int
    sentiment_score: float
    bullish_pct: int
    bearish_pct: int
    trend_history: NotRequired[list[float]]
