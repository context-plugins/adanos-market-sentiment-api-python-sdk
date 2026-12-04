from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class CryptoDailyTrendItem(SdkBaseModel):
    """Daily trend datapoint for a crypto symbol."""

    date: Date
    """Date in YYYY-MM-DD format"""

    mentions: int
    """Attributed mention count for the day, including inherited thread-context mentions"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for the day"""

    buzz_score: Optional[float] = UNSET
    """Buzz score for this date (0-100); null until the day is aggregated, while the activity fields are already
    filled"""

    bullish_pct: Optional[int] = UNSET
    """Bullish mention percentage for the day, calculated from positive sentiment-classified mentions"""

    bearish_pct: Optional[int] = UNSET
    """Bearish mention percentage for the day, calculated from negative sentiment-classified mentions"""


class CryptoDailyTrendItemDict(TypedDict):
    date: Date
    mentions: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
