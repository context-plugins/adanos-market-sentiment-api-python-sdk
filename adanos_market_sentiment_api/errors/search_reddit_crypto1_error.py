from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_searchredditcrypto_search_reddit_crypto import (
    Response422SearchredditcryptoSearchRedditCrypto,
)

SearchRedditCrypto1ErrorBody: TypeAlias = (
    ErrorResponse | Response422SearchredditcryptoSearchRedditCrypto | RateLimitError | RawError
)


@dataclass(frozen=True, slots=True)
class _SearchRedditCrypto1Error:
    def map(self, status_code: int, content: bytes) -> SearchRedditCrypto1ErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 422:
                return decode_json[Response422SearchredditcryptoSearchRedditCrypto](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


search_reddit_crypto1_error_mapper: Final[ErrorMapper[SearchRedditCrypto1ErrorBody]] = _SearchRedditCrypto1Error()
