from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .polymarket_scheduler_status import PolymarketSchedulerStatus, PolymarketSchedulerStatusDict


class PolymarketHealthResponse(SdkBaseModel):
    """Polymarket health response."""

    status: str
    """Current health status"""

    service: str
    """Service identifier"""

    version: str
    """API version"""

    total_mentions: int
    """Mentions observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    tickers_tracked: int
    """Distinct tickers observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    scheduler: Optional[PolymarketSchedulerStatus] = UNSET
    """Polymarket worker status"""

    error: Optional[str] = UNSET
    """Error message when unhealthy"""


class PolymarketHealthResponseDict(TypedDict):
    status: str
    service: str
    version: str
    total_mentions: int
    tickers_tracked: int
    scheduler: NotRequired[PolymarketSchedulerStatusDict]
    error: NotRequired[str]
