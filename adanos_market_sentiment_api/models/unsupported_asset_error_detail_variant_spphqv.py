from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnsupportedAssetErrorDetailVariantSpphqv(SdkBaseModel):
    """Structured unsupported asset details"""

    error_code: str
    """Machine-readable unsupported asset error code"""

    message: str
    """Human-readable unsupported asset message"""


class UnsupportedAssetErrorDetailVariantSpphqvDict(TypedDict):
    error_code: str
    message: str
