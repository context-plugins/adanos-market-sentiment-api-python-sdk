from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..http_validation_error import HttpValidationError, HttpValidationErrorDict
from ..invalid_search_parameters_error import InvalidSearchParametersError, InvalidSearchParametersErrorDict

Response422SearchpolymarketstocksSearchPolymarketStocks: TypeAlias = Annotated[
    InvalidSearchParametersError | HttpValidationError | Unknown, Field(union_mode="left_to_right")
]

Response422SearchpolymarketstocksSearchPolymarketStocksDict: TypeAlias = (
    InvalidSearchParametersErrorDict | HttpValidationErrorDict
)
