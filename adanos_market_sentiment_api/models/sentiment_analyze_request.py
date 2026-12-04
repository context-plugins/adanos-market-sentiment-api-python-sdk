from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SentimentAnalyzeRequest(SdkBaseModel):
    """Direct text sentiment analysis request."""

    text: str
    """Financial or trading text to analyze."""


class SentimentAnalyzeRequestDict(TypedDict):
    text: str
