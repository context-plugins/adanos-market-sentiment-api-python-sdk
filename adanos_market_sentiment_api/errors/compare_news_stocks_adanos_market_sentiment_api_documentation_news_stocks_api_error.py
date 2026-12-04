from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.compare_limit_error import CompareLimitError
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_comparenewsstocks_compare_news_stocks import (
    Response422ComparenewsstocksCompareNewsStocks,
)

CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody: TypeAlias = (
    CompareLimitError
    | ErrorResponse
    | HistoricalLimitError
    | Response422ComparenewsstocksCompareNewsStocks
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiError:
    def map(
        self, status_code: int, content: bytes
    ) -> CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody:
        match status_code:
            case 400:
                return decode_json[CompareLimitError](content)
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422ComparenewsstocksCompareNewsStocks](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper: Final[
    ErrorMapper[CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]
] = _CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiError()
