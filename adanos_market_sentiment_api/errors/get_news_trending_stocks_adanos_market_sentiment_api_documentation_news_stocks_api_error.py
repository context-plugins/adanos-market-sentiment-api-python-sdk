from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getnewstrendingstocks_get_news_trending_stocks import (
    Response422GetnewstrendingstocksGetNewsTrendingStocks,
)

GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | Any
    | Response422GetnewstrendingstocksGetNewsTrendingStocks
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 404:
                return decode_json[Any](content)
            case 422:
                return decode_json[Response422GetnewstrendingstocksGetNewsTrendingStocks](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper: Final[
    ErrorMapper[GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]
] = _GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiError()
