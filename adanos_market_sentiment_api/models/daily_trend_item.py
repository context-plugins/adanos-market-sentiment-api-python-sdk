from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class DailyTrendItem(SdkBaseModel):
    """Daily trend data point."""

    date: Date
    """Date in YYYY-MM-DD format"""

    mentions: int
    """Attributed mention count for this date, including inherited thread-context mentions"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for this date"""

    buzz_score: Optional[float] = UNSET
    """Buzz score for this date (0-100); null until the day is aggregated, while the activity fields are already
    filled"""

    bullish_pct: Optional[int] = UNSET
    """Bullish mention percentage for this date, calculated from positive sentiment-classified mentions"""

    bearish_pct: Optional[int] = UNSET
    """Bearish mention percentage for this date, calculated from negative sentiment-classified mentions"""


class DailyTrendItemDict(TypedDict):
    date: Date
    mentions: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
