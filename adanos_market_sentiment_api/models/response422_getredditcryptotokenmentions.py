from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invalid_period_error_detail_variant_lnrlwc import (
    InvalidPeriodErrorDetailVariantLnrlwc,
    InvalidPeriodErrorDetailVariantLnrlwcDict,
)


class Response422Getredditcryptotokenmentions(SdkBaseModel):
    detail: Optional[InvalidPeriodErrorDetailVariantLnrlwc] = UNSET
    """Structured error details"""


class Response422GetredditcryptotokenmentionsDict(TypedDict):
    detail: NotRequired[InvalidPeriodErrorDetailVariantLnrlwcDict]
