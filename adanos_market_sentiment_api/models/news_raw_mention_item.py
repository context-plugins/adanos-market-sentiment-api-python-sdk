from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class NewsRawMentionItem(SdkBaseModel):
    """Raw news mention row for one stock ticker."""

    article_id: Optional[str] = UNSET
    """Article identifier when available"""

    source: str
    """Source publication identifier"""

    url: Optional[str] = UNSET
    """Article URL"""

    title: Optional[str] = UNSET
    """Article title"""

    summary: Optional[str] = UNSET
    """Article summary"""

    text_snippet: str
    """Stored article snippet (truncated at ingestion time)"""

    author: Optional[str] = UNSET
    """Public article author/byline when available"""

    created_utc: Optional[RFC3339DateTime] = UNSET
    """ISO timestamp of creation when available"""

    sentiment_score: Optional[float] = UNSET
    """Sentiment score (-1 to +1)"""

    sentiment_label: Optional[str] = UNSET
    """Sentiment label (positive/negative/neutral)"""


class NewsRawMentionItemDict(TypedDict):
    article_id: NotRequired[str]
    source: str
    url: NotRequired[str]
    title: NotRequired[str]
    summary: NotRequired[str]
    text_snippet: str
    author: NotRequired[str]
    created_utc: NotRequired[RFC3339DateTime]
    sentiment_score: NotRequired[float]
    sentiment_label: NotRequired[str]
