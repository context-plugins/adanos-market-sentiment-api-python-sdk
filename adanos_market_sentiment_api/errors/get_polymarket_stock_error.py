from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getpolymarketstock_get_polymarket_stock import (
    Response422GetpolymarketstockGetPolymarketStock,
)
from ..models.unsupported_asset_error import UnsupportedAssetError

GetPolymarketStockErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | UnsupportedAssetError
    | Response422GetpolymarketstockGetPolymarketStock
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetPolymarketStockError:
    def map(self, status_code: int, content: bytes) -> GetPolymarketStockErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 404:
                return decode_json[UnsupportedAssetError](content)
            case 422:
                return decode_json[Response422GetpolymarketstockGetPolymarketStock](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_polymarket_stock_error_mapper: Final[ErrorMapper[GetPolymarketStockErrorBody]] = _GetPolymarketStockError()
