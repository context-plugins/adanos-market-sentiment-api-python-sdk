from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x_scheduler_status import XSchedulerStatus, XSchedulerStatusDict


class XHealthResponse(SdkBaseModel):
    """X/Twitter service health status - aligned with Reddit health response."""

    status: str
    """Current health status (healthy/unhealthy)"""

    service: str
    """Service identifier"""

    version: str
    """Current API version"""

    total_mentions: int
    """Mentions observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    tickers_tracked: int
    """Distinct tickers observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    scheduler: Optional[XSchedulerStatus] = UNSET
    """Data collection status"""

    error: Optional[str] = UNSET
    """Error message if unhealthy"""


class XHealthResponseDict(TypedDict):
    status: str
    service: str
    version: str
    total_mentions: int
    tickers_tracked: int
    scheduler: NotRequired[XSchedulerStatusDict]
    error: NotRequired[str]
