from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class PolymarketSearchSummaryPolymarketSearchResultItem(SdkBaseModel):
    """Last-7-days Polymarket summary for this asset"""

    trade_count: int
    """Trade count in the last 7 UTC calendar days"""

    buzz_score: float
    """Buzz score over the last 7 UTC calendar days"""

    trend: Optional[TrendOrStr] = UNSET
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    sentiment_score: Optional[float] = UNSET
    """Orderbook-aware implied sentiment over the last 7 UTC calendar days"""


class PolymarketSearchSummaryPolymarketSearchResultItemDict(TypedDict):
    trade_count: int
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    sentiment_score: NotRequired[float]
