from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .news_search_result_item import NewsSearchResultItem, NewsSearchResultItemDict


class NewsSearchResponse(SdkBaseModel):
    """Search response for news assets."""

    query: str
    """Original search query"""

    count: int
    """Total number of matching results before the limit is applied"""

    period_days: int
    """Fixed lookback window used for each summary block"""

    results: list[NewsSearchResultItem]
    """Top matching stocks capped by the requested limit"""


class NewsSearchResponseDict(TypedDict):
    query: str
    count: int
    period_days: int
    results: list[NewsSearchResultItemDict]
