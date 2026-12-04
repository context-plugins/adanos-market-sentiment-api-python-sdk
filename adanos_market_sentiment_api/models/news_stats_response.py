from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class NewsStatsResponse(SdkBaseModel):
    """News service statistics."""

    total_mentions: int
    """All-time number of stored news stock mentions"""

    unique_tickers: int
    """Number of unique tickers with news mentions"""

    mentions_today: int = 0
    """News mention rows created since today's UTC midnight"""

    unique_tickers_today: int = 0
    """Unique tickers with news mention rows since today's UTC midnight"""

    supported_tickers: int
    """Number of supported public tickers in the News reference catalog"""


class NewsStatsResponseDict(TypedDict):
    total_mentions: int
    unique_tickers: int
    mentions_today: NotRequired[int]
    unique_tickers_today: NotRequired[int]
    supported_tickers: int
