from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorResponse(SdkBaseModel):
    """Standard error response."""

    detail: str
    """Human-readable error message"""


class ErrorResponseDict(TypedDict):
    detail: str
