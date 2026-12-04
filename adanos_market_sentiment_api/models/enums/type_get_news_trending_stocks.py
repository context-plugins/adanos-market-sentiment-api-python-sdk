from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetNewsTrendingStocks(str, Enum):
    """Filter by asset type. Omit or use 'all' for all assets."""

    STOCK = "stock"
    ETF = "etf"
    ALL = "all"

    __str__ = str.__str__


TypeGetNewsTrendingStocksOrStr: TypeAlias = Annotated[
    TypeGetNewsTrendingStocks | str, open_enum_validator(TypeGetNewsTrendingStocks)
]
