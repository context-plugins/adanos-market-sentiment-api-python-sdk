from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rate_limit_error_detail_variant_umschp import (
    RateLimitErrorDetailVariantUmschp,
    RateLimitErrorDetailVariantUmschpDict,
)


class RateLimitErrorError(SdkBaseModel):
    """Error response for rate-limit exceeded responses."""

    detail: RateLimitErrorDetailVariantUmschp
    """Structured rate-limit details"""


class RateLimitErrorErrorDict(TypedDict):
    detail: RateLimitErrorDetailVariantUmschpDict
