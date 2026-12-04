from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HistoricalLimitErrorDetail(SdkBaseModel):
    """Structured error detail for historical data limit exceeded."""

    error: str
    """Error type identifier"""

    message: str
    """Human-readable error message"""

    requested_days: int
    """Number of days requested"""

    enforced_quantity: Optional[str] = UNSET
    """Quantity checked against the account tier limit"""

    max_days: int
    """Maximum days allowed for account tier"""

    account_type: str
    """User's account type (free, hobby, professional, premium)"""


class HistoricalLimitErrorDetailDict(TypedDict):
    error: str
    message: str
    requested_days: int
    enforced_quantity: NotRequired[str]
    max_days: int
    account_type: str
