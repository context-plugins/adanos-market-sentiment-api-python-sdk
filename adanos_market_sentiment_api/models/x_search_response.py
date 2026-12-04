from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .x_search_result_item import XSearchResultItem, XSearchResultItemDict


class XSearchResponse(SdkBaseModel):
    """Search response for X/Twitter stocks."""

    query: str
    """Original search query"""

    count: int
    """Total number of matching results before the limit is applied"""

    period_days: int
    """Fixed lookback window used for each summary block"""

    results: list[XSearchResultItem]
    """Top matching stocks capped by the requested limit"""


class XSearchResponseDict(TypedDict):
    query: str
    count: int
    period_days: int
    results: list[XSearchResultItemDict]
