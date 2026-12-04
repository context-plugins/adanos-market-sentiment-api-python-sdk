from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolymarketSchedulerStatus(SdkBaseModel):
    """Polymarket data collection status."""

    running: bool
    """Whether data collection is running"""

    last_scrape: Optional[str] = UNSET
    """ISO timestamp of last scrape"""

    scrape_count: int = 0
    """Total scrape cycles"""

    error_count: int = 0
    """Total failed cycles"""

    success_rate: float = 0.0
    """Success ratio"""

    note: Optional[str] = UNSET
    """Additional worker status note"""


class PolymarketSchedulerStatusDict(TypedDict):
    running: bool
    last_scrape: NotRequired[str]
    scrape_count: NotRequired[int]
    error_count: NotRequired[int]
    success_rate: NotRequired[float]
    note: NotRequired[str]
