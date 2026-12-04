from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .historical_limit_error_detail_variant_zalbkw import (
    HistoricalLimitErrorDetailVariantZalbkw,
    HistoricalLimitErrorDetailVariantZalbkwDict,
)


class HistoricalLimitError(SdkBaseModel):
    """Error response for historical data limit exceeded (HTTP 403)."""

    detail: HistoricalLimitErrorDetailVariantZalbkw
    """Structured error details"""


class HistoricalLimitErrorDict(TypedDict):
    detail: HistoricalLimitErrorDetailVariantZalbkwDict
