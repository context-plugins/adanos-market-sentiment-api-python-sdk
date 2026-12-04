from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .x_raw_mention_item import XRawMentionItem, XRawMentionItemDict


class XRawMentionsResponse(SdkBaseModel):
    """Paginated raw tweet mentions for a single stock ticker."""

    ticker: str
    """Stock ticker symbol"""

    period_days: int
    """Lookback window used for the query"""

    count: int
    """Total number of matching raw rows before limit and offset are applied; only the requested page is returned"""

    results: list[XRawMentionItem]
    """Raw tweet rows ordered by newest first"""


class XRawMentionsResponseDict(TypedDict):
    ticker: str
    period_days: int
    count: int
    results: list[XRawMentionItemDict]
