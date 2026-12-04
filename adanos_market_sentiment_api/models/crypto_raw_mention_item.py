from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CryptoRawMentionItem(SdkBaseModel):
    """Raw Reddit crypto mention row for one symbol."""

    post_id: Optional[str] = UNSET
    """Reddit post identifier"""

    comment_id: Optional[str] = UNSET
    """Reddit comment identifier when the mention comes from a comment"""

    subreddit: Optional[str] = UNSET
    """Source subreddit"""

    author: Optional[str] = UNSET
    """Public Reddit author name, if scraped"""

    text_snippet: str
    """Stored mention snippet (truncated at ingestion time)"""

    created_utc: RFC3339DateTime
    """UTC timestamp of creation (ISO 8601)"""

    upvotes: int
    """Reddit score (upvotes) for this mention row"""

    sentiment_score: Optional[float] = UNSET
    """Sentiment score (-1 to +1)"""

    sentiment_label: Optional[str] = UNSET
    """Sentiment label (positive/negative/neutral)"""

    is_inherited: bool
    """Whether symbol context was inherited from the parent thread instead of directly mentioned"""


class CryptoRawMentionItemDict(TypedDict):
    post_id: NotRequired[str]
    comment_id: NotRequired[str]
    subreddit: NotRequired[str]
    author: NotRequired[str]
    text_snippet: str
    created_utc: RFC3339DateTime
    upvotes: int
    sentiment_score: NotRequired[float]
    sentiment_label: NotRequired[str]
    is_inherited: bool
