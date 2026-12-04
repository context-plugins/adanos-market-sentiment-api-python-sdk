from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .crypto_raw_mention_item import CryptoRawMentionItem, CryptoRawMentionItemDict


class CryptoRawMentionsResponse(SdkBaseModel):
    """Paginated raw Reddit crypto mentions for a single symbol."""

    symbol: str
    """Crypto symbol"""

    period_days: int
    """Lookback window used for the query"""

    count: int
    """Total number of matching raw rows for the requested include_inherited filter before limit and offset are applied;
    only the requested page is returned"""

    results: list[CryptoRawMentionItem]
    """Raw mention rows ordered by newest first"""


class CryptoRawMentionsResponseDict(TypedDict):
    symbol: str
    period_days: int
    count: int
    results: list[CryptoRawMentionItemDict]
