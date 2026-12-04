from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CryptoSchedulerStatus(SdkBaseModel):
    """Reddit Crypto data collection status."""

    running: bool
    """Whether data collection is running"""

    last_scrape: Optional[str] = UNSET
    """Last scrape timestamp"""

    scrape_count: int = 0
    """Total scrapes"""

    error_count: int = 0
    """Total failed scrapes"""

    success_rate: Optional[float] = UNSET
    """Success ratio"""

    timed_out_scrape_threads: int = 0
    """Timed-out collection attempts since the last successful reset."""

    note: Optional[str] = UNSET
    """Additional status information"""


class CryptoSchedulerStatusDict(TypedDict):
    running: bool
    last_scrape: NotRequired[str]
    scrape_count: NotRequired[int]
    error_count: NotRequired[int]
    success_rate: NotRequired[float]
    timed_out_scrape_threads: NotRequired[int]
    note: NotRequired[str]
