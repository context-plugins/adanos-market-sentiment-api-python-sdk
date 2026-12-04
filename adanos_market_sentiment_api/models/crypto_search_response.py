from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .crypto_search_item import CryptoSearchItem, CryptoSearchItemDict


class CryptoSearchResponse(SdkBaseModel):
    """Search response for crypto assets."""

    query: str
    """Original search query"""

    count: int
    """Total number of matching assets before the limit is applied"""

    period_days: int
    """Fixed lookback window used for each summary block"""

    results: list[CryptoSearchItem]
    """Top matching crypto assets capped by the requested limit"""


class CryptoSearchResponseDict(TypedDict):
    query: str
    count: int
    period_days: int
    results: list[CryptoSearchItemDict]
