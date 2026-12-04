from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..invalid_search_parameters_error_detail import (
    InvalidSearchParametersErrorDetail,
    InvalidSearchParametersErrorDetailDict,
)

DetailAdanosMarketSentimentApiDocumentationNewsStocksApi: TypeAlias = Annotated[
    InvalidSearchParametersErrorDetail | str | Unknown, Field(union_mode="left_to_right")
]
"""Structured search-parameter error or normalized-query validation message"""

DetailAdanosMarketSentimentApiDocumentationNewsStocksApiDict: TypeAlias = InvalidSearchParametersErrorDetailDict | str
