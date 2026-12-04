from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RateLimitErrorDetailVariantUmschp(SdkBaseModel):
    """Structured rate-limit details"""

    error: str
    """Error type identifier"""

    message: str
    """Human-readable error message"""

    limit: Optional[int] = UNSET
    """Applied request limit for the window"""

    used: Optional[int] = UNSET
    """Requests used in the current window"""

    remaining: Optional[int] = UNSET
    """Requests remaining in the current window"""

    account_type: str
    """Resolved account type or fallback tier"""

    reset_at: Optional[RFC3339DateTime] = UNSET
    """ISO 8601 timestamp when the current window resets"""

    contact: Optional[str] = UNSET
    """Plan or support URL for resolving the limit"""


class RateLimitErrorDetailVariantUmschpDict(TypedDict):
    error: str
    message: str
    limit: NotRequired[int]
    used: NotRequired[int]
    remaining: NotRequired[int]
    account_type: str
    reset_at: NotRequired[RFC3339DateTime]
    contact: NotRequired[str]
