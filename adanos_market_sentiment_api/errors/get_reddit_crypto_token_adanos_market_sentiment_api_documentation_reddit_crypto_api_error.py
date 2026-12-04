from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getredditcryptotoken_get_reddit_crypto_token import (
    Response422GetredditcryptotokenGetRedditCryptoToken,
)
from ..models.unsupported_asset_error import UnsupportedAssetError

GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | UnsupportedAssetError
    | Response422GetredditcryptotokenGetRedditCryptoToken
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 404:
                return decode_json[UnsupportedAssetError](content)
            case 422:
                return decode_json[Response422GetredditcryptotokenGetRedditCryptoToken](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper: Final[
    ErrorMapper[GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]
] = _GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiError()
