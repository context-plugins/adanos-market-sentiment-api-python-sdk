from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .unions.value import Value, ValueDict


class InvalidPeriodErrorDetail(SdkBaseModel):
    """Structured error detail for invalid period windows."""

    error: str
    """Error type identifier"""

    message: str
    """Human-readable error message"""

    field: Optional[str] = UNSET
    """Invalid query parameter name"""

    value: Optional[Value] = UNSET
    """Invalid query parameter value"""

    today: Optional[Date] = UNSET
    """Current UTC date used for validation"""

    period_from: Optional[Date] = UNSET
    """Resolved inclusive UTC start date"""

    period_to: Optional[Date] = UNSET
    """Resolved inclusive UTC end date"""

    available_since: Optional[Date] = UNSET
    """Earliest public data date for the platform"""

    retention_from: Optional[Date] = UNSET
    """Earliest date retained for the endpoint"""

    requested_days: Optional[int] = UNSET
    """Number of days requested"""

    max_days: Optional[int] = UNSET
    """Maximum days accepted by the endpoint"""

    platform: Optional[str] = UNSET
    """Platform identifier"""


class InvalidPeriodErrorDetailDict(TypedDict):
    error: str
    message: str
    field: NotRequired[str]
    value: NotRequired[ValueDict]
    today: NotRequired[Date]
    period_from: NotRequired[Date]
    period_to: NotRequired[Date]
    available_since: NotRequired[Date]
    retention_from: NotRequired[Date]
    requested_days: NotRequired[int]
    max_days: NotRequired[int]
    platform: NotRequired[str]
