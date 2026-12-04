from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NewsTopMention(SdkBaseModel):
    """Top mention item from news."""

    text_snippet: str
    """Excerpt from the mention"""

    sentiment_score: float
    """Sentiment score (-1 to +1)"""

    sentiment_label: str
    """Sentiment label (positive/negative/neutral)"""

    source: str
    """Source publication identifier"""

    created_utc: str
    """ISO timestamp of creation"""


class NewsTopMentionDict(TypedDict):
    text_snippet: str
    sentiment_score: float
    sentiment_label: str
    source: str
    created_utc: str
