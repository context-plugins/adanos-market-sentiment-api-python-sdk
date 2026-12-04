from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NewsSourceCount(SdkBaseModel):
    """News source contributor metrics for a stock detail response."""

    source: str
    """News source identifier"""

    mentions: int
    """Mentions from this source"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for this source in the selected period"""

    buzz_score: Optional[float] = UNSET
    """Contributor-level buzz score for this source in the selected period"""

    count: int
    """Deprecated alias for mentions. Use mentions instead."""


class NewsSourceCountDict(TypedDict):
    source: str
    mentions: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    count: int
