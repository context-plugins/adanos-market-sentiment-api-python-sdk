from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend_variant_rntajf import TrendVariantRntajfOrStr


class PolymarketTrendingCountry(SdkBaseModel):
    """Trending country on Polymarket."""

    buzz_score: float
    """Aggregated activity/flow buzz score using trades, volume, breadth, liquidity and participation"""

    trend: TrendVariantRntajfOrStr
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    trade_count: int
    """Total trade count in period"""

    market_count: int
    """Sum of ticker-level catalog lifetime-overlap market counts in the selected UTC window for this dimension; not a
    cross-ticker condition-id union"""

    current_market_count: int
    """Sum of ticker-level currently open markets in the latest UTC-day snapshot; use this for live-only market
    breadth"""

    unique_tickers: int
    """Unique tickers in dimension"""

    unique_traders: Optional[int] = UNSET
    """Exact distinct union of observed proxy and explicit maker wallet hashes for the dimension and UTC window; null
    when retained wallet-level trades do not fully cover the window"""

    sentiment_score: Optional[float] = UNSET
    """Weighted implied sentiment; null when no underlying trades exist in the selected period"""

    bullish_pct: int
    """Outcome-aware bullish market percentage"""

    bearish_pct: int
    """Outcome-aware bearish market percentage"""

    total_liquidity: float
    """Windowed aggregated liquidity signal in USD over the selected period; not a current snapshot"""

    trend_history: list[float]
    """Daily dimension buzz scores (oldest to newest). Length follows the resolved period, with a minimum of 7 values.
    Every slot describes only its UTC calendar day. The live final value describes today so far and can differ from
    period buzz_score. Closed historical windows end at ``to``."""

    top_tickers: list[str]
    """Top 5 tickers by trade_count"""

    country: str
    """Country name"""


class PolymarketTrendingCountryDict(TypedDict):
    buzz_score: float
    trend: TrendVariantRntajfOrStr
    trade_count: int
    market_count: int
    current_market_count: int
    unique_tickers: int
    unique_traders: NotRequired[int]
    sentiment_score: NotRequired[float]
    bullish_pct: int
    bearish_pct: int
    total_liquidity: float
    trend_history: list[float]
    top_tickers: list[str]
    country: str
