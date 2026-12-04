from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unsupported_asset_error_detail_variant_spphqv import (
    UnsupportedAssetErrorDetailVariantSpphqv,
    UnsupportedAssetErrorDetailVariantSpphqvDict,
)


class UnsupportedAssetErrorError(SdkBaseModel):
    """Error response for unsupported v1 stock/crypto asset requests."""

    detail: UnsupportedAssetErrorDetailVariantSpphqv
    """Structured unsupported asset details"""


class UnsupportedAssetErrorErrorDict(TypedDict):
    detail: UnsupportedAssetErrorDetailVariantSpphqvDict
