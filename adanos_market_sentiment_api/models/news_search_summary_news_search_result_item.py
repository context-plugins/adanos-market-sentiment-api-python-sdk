from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class NewsSearchSummaryNewsSearchResultItem(SdkBaseModel):
    """Last-7-days news summary for this asset"""

    mentions: int
    """News mentions in the last 7 UTC calendar days"""

    buzz_score: float
    """Buzz score over the last 7 UTC calendar days"""

    trend: Optional[TrendOrStr] = UNSET
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score over the last 7 UTC calendar days"""


class NewsSearchSummaryNewsSearchResultItemDict(TypedDict):
    mentions: int
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    sentiment_score: NotRequired[float]
