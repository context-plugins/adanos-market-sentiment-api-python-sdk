from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.detail_adanos_market_sentiment_api_documentation_news_stocks_api import (
    DetailAdanosMarketSentimentApiDocumentationNewsStocksApi,
    DetailAdanosMarketSentimentApiDocumentationNewsStocksApiDict,
)


class InvalidSearchParametersError(SdkBaseModel):
    """Error response for invalid search query parameters."""

    detail: DetailAdanosMarketSentimentApiDocumentationNewsStocksApi
    """Structured search-parameter error or normalized-query validation message"""


class InvalidSearchParametersErrorDict(TypedDict):
    detail: DetailAdanosMarketSentimentApiDocumentationNewsStocksApiDict
