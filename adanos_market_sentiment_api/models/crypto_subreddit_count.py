from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CryptoSubredditCount(SdkBaseModel):
    """Subreddit contributor metrics for a crypto detail response."""

    subreddit: str
    """Subreddit name"""

    mentions: int
    """Attributed mentions in this subreddit"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for this subreddit in the selected period"""

    buzz_score: Optional[float] = UNSET
    """Contributor-level buzz score for this subreddit in the selected period"""

    count: int
    """Deprecated alias for mentions. Use mentions instead."""


class CryptoSubredditCountDict(TypedDict):
    subreddit: str
    mentions: int
    sentiment_score: NotRequired[float]
    buzz_score: NotRequired[float]
    count: int
