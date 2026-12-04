from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.compare_limit_error import CompareLimitError
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_compareredditcryptotokens_compare_reddit_crypto_tokens import (
    Response422CompareredditcryptotokensCompareRedditCryptoTokens,
)

CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody: TypeAlias = (
    CompareLimitError
    | ErrorResponse
    | HistoricalLimitError
    | Response422CompareredditcryptotokensCompareRedditCryptoTokens
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiError:
    def map(
        self, status_code: int, content: bytes
    ) -> CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody:
        match status_code:
            case 400:
                return decode_json[CompareLimitError](content)
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422CompareredditcryptotokensCompareRedditCryptoTokens](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper: Final[
    ErrorMapper[CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]
] = _CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiError()
