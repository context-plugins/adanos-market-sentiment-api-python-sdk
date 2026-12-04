from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .compare_limit_error_detail_variant_dbnxte import (
    CompareLimitErrorDetailVariantDbnxte,
    CompareLimitErrorDetailVariantDbnxteDict,
)


class CompareLimitErrorError(SdkBaseModel):
    """Error response for compare item-count violations (HTTP 400)."""

    detail: CompareLimitErrorDetailVariantDbnxte
    """Structured error details"""


class CompareLimitErrorErrorDict(TypedDict):
    detail: CompareLimitErrorDetailVariantDbnxteDict
