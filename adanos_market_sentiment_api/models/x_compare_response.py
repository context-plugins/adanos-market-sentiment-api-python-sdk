from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .x_compare_stock_item import XCompareStockItem, XCompareStockItemDict


class XCompareResponse(SdkBaseModel):
    """Comparison response for multiple X/Twitter stocks."""

    period_days: int
    """Analysis period in days"""

    stocks: list[XCompareStockItem]
    """Stocks sorted by buzz_score descending"""


class XCompareResponseDict(TypedDict):
    period_days: int
    stocks: list[XCompareStockItemDict]
