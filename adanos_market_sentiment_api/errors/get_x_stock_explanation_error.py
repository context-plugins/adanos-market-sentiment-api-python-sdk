from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getxstockexplanation_get_x_stock_explanation import (
    Response422GetxstockexplanationGetXStockExplanation,
)

GetXStockExplanationErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | Response422GetxstockexplanationGetXStockExplanation
    | RateLimitError
    | Any
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetXStockExplanationError:
    def map(self, status_code: int, content: bytes) -> GetXStockExplanationErrorBody:
        match status_code:
            case 401 | 404 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422GetxstockexplanationGetXStockExplanation](content)
            case 429:
                return decode_json[RateLimitError](content)
            case 503:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_x_stock_explanation_error_mapper: Final[ErrorMapper[GetXStockExplanationErrorBody]] = _GetXStockExplanationError()
