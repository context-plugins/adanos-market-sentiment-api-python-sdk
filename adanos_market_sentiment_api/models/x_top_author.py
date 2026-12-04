from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class XTopAuthor(SdkBaseModel):
    """X author contributor metrics for a stock detail response."""

    author: str
    """Public X/Twitter username"""

    mentions: int
    """Tweet mentions by this author in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for this author's mentions in the selected period"""

    buzz_score: Optional[float] = UNSET
    """Contributor-level buzz score for this author in the selected period"""

    count: int
    """Deprecated alias for mentions. Use mentions instead."""


class XTopAuthorDict(TypedDict):
    author: str
    mentions: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    count: int
