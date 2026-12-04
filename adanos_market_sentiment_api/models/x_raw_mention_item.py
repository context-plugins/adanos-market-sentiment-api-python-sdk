from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class XRawMentionItem(SdkBaseModel):
    """Raw tweet mention row for one stock ticker."""

    tweet_id: str
    """Tweet identifier"""

    author: Optional[str] = UNSET
    """Public X/Twitter username, if scraped"""

    text_snippet: str
    """Tweet text snippet"""

    created_utc: Optional[RFC3339DateTime] = UNSET
    """Tweet creation time in UTC (ISO 8601) when available"""

    likes: int
    """Number of likes"""

    retweets: int
    """Number of retweets"""

    views: Optional[int] = UNSET
    """Number of views"""

    is_reply: bool
    """Whether this row comes from a reply tweet"""

    parent_tweet_id: Optional[str] = UNSET
    """Parent tweet identifier for replies"""

    sentiment_score: Optional[float] = UNSET
    """Sentiment score (-1 to +1)"""

    sentiment_label: Optional[str] = UNSET
    """Sentiment label (positive/negative/neutral)"""


class XRawMentionItemDict(TypedDict):
    tweet_id: str
    author: NotRequired[str]
    text_snippet: str
    created_utc: NotRequired[RFC3339DateTime]
    likes: int
    retweets: int
    views: NotRequired[int]
    is_reply: bool
    parent_tweet_id: NotRequired[str]
    sentiment_score: NotRequired[float]
    sentiment_label: NotRequired[str]
