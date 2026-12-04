from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stock_search_summary_search_result_item import (
    StockSearchSummarySearchResultItem,
    StockSearchSummarySearchResultItemDict,
)


class SearchResultItem(SdkBaseModel):
    """Individual search result item."""

    ticker: str
    """Stock ticker symbol"""

    name: str
    """Company name"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Asset type (Stock, ETF, etc.)"""

    exchange: Optional[str] = UNSET
    """Stock exchange (NYSE, NASDAQ, etc.)"""

    sector: Optional[str] = UNSET
    """Industry sector"""

    country: Optional[str] = UNSET
    """Country of headquarters"""

    aliases: Optional[list[str]] = UNSET
    """Alternative names/aliases"""

    summary: StockSearchSummarySearchResultItem
    """Last-7-days Reddit summary for this asset"""


class SearchResultItemDict(TypedDict):
    ticker: str
    name: str
    type_: NotRequired[str]
    exchange: NotRequired[str]
    sector: NotRequired[str]
    country: NotRequired[str]
    aliases: NotRequired[list[str]]
    summary: StockSearchSummarySearchResultItemDict
