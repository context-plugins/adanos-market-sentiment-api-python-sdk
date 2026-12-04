from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.market_status_polymarket_top_mention import MarketStatusPolymarketTopMentionOrStr


class PolymarketTopMention(SdkBaseModel):
    """Top Polymarket market for a ticker with current open/closed state."""

    condition_id: str
    """Polymarket condition ID"""

    question: str
    """Market question/title"""

    market_type: str
    """Derived market type"""

    trade_count: Optional[int] = UNSET
    """UTC-day trade count from the selected in-period snapshot"""

    sentiment_score: float
    """Outcome-aware market price sentiment for the selected in-period snapshot; prefers orderbook midpoint when
    available, falls back to YES/NO price and returns neutral 0.0 when direction is unclassified"""

    buzz_score: Optional[float] = UNSET
    """Market-level activity buzz score for this selected in-period snapshot"""

    yes_price: Optional[float] = UNSET
    """YES price from the selected in-period snapshot; not necessarily live"""

    no_price: Optional[float] = UNSET
    """NO price from the selected in-period snapshot; not necessarily live"""

    liquidity: float
    """Selected in-period snapshot liquidity in USD; not necessarily live"""

    volume_24h: float
    """Selected in-period snapshot rolling 24h volume in USD; not necessarily live"""

    end_date: Optional[str] = UNSET
    """Market end date (ISO)"""

    active: bool
    """Whether the representative market state is open; snapshot-backed rows use current state, historical daily
    examples use stored representative state"""

    market_status: MarketStatusPolymarketTopMentionOrStr
    """Compact market status for this representative item; snapshot-backed rows use current state, historical daily
    examples use stored representative state"""


class PolymarketTopMentionDict(TypedDict):
    condition_id: str
    question: str
    market_type: str
    trade_count: NotRequired[int]
    sentiment_score: float
    buzz_score: NotRequired[float]
    yes_price: NotRequired[float]
    no_price: NotRequired[float]
    liquidity: float
    volume_24h: float
    end_date: NotRequired[str]
    active: bool
    market_status: MarketStatusPolymarketTopMentionOrStr
