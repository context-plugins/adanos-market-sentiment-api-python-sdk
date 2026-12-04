from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .polymarket_search_result_item import PolymarketSearchResultItem, PolymarketSearchResultItemDict


class PolymarketSearchResponse(SdkBaseModel):
    """Search results for Polymarket stocks."""

    query: str
    """Original search query"""

    count: int
    """Total number of matching results before the limit is applied"""

    period_days: int
    """Fixed lookback window used for each summary block"""

    results: list[PolymarketSearchResultItem]
    """Top matching stocks capped by the requested limit"""


class PolymarketSearchResponseDict(TypedDict):
    query: str
    count: int
    period_days: int
    results: list[PolymarketSearchResultItemDict]
