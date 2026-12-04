from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crypto_search_summary_crypto_search_item import (
    CryptoSearchSummaryCryptoSearchItem,
    CryptoSearchSummaryCryptoSearchItemDict,
)


class CryptoSearchItem(SdkBaseModel):
    """Single search result for crypto reference data."""

    symbol: str
    name: str
    market_cap_rank: Optional[int] = UNSET
    market_cap_usd: Optional[float] = UNSET
    aliases: Optional[list[str]] = UNSET
    summary: CryptoSearchSummaryCryptoSearchItem
    """Last-7-days Reddit summary for this asset"""


class CryptoSearchItemDict(TypedDict):
    symbol: str
    name: str
    market_cap_rank: NotRequired[int]
    market_cap_usd: NotRequired[float]
    aliases: NotRequired[list[str]]
    summary: CryptoSearchSummaryCryptoSearchItemDict
