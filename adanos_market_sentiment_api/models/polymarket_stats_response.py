from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class PolymarketStatsResponse(SdkBaseModel):
    """Polymarket service statistics."""

    total_trades: int
    """Total Polymarket trade activity from daily aggregates"""

    total_markets: int
    """Distinct Polymarket condition_id count"""

    unique_tickers: int
    """Distinct tickers with Polymarket market rows in the database"""

    open_markets_current: int = 0
    """Currently open Polymarket markets where active=true, closed=false and end_date has not passed"""

    open_tickers_current: int = 0
    """Distinct tickers with at least one currently open Polymarket market"""

    traded_markets_today: int = 0
    """Distinct Polymarket condition_id values with UTC-day trade activity"""

    traded_tickers_today: int = 0
    """Distinct tickers with UTC-day Polymarket trade activity"""

    trades_today: int = 0
    """Polymarket trade activity during today's UTC date"""

    supported_tickers: int
    """Number of Instrument Graph keys Polymarket accepts (company keys and ETF product keys), as on News"""


class PolymarketStatsResponseDict(TypedDict):
    total_trades: int
    total_markets: int
    unique_tickers: int
    open_markets_current: NotRequired[int]
    open_tickers_current: NotRequired[int]
    traded_markets_today: NotRequired[int]
    traded_tickers_today: NotRequired[int]
    trades_today: NotRequired[int]
    supported_tickers: int
