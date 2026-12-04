from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .news_search_summary_news_search_result_item import (
    NewsSearchSummaryNewsSearchResultItem,
    NewsSearchSummaryNewsSearchResultItemDict,
)


class NewsSearchResultItem(SdkBaseModel):
    """Individual news search result item."""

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
    """Configured News graph matching terms, including terms with no mentions in the summary window; article acceptance
    also depends on worker safety and context checks"""

    summary: NewsSearchSummaryNewsSearchResultItem
    """Last-7-days news summary for this asset"""


class NewsSearchResultItemDict(TypedDict):
    ticker: str
    name: str
    type_: NotRequired[str]
    exchange: NotRequired[str]
    sector: NotRequired[str]
    country: NotRequired[str]
    aliases: NotRequired[list[str]]
    summary: NewsSearchSummaryNewsSearchResultItemDict
