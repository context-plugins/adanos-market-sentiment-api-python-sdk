from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trend import TrendOrStr
from .polymarket_daily_trend_item import PolymarketDailyTrendItem, PolymarketDailyTrendItemDict
from .polymarket_ticker_pulse import PolymarketTickerPulse, PolymarketTickerPulseDict
from .polymarket_top_mention import PolymarketTopMention, PolymarketTopMentionDict


class PolymarketStockDetailResponse(SdkBaseModel):
    """Detailed Polymarket data for a single stock."""

    ticker: str
    """Instrument Graph key: the company key for a stock (AAPL, BNY), the product key for an ETF (EWG)"""

    company_name: Optional[str] = UNSET
    """Instrument Graph company name; the product name for an ETF"""

    found: bool
    """Legacy v1 data-availability flag. ``true`` means this service has qualifying data for this asset/window.
    ``false`` means the asset is supported, but this service has no qualifying data for the requested window. Planned
    for removal in v2."""

    buzz_score: Optional[float] = UNSET
    """Buzz score (0-100)"""

    trend: Optional[TrendOrStr] = UNSET
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    period_days: Optional[int] = UNSET
    """Analysis period in days"""

    trade_count: Optional[int] = UNSET
    """Trade count in period"""

    market_count: Optional[int] = UNSET
    """Distinct markets that existed for ticker within the selected UTC window, counted by market-catalog lifetime
    overlap"""

    current_market_count: Optional[int] = UNSET
    """Number of currently open markets in the latest UTC-day snapshot for ticker; use this for live-only market
    breadth"""

    unique_traders: Optional[int] = UNSET
    """Exact distinct union of observed proxy and explicit maker wallet hashes for the delivered scope and UTC window;
    null when retained wallet-level trades do not fully cover the window; not a complete market-wide participant
    census"""

    sentiment_score: Optional[float] = UNSET
    """Orderbook-aware implied sentiment; null when no directional sentiment evidence exists in the selected period"""

    positive_count: Optional[int] = UNSET
    """Deprecated. Outcome-aware bullish market count retained for v1 compatibility; prefer bullish_pct with trade_count
    and market_count for public analysis."""

    negative_count: Optional[int] = UNSET
    """Deprecated. Outcome-aware bearish market count retained for v1 compatibility; prefer bearish_pct with trade_count
    and market_count for public analysis."""

    neutral_count: Optional[int] = UNSET
    """Deprecated. Outcome-aware neutral/unclassified market count retained for v1 compatibility; prefer bullish_pct,
    bearish_pct, trade_count and market_count for public analysis."""

    bullish_pct: Optional[int] = UNSET
    """Outcome-aware bullish market percentage"""

    bearish_pct: Optional[int] = UNSET
    """Outcome-aware bearish market percentage"""

    total_liquidity: Optional[float] = UNSET
    """Windowed aggregated liquidity signal in USD over the selected period; not a current snapshot"""

    daily_trend: Optional[list[PolymarketDailyTrendItem]] = UNSET
    """Daily activity breakdown for the selected period"""

    top_mentions: Optional[list[PolymarketTopMention]] = UNSET
    """Top markets with an active/open snapshot during the retained snapshot portion of the selected UTC-day period for
    this ticker (including the current UTC day so far), capped at 10 and sorted as representative sentiment evidence:
    outcome-aware directional markets first, opposing signals kept visible when present, then trade count, with non-open
    markets de-prioritized and 24h volume and liquidity as tie-breakers. For windows longer than raw snapshot retention,
    ticker analytics still use daily aggregates, while this list is limited to retained market snapshots. Item prices
    and liquidity come from the selected in-period snapshot, not necessarily the current market state. ``active``
    indicates whether the market is currently open, so historical in-period evidence can now have a non-open current
    state. ``market_status`` gives the compact current state."""

    pulse: Optional[PolymarketTickerPulse] = UNSET
    """Compact current Polymarket interpretation built from locally stored latest snapshot evidence. Does not duplicate
    top-level aggregate fields; concrete market evidence remains in ``top_mentions``."""


class PolymarketStockDetailResponseDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    found: bool
    buzz_score: NotRequired[float]
    trend: NotRequired[TrendOrStr]
    period_days: NotRequired[int]
    trade_count: NotRequired[int]
    market_count: NotRequired[int]
    current_market_count: NotRequired[int]
    unique_traders: NotRequired[int]
    sentiment_score: NotRequired[float]
    positive_count: NotRequired[int]
    negative_count: NotRequired[int]
    neutral_count: NotRequired[int]
    bullish_pct: NotRequired[int]
    bearish_pct: NotRequired[int]
    total_liquidity: NotRequired[float]
    daily_trend: NotRequired[list[PolymarketDailyTrendItemDict]]
    top_mentions: NotRequired[list[PolymarketTopMentionDict]]
    pulse: NotRequired[PolymarketTickerPulseDict]
