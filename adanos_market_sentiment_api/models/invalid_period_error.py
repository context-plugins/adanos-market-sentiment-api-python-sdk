from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .invalid_period_error_detail_variant_lnrlwc import (
    InvalidPeriodErrorDetailVariantLnrlwc,
    InvalidPeriodErrorDetailVariantLnrlwcDict,
)


class InvalidPeriodError(SdkBaseModel):
    """Error response for invalid period requests (HTTP 422)."""

    detail: InvalidPeriodErrorDetailVariantLnrlwc
    """Structured error details"""


class InvalidPeriodErrorDict(TypedDict):
    detail: InvalidPeriodErrorDetailVariantLnrlwcDict
