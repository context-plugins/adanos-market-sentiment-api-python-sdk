from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.rate_limit_error import RateLimitError

GetPolymarketStatsErrorBody: TypeAlias = ErrorResponse | RateLimitError | RawError


@dataclass(frozen=True, slots=True)
class _GetPolymarketStatsError:
    def map(self, status_code: int, content: bytes) -> GetPolymarketStatsErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_polymarket_stats_error_mapper: Final[ErrorMapper[GetPolymarketStatsErrorBody]] = _GetPolymarketStatsError()
