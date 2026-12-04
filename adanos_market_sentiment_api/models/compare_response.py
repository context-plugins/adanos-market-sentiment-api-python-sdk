from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .compare_stock_item import CompareStockItem, CompareStockItemDict


class CompareResponse(SdkBaseModel):
    """Comparison of multiple stocks."""

    period_days: int
    """Analysis period in days"""

    stocks: list[CompareStockItem]
    """Stocks sorted by buzz_score descending"""


class CompareResponseDict(TypedDict):
    period_days: int
    stocks: list[CompareStockItemDict]
