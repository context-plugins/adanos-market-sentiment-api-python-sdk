from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class CryptoSearchSummaryCryptoSearchItem(SdkBaseModel):
    """Last-7-days Reddit summary for this asset"""

    mentions: int
    """Attributed mentions in the last 7 UTC calendar days, including inherited thread-context mentions"""

    buzz_score: float
    """Buzz score over the last 7 UTC calendar days"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score over the last 7 UTC calendar days"""


class CryptoSearchSummaryCryptoSearchItemDict(TypedDict):
    mentions: int
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    sentiment_score: NotRequired[float]
