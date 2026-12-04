from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getredditcryptomarketsentiment_get_reddit_crypto_market_sentiment import (
    Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment,
)

GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper: Final[
    ErrorMapper[GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]
] = _GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiError()
