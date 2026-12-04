from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.compare_limit_error import CompareLimitError
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_comparexstocks_compare_x_stocks import Response422ComparexstocksCompareXStocks

CompareXStocksErrorBody: TypeAlias = (
    CompareLimitError
    | ErrorResponse
    | HistoricalLimitError
    | Response422ComparexstocksCompareXStocks
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CompareXStocksError:
    def map(self, status_code: int, content: bytes) -> CompareXStocksErrorBody:
        match status_code:
            case 400:
                return decode_json[CompareLimitError](content)
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422ComparexstocksCompareXStocks](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


compare_x_stocks_error_mapper: Final[ErrorMapper[CompareXStocksErrorBody]] = _CompareXStocksError()
