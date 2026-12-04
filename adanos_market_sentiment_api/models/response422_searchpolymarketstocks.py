from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.detail_adanos_market_sentiment_api_documentation_news_stocks_api import (
    DetailAdanosMarketSentimentApiDocumentationNewsStocksApi,
    DetailAdanosMarketSentimentApiDocumentationNewsStocksApiDict,
)


class Response422Searchpolymarketstocks(SdkBaseModel):
    detail: Optional[DetailAdanosMarketSentimentApiDocumentationNewsStocksApi] = UNSET
    """Structured search-parameter error or normalized-query validation message"""


class Response422SearchpolymarketstocksDict(TypedDict):
    detail: NotRequired[DetailAdanosMarketSentimentApiDocumentationNewsStocksApiDict]
