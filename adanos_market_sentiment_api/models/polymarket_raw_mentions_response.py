from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .polymarket_raw_mention_item import PolymarketRawMentionItem, PolymarketRawMentionItemDict


class PolymarketRawMentionsResponse(SdkBaseModel):
    """Paginated raw Polymarket snapshot rows for a single stock ticker."""

    ticker: str
    """Instrument Graph key: the company key for a stock (AAPL, BNY), the product key for an ETF (EWG)"""

    period_days: int
    """Lookback window used for the query"""

    count: int
    """Total number of matching raw rows before limit and offset are applied; only the requested page is returned"""

    results: list[PolymarketRawMentionItem]
    """Raw market snapshot rows ordered by newest first"""


class PolymarketRawMentionsResponseDict(TypedDict):
    ticker: str
    period_days: int
    count: int
    results: list[PolymarketRawMentionItemDict]
