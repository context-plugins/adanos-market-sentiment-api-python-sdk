from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnsupportedAssetErrorDetail(SdkBaseModel):
    """Structured detail for unsupported v1 stock/crypto asset requests."""

    error_code: str
    """Machine-readable unsupported asset error code"""

    message: str
    """Human-readable unsupported asset message"""


class UnsupportedAssetErrorDetailDict(TypedDict):
    error_code: str
    message: str
