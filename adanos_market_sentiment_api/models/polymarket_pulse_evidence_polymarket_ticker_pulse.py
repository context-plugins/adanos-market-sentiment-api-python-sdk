from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PolymarketPulseEvidencePolymarketTickerPulse(SdkBaseModel):
    """Compact non-duplicative quality summary for the pulse inputs"""

    directional_coverage: Optional[float] = UNSET
    """Share of current open snapshot markets with outcome-aware directional evidence"""

    traded_market_pct: Optional[float] = UNSET
    """Share of current open snapshot markets with trades in the latest UTC day"""

    zero_trade_market_pct: Optional[float] = UNSET
    """Share of current open snapshot markets without trades in the latest UTC day"""

    avg_spread: Optional[float] = UNSET
    """Average YES-token spread across current open snapshot markets with bid/ask spread evidence"""

    snapshot_at: Optional[RFC3339DateTime] = UNSET
    """Latest stored snapshot timestamp used by the pulse read model"""


class PolymarketPulseEvidencePolymarketTickerPulseDict(TypedDict):
    directional_coverage: NotRequired[float]
    traded_market_pct: NotRequired[float]
    zero_trade_market_pct: NotRequired[float]
    avg_spread: NotRequired[float]
    snapshot_at: NotRequired[RFC3339DateTime]
