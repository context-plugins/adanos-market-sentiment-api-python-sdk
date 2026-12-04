from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getxtrendingsectors_get_x_trending_sectors import (
    Response422GetxtrendingsectorsGetXTrendingSectors,
)

GetXTrendingSectorsErrorBody: TypeAlias = (
    ErrorResponse | HistoricalLimitError | Response422GetxtrendingsectorsGetXTrendingSectors | RateLimitError | RawError
)


@dataclass(frozen=True, slots=True)
class _GetXTrendingSectorsError:
    def map(self, status_code: int, content: bytes) -> GetXTrendingSectorsErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422GetxtrendingsectorsGetXTrendingSectors](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_x_trending_sectors_error_mapper: Final[ErrorMapper[GetXTrendingSectorsErrorBody]] = _GetXTrendingSectorsError()
