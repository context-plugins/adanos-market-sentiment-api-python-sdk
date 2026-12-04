from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidSearchParametersErrorDetail(SdkBaseModel):
    """Structured error detail for unsupported search query parameters."""

    error: str
    """Error type identifier"""

    message: str
    """Human-readable error message"""

    unsupported_parameters: list[str]
    """Search query parameters that are not supported"""


class InvalidSearchParametersErrorDetailDict(TypedDict):
    error: str
    message: str
    unsupported_parameters: list[str]
