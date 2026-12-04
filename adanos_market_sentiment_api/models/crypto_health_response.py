from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crypto_scheduler_status import CryptoSchedulerStatus, CryptoSchedulerStatusDict


class CryptoHealthResponse(SdkBaseModel):
    """Health response for Reddit Crypto service."""

    status: str
    service: Optional[str] = UNSET
    version: Optional[str] = UNSET
    total_mentions: int = 0
    """Mentions observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    tokens_tracked: int = 0
    """Distinct symbols observed in the most recent scrape cycle; returns 0 when scrape telemetry is unavailable."""

    scheduler: Optional[CryptoSchedulerStatus] = UNSET
    error: Optional[str] = UNSET


class CryptoHealthResponseDict(TypedDict):
    status: str
    service: NotRequired[str]
    version: NotRequired[str]
    total_mentions: NotRequired[int]
    tokens_tracked: NotRequired[int]
    scheduler: NotRequired[CryptoSchedulerStatusDict]
    error: NotRequired[str]
