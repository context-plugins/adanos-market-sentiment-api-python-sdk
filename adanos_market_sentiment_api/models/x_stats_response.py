from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class XStatsResponse(SdkBaseModel):
    """X/Twitter service statistics."""

    total_mentions: int = 0
    """All-time number of stored X mentions"""

    unique_tickers: int = 0
    """Number of unique tickers with X mentions in the database"""

    mentions_today: int = 0
    """X mention rows created since today's UTC midnight"""

    unique_tickers_today: int = 0
    """Unique tickers with X mentions since today's UTC midnight"""

    supported_tickers: int = 0
    """Number of supported stock tickers"""


class XStatsResponseDict(TypedDict):
    total_mentions: NotRequired[int]
    unique_tickers: NotRequired[int]
    mentions_today: NotRequired[int]
    unique_tickers_today: NotRequired[int]
    supported_tickers: NotRequired[int]
