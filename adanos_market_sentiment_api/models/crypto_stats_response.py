from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CryptoStatsResponse(SdkBaseModel):
    """High-level crypto dataset statistics."""

    total_mentions: int
    """All-time number of stored Reddit Crypto mentions"""

    unique_tokens: int
    mentions_today: int = 0
    unique_tokens_today: int = 0
    supported_tokens: int


class CryptoStatsResponseDict(TypedDict):
    total_mentions: int
    unique_tokens: int
    mentions_today: NotRequired[int]
    unique_tokens_today: NotRequired[int]
    supported_tokens: int
