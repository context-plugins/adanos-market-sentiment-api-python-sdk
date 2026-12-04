from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class XDailyTrendItem(SdkBaseModel):
    """Daily trend data point for X/Twitter."""

    date: str
    """Date in YYYY-MM-DD format"""

    mentions: int
    """Number of tweet mentions on this date"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for the day"""

    buzz_score: Optional[float] = UNSET
    """Buzz score for this date (0-100); null until the day is aggregated, while the activity fields are already
    filled"""

    bullish_pct: Optional[int] = UNSET
    """Bullish tweet percentage for this date, calculated from positive sentiment-classified tweets"""

    bearish_pct: Optional[int] = UNSET
    """Bearish tweet percentage for this date, calculated from negative sentiment-classified tweets"""


class XDailyTrendItemDict(TypedDict):
    date: str
    mentions: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
