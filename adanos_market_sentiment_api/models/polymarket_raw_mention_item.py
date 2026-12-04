from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.market_status import MarketStatusOrStr
from .enums.sentiment_label_adanos_market_sentiment_api_documentation_polymarket_stocks import (
    SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocksOrStr,
)


class PolymarketRawMentionItem(SdkBaseModel):
    """Raw Polymarket market snapshot row for one stock ticker."""

    condition_id: str
    """Polymarket condition ID"""

    event_id: str
    """Polymarket event ID"""

    market_slug: Optional[str] = UNSET
    """Polymarket market slug"""

    question: str
    """Market question/title"""

    market_type: str
    """Derived market type (``up_down``, ``close_above``, ``hit_target``, ``earnings`` or ``other``)"""

    strike_price: Optional[float] = UNSET
    """Extracted strike price when available"""

    yes_price: Optional[float] = UNSET
    """YES price from this snapshot"""

    no_price: Optional[float] = UNSET
    """NO price from this snapshot"""

    reference_price: Optional[float] = UNSET
    """Stock reference price attached during scrape when needed for range-ladder classification"""

    reference_price_timestamp: Optional[RFC3339DateTime] = UNSET
    """Timestamp for ``reference_price`` when available"""

    liquidity: float
    """Market liquidity in USD at snapshot time"""

    volume_24h: float
    """Rolling 24h market volume in USD at snapshot time"""

    trade_count: int
    """UTC-day trade count observed for this market snapshot"""

    buy_trades: int
    """UTC-day Polymarket BUY trades for this snapshot; activity counter, not bullishness"""

    sell_trades: int
    """UTC-day Polymarket SELL trades for this snapshot; activity counter, not bearishness"""

    unique_traders: int
    """UTC-day observed participant/proxy-wallet counter for this market snapshot"""

    sentiment_score: Optional[float] = UNSET
    """Outcome-aware market price sentiment for this snapshot; prefers orderbook midpoint when available, falls back to
    YES/NO price and is null when direction or evidence is unavailable"""

    sentiment_label: Optional[SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocksOrStr] = UNSET
    """Classification derived from ``sentiment_score``: positive=bullish, negative=bearish, neutral=flat; null when
    ``sentiment_score`` is null"""

    end_date: Optional[RFC3339DateTime] = UNSET
    """Market end timestamp when available. Unlike summary ``top_mentions``, raw rows preserve the full timestamp from
    the stored snapshot."""

    active: bool
    """Whether the market is currently open; false for closed or ended markets"""

    market_status: MarketStatusOrStr
    """Compact current market status derived from active, closed, accepting_orders and end_date"""

    fetched_at: RFC3339DateTime
    """Snapshot fetch timestamp"""


class PolymarketRawMentionItemDict(TypedDict):
    condition_id: str
    event_id: str
    market_slug: NotRequired[str]
    question: str
    market_type: str
    strike_price: NotRequired[float]
    yes_price: NotRequired[float]
    no_price: NotRequired[float]
    reference_price: NotRequired[float]
    reference_price_timestamp: NotRequired[RFC3339DateTime]
    liquidity: float
    volume_24h: float
    trade_count: int
    buy_trades: int
    sell_trades: int
    unique_traders: int
    sentiment_score: NotRequired[float]
    sentiment_label: NotRequired[SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocksOrStr]
    end_date: NotRequired[RFC3339DateTime]
    active: bool
    market_status: MarketStatusOrStr
    fetched_at: RFC3339DateTime
