from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TopMention(SdkBaseModel):
    """Top mention by upvotes."""

    text_snippet: str
    """Clean Reddit paragraph around the detected ticker mention (up to 500 chars)"""

    sentiment_score: float
    """Sentiment score (-1 to +1)"""

    sentiment_label: str
    """Sentiment label (positive/negative/neutral)"""

    upvotes: int
    """Number of upvotes"""

    subreddit: str
    """Source subreddit"""

    created_utc: RFC3339DateTime
    """UTC timestamp of creation (ISO 8601)"""


class TopMentionDict(TypedDict):
    text_snippet: str
    sentiment_score: float
    sentiment_label: str
    upvotes: int
    subreddit: str
    created_utc: RFC3339DateTime
