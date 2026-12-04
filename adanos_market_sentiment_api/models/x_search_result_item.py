from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x_search_summary_x_search_result_item import XSearchSummaryXSearchResultItem, XSearchSummaryXSearchResultItemDict


class XSearchResultItem(SdkBaseModel):
    """Individual X/Twitter search result item."""

    ticker: str
    """Stock ticker symbol"""

    name: str
    """Company name"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Asset type (Stock, ETF, etc.)"""

    exchange: Optional[str] = UNSET
    """Stock exchange"""

    sector: Optional[str] = UNSET
    """Industry sector"""

    country: Optional[str] = UNSET
    """Country of headquarters"""

    aliases: Optional[list[str]] = UNSET
    """Alternative names/aliases"""

    summary: XSearchSummaryXSearchResultItem
    """Last-7-days X summary for this asset"""


class XSearchResultItemDict(TypedDict):
    ticker: str
    name: str
    type_: NotRequired[str]
    exchange: NotRequired[str]
    sector: NotRequired[str]
    country: NotRequired[str]
    aliases: NotRequired[list[str]]
    summary: XSearchSummaryXSearchResultItemDict
