from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getxtrendingcountries_get_x_trending_countries import (
    Response422GetxtrendingcountriesGetXTrendingCountries,
)

GetXTrendingCountriesErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | Response422GetxtrendingcountriesGetXTrendingCountries
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetXTrendingCountriesError:
    def map(self, status_code: int, content: bytes) -> GetXTrendingCountriesErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422GetxtrendingcountriesGetXTrendingCountries](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_x_trending_countries_error_mapper: Final[
    ErrorMapper[GetXTrendingCountriesErrorBody]
] = _GetXTrendingCountriesError()
