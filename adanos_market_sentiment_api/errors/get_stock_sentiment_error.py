from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getstocksentiment_get_stock_sentiment import (
    Response422GetstocksentimentGetStockSentiment,
)
from ..models.unsupported_asset_error import UnsupportedAssetError

GetStockSentimentErrorBody: TypeAlias = (
    ErrorResponse
    | HistoricalLimitError
    | UnsupportedAssetError
    | Response422GetstocksentimentGetStockSentiment
    | RateLimitError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetStockSentimentError:
    def map(self, status_code: int, content: bytes) -> GetStockSentimentErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 404:
                return decode_json[UnsupportedAssetError](content)
            case 422:
                return decode_json[Response422GetstocksentimentGetStockSentiment](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_stock_sentiment_error_mapper: Final[ErrorMapper[GetStockSentimentErrorBody]] = _GetStockSentimentError()
