from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SentimentPhraseMatch(SdkBaseModel):
    """Whitelisted directional finance phrase metadata."""

    phrase: str
    """Matched finance phrase"""

    score: float
    """Internal phrase sentiment score"""


class SentimentPhraseMatchDict(TypedDict):
    phrase: str
    score: float
