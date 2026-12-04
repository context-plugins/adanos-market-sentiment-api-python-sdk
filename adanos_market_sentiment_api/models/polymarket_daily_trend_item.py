from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolymarketDailyTrendItem(SdkBaseModel):
    """Daily trend item for stock detail endpoint."""

    date: str
    """Date in YYYY-MM-DD format"""

    trade_count: int
    """Trade count on this date"""

    sentiment_score: Optional[float] = UNSET
    """Outcome-aware implied sentiment on this date; can come from orderbook evidence or legacy traded price evidence,
    null when no sentiment evidence exists"""

    buzz_score: Optional[float] = UNSET
    """Buzz score on this date; null when neither a daily aggregate nor a live fallback could be computed for this
    date"""

    bullish_pct: Optional[int] = UNSET
    """Outcome-aware bullish market-direction percentage for this date"""

    bearish_pct: Optional[int] = UNSET
    """Outcome-aware bearish market-direction percentage for this date"""


class PolymarketDailyTrendItemDict(TypedDict):
    date: str
    trade_count: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
