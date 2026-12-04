from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrendXTrendingStock(str, Enum):
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days, not price movement."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


TrendXTrendingStockOrStr: TypeAlias = Annotated[TrendXTrendingStock | str, open_enum_validator(TrendXTrendingStock)]
