from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .polymarket_search_summary_polymarket_search_result_item import (
    PolymarketSearchSummaryPolymarketSearchResultItem,
    PolymarketSearchSummaryPolymarketSearchResultItemDict,
)


class PolymarketSearchResultItem(SdkBaseModel):
    """Individual Polymarket search result item."""

    ticker: str
    """Instrument Graph key: the company key for a stock (AAPL, BNY), the product key for an ETF (EWG); the key every
    Polymarket endpoint accepts"""

    name: str
    """Instrument Graph company name; the product name for an ETF"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Instrument Graph asset type: Stock or ETF"""

    exchange: Optional[str] = UNSET
    """Exchange of the key's primary listing"""

    sector: Optional[str] = UNSET
    """Issuer sector; null for ETFs"""

    country: Optional[str] = UNSET
    """Issuer country, else the primary listing's country"""

    aliases: Optional[list[str]] = UNSET
    """Instrument Graph names and listing symbols the company is matched by"""

    summary: PolymarketSearchSummaryPolymarketSearchResultItem
    """Last-7-days Polymarket summary for this asset"""


class PolymarketSearchResultItemDict(TypedDict):
    ticker: str
    name: str
    type_: NotRequired[str]
    exchange: NotRequired[str]
    sector: NotRequired[str]
    country: NotRequired[str]
    aliases: NotRequired[list[str]]
    summary: PolymarketSearchSummaryPolymarketSearchResultItemDict
