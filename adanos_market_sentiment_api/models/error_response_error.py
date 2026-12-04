from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorResponseError(SdkBaseModel):
    """Standard error response."""

    detail: str
    """Human-readable error message"""


class ErrorResponseErrorDict(TypedDict):
    detail: str
