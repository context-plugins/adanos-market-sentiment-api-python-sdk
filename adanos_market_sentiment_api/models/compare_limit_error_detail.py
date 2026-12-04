from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CompareLimitErrorDetail(SdkBaseModel):
    """Structured error detail for compare item-count violations."""

    error: str
    """Machine-readable error code"""

    message: str
    """Human-readable error message"""

    max_items: int
    """Maximum accepted compare items"""

    item_name: str
    """Compared item type, such as ticker or symbol"""


class CompareLimitErrorDetailDict(TypedDict):
    error: str
    message: str
    max_items: int
    item_name: str
