from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_variant_rntajf import TrendVariantRntajfOrStr


class PolymarketTrendingStock(SdkBaseModel):
    """Trending stock from Polymarket in Reddit/X-compatible shape."""

    ticker: str
    """Instrument Graph key: the company key for a stock (AAPL, BNY), the product key for an ETF (EWG)"""

    company_name: Optional[str] = UNSET
    """Instrument Graph company name; the product name for an ETF"""

    buzz_score: float
    """Polymarket activity/flow discovery score (0-100); not directional sentiment"""

    trend: TrendVariantRntajfOrStr
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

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
    """Orderbook-aware implied sentiment (-1 to +1); null when no directional sentiment evidence exists in the selected
    period"""

    bullish_pct: int
    """Outcome-aware bullish market percentage"""

    bearish_pct: int
    """Outcome-aware bearish market percentage"""

    total_liquidity: float
    """Windowed aggregated liquidity signal in USD over the selected period; not a current snapshot"""

    trend_history: Optional[list[float]] = UNSET
    """Recent buzz history (oldest→newest). Length follows the resolved period, with a minimum of 7 values. Closed
    historical windows end at ``to``."""


class PolymarketTrendingStockDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    buzz_score: float
    trend: TrendVariantRntajfOrStr
    trade_count: int
    market_count: int
    current_market_count: int
    unique_traders: NotRequired[int]
    sentiment_score: NotRequired[float]
    bullish_pct: int
    bearish_pct: int
    total_liquidity: float
    trend_history: NotRequired[list[float]]
