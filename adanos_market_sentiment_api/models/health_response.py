from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduler_status import SchedulerStatus, SchedulerStatusDict


class HealthResponse(SdkBaseModel):
    """API health status."""

    status: str
    """Current health status"""

    service: Optional[str] = UNSET
    """Service identifier"""

    version: Optional[str] = UNSET
    """Service version"""

    total_mentions: int = 0
    """Mentions observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    tickers_tracked: int = 0
    """Distinct tickers observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    scheduler: Optional[SchedulerStatus] = UNSET
    """Scheduler status information"""

    error: Optional[str] = UNSET
    """Error message if unhealthy"""


class HealthResponseDict(TypedDict):
    status: str
    service: NotRequired[str]
    version: NotRequired[str]
    total_mentions: NotRequired[int]
    tickers_tracked: NotRequired[int]
    scheduler: NotRequired[SchedulerStatusDict]
    error: NotRequired[str]
