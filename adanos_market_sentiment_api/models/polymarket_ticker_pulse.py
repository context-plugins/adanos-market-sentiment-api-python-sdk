from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mood import MoodOrStr
from .polymarket_pulse_evidence_polymarket_ticker_pulse import (
    PolymarketPulseEvidencePolymarketTickerPulse,
    PolymarketPulseEvidencePolymarketTickerPulseDict,
)


class PolymarketTickerPulse(SdkBaseModel):
    """Compact interpretation layer for current ticker-level Polymarket data."""

    mood: MoodOrStr
    """Current compact Polymarket interpretation for this ticker"""

    confidence: float
    """Interpretation confidence capped by coverage, trade breadth, spread, liquidity and recency"""

    thin_data: bool
    """True when current evidence is insufficient for a strong directional interpretation"""

    why: list[str]
    """Stable machine-readable reason codes explaining the pulse interpretation"""

    warnings: Optional[list[str]] = UNSET
    """Stable machine-readable data quality, freshness and tradability warnings"""

    evidence: PolymarketPulseEvidencePolymarketTickerPulse
    """Compact non-duplicative quality summary for the pulse inputs"""


class PolymarketTickerPulseDict(TypedDict):
    mood: MoodOrStr
    confidence: float
    thin_data: bool
    why: list[str]
    warnings: NotRequired[list[str]]
    evidence: PolymarketPulseEvidencePolymarketTickerPulseDict
