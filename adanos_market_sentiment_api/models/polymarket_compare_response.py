from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .polymarket_compare_stock_item import PolymarketCompareStockItem, PolymarketCompareStockItemDict


class PolymarketCompareResponse(SdkBaseModel):
    """Response for compare endpoint."""

    period_days: int
    """Analysis period in days"""

    stocks: list[PolymarketCompareStockItem]
    """Stocks sorted by buzz_score descending"""


class PolymarketCompareResponseDict(TypedDict):
    period_days: int
    stocks: list[PolymarketCompareStockItemDict]
