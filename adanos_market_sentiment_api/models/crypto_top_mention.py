from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CryptoTopMention(SdkBaseModel):
    """Top Reddit mention ordered by engagement."""

    text_snippet: str
    """Mention text snippet"""

    sentiment_score: Optional[float] = UNSET
    """Sentiment score (-1 to +1)"""

    sentiment_label: Optional[str] = UNSET
    """Sentiment label"""

    upvotes: int
    """Upvote count"""

    subreddit: Optional[str] = UNSET
    """Source subreddit"""

    created_utc: RFC3339DateTime
    """UTC timestamp of creation (ISO 8601)"""


class CryptoTopMentionDict(TypedDict):
    text_snippet: str
    sentiment_score: NotRequired[float]
    sentiment_label: NotRequired[str]
    upvotes: int
    subreddit: NotRequired[str]
    created_utc: RFC3339DateTime
