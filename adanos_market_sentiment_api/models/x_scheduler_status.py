from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class XSchedulerStatus(SdkBaseModel):
    """X/Twitter data collection status."""

    running: bool
    """Whether data collection is running (reported within the last 90 minutes)"""

    last_scrape: Optional[str] = UNSET
    """ISO timestamp of last completed scrape cycle"""

    scrape_count: int = 0
    """Total completed scrape cycles since worker start"""

    error_count: int = 0
    """Total failed scrape cycles"""

    success_rate: float = 0.0
    """Success rate (success_count / scrape_count)"""

    note: Optional[str] = UNSET
    """Additional status info (e.g., worker crash warning)"""


class XSchedulerStatusDict(TypedDict):
    running: bool
    last_scrape: NotRequired[str]
    scrape_count: NotRequired[int]
    error_count: NotRequired[int]
    success_rate: NotRequired[float]
    note: NotRequired[str]
