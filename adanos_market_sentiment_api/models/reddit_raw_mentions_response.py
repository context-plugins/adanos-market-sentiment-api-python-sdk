from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .reddit_raw_mention_item import RedditRawMentionItem, RedditRawMentionItemDict


class RedditRawMentionsResponse(SdkBaseModel):
    """Paginated raw Reddit mentions for a single ticker."""

    ticker: str
    """Stock ticker symbol"""

    period_days: int
    """Lookback window used for the query"""

    count: int
    """Total number of matching raw rows for the requested include_inherited filter before limit and offset are applied;
    only the requested page is returned"""

    results: list[RedditRawMentionItem]
    """Raw mention rows ordered by newest first"""


class RedditRawMentionsResponseDict(TypedDict):
    ticker: str
    period_days: int
    count: int
    results: list[RedditRawMentionItemDict]
