from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getnewsstockexplanation_get_news_stock_explanation import (
    Response422GetnewsstockexplanationGetNewsStockExplanation,
)

GetNewsStockExplanation1ErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | Response422GetnewsstockexplanationGetNewsStockExplanation
    | RateLimitError
    | Any
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetNewsStockExplanation1Error:
    def map(self, status_code: int, content: bytes) -> GetNewsStockExplanation1ErrorBody:
        match status_code:
            case 401 | 404 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 422:
                return decode_json[Response422GetnewsstockexplanationGetNewsStockExplanation](content)
            case 429:
                return decode_json[RateLimitError](content)
            case 503:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_news_stock_explanation1_error_mapper: Final[
    ErrorMapper[GetNewsStockExplanation1ErrorBody]
] = _GetNewsStockExplanation1Error()
