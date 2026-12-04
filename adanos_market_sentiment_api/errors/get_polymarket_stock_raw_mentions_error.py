from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getpolymarketstockrawmentions_get_polymarket_stock_raw_mentions import (
    Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions,
)
from ..models.unsupported_asset_error import UnsupportedAssetError

GetPolymarketStockRawMentionsErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | UnsupportedAssetError
    | Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetPolymarketStockRawMentionsError:
    def map(self, status_code: int, content: bytes) -> GetPolymarketStockRawMentionsErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 404:
                return decode_json[UnsupportedAssetError](content)
            case 422:
                return decode_json[Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_polymarket_stock_raw_mentions_error_mapper: Final[
    ErrorMapper[GetPolymarketStockRawMentionsErrorBody]
] = _GetPolymarketStockRawMentionsError()
