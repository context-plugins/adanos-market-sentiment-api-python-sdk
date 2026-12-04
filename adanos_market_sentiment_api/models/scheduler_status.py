from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulerStatus(SdkBaseModel):
    """Scheduler status information."""

    running: bool
    """Whether data collection is running"""

    last_scrape: Optional[str] = UNSET
    """ISO timestamp of last scrape (null if never run)"""

    scrape_count: int = 0
    """Total number of scrapes performed"""

    error_count: int = 0
    """Total number of scrape errors/failures"""

    success_rate: Optional[float] = UNSET
    """Scrape success rate (0.0-1.0)"""

    note: Optional[str] = UNSET
    """Additional status information, for example why collection is not running"""


class SchedulerStatusDict(TypedDict):
    running: bool
    last_scrape: NotRequired[str]
    scrape_count: NotRequired[int]
    error_count: NotRequired[int]
    success_rate: NotRequired[float]
    note: NotRequired[str]
