from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .crypto_compare_token_item import CryptoCompareTokenItem, CryptoCompareTokenItemDict


class CryptoCompareResponse(SdkBaseModel):
    """Comparison response for multiple crypto symbols."""

    period_days: int
    """Analysis period in days"""

    tokens: list[CryptoCompareTokenItem]
    """Requested tokens sorted by buzz_score descending"""


class CryptoCompareResponseDict(TypedDict):
    period_days: int
    tokens: list[CryptoCompareTokenItemDict]
