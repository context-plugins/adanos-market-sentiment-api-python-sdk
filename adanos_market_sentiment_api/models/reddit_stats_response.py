from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class RedditStatsResponse(SdkBaseModel):
    """Service statistics."""

    total_mentions: int
    """All-time number of stored Reddit stock mentions"""

    unique_tickers: int
    """Number of unique tickers with mentions"""

    mentions_today: int = 0
    """Stock mention rows created since today's UTC midnight, including posts, comments and inherited thread-context
    mentions"""

    unique_tickers_today: int = 0
    """Unique tickers (detected using case-sensitive, uppercase-only patterns) including posts, comments and inherited
    thread-context mentions"""

    supported_tickers: int
    """Number of supported stock tickers"""


class RedditStatsResponseDict(TypedDict):
    total_mentions: int
    unique_tickers: int
    mentions_today: NotRequired[int]
    unique_tickers_today: NotRequired[int]
    supported_tickers: int
