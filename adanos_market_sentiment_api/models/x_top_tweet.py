from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class XTopTweet(SdkBaseModel):
    """Top tweet mention for a stock - highest engagement tweets."""

    text_snippet: str
    """Clean tweet paragraph around the detected ticker mention (truncated to 280 chars for this view)"""

    sentiment_score: Optional[float] = UNSET
    """Sentiment score (-1 to +1)"""

    sentiment_label: Optional[str] = UNSET
    """Sentiment label (positive/negative/neutral)"""

    likes: int
    """Number of likes"""

    retweets: int
    """Number of retweets"""

    views: Optional[int] = UNSET
    """Number of views"""

    author: Optional[str] = UNSET
    """Author username"""

    created_at: Optional[str] = UNSET
    """Tweet creation time (ISO 8601)"""


class XTopTweetDict(TypedDict):
    text_snippet: str
    sentiment_score: NotRequired[float]
    sentiment_label: NotRequired[str]
    likes: int
    retweets: int
    views: NotRequired[int]
    author: NotRequired[str]
    created_at: NotRequired[str]
