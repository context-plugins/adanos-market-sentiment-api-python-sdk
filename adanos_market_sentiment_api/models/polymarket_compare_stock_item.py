from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr


class PolymarketCompareStockItem(SdkBaseModel):
    """Single stock item for Polymarket compare endpoint."""

    ticker: str
    """Instrument Graph key: the company key for a stock (AAPL, BNY), the product key for an ETF (EWG)"""

    company_name: Optional[str] = UNSET
    """Instrument Graph company name; the product name for an ETF; null for a key that is not a Graph key"""

    buzz_score: float
    """Buzz score (0-100)"""

    trend: Optional[TrendOrStr] = UNSET
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Null when no
    qualifying activity exists."""

    trade_count: int
    """Trade count in selected period"""

    market_count: int
    """Distinct markets that existed for ticker within the selected UTC window, counted by market-catalog lifetime
    overlap"""

    current_market_count: int
    """Number of currently open markets in the latest UTC-day snapshot for ticker; use this for live-only market
    breadth"""

    unique_traders: Optional[int] = UNSET
    """Exact distinct union of observed proxy and explicit maker wallet hashes for the delivered scope and UTC window;
    null when retained wallet-level trades do not fully cover the window; not a complete market-wide participant
    census"""

    sentiment_score: Optional[float] = UNSET
    """Orderbook-aware implied sentiment; null when no directional sentiment evidence exists in the selected period"""

    bullish_pct: Optional[int] = UNSET
    """Outcome-aware bullish market percentage"""

    bearish_pct: Optional[int] = UNSET
    """Outcome-aware bearish market percentage"""

    total_liquidity: float
    """Windowed aggregated liquidity signal in USD over the selected period; not a current snapshot"""

    trend_history: Optional[list[float]] = UNSET
    """Recent buzz history (oldest→newest). Length follows the resolved period, with a minimum of 7 values when data
    exists. Closed historical windows end at ``to``. Empty when no qualifying data exists."""


class PolymarketCompareStockItemDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: NotRequired[TrendOrStr]
    trade_count: int
    market_count: int
    current_market_count: int
    unique_traders: NotRequired[int]
    sentiment_score: NotRequired[float]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    total_liquidity: float
    trend_history: NotRequired[list[float]]
