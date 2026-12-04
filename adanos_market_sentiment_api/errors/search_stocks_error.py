from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_searchstocks_search_stocks import Response422SearchstocksSearchStocks

SearchStocksErrorBody: TypeAlias = ErrorResponse | Response422SearchstocksSearchStocks | RateLimitError | RawError


@dataclass(frozen=True, slots=True)
class _SearchStocksError:
    def map(self, status_code: int, content: bytes) -> SearchStocksErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 422:
                return decode_json[Response422SearchstocksSearchStocks](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


search_stocks_error_mapper: Final[ErrorMapper[SearchStocksErrorBody]] = _SearchStocksError()
