from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.http_validation_error import HttpValidationError
from ..models.rate_limit_error import RateLimitError

AnalyzeSentimentText1ErrorBody: TypeAlias = ErrorResponse | Any | HttpValidationError | RateLimitError | RawError


@dataclass(frozen=True, slots=True)
class _AnalyzeSentimentText1Error:
    def map(self, status_code: int, content: bytes) -> AnalyzeSentimentText1ErrorBody:
        match status_code:
            case 401:
                return decode_json[ErrorResponse](content)
            case 403 | 503:
                return decode_json[Any](content)
            case 422:
                return decode_json[HttpValidationError](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


analyze_sentiment_text1_error_mapper: Final[ErrorMapper[AnalyzeSentimentText1ErrorBody]] = _AnalyzeSentimentText1Error()
