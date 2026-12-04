from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .news_compare_stock_item import NewsCompareStockItem, NewsCompareStockItemDict


class NewsCompareResponse(SdkBaseModel):
    """Comparison of multiple stocks in news."""

    period_days: int
    """Analysis period in days"""

    stocks: list[NewsCompareStockItem]
    """Stocks sorted by buzz_score descending"""


class NewsCompareResponseDict(TypedDict):
    period_days: int
    stocks: list[NewsCompareStockItemDict]
