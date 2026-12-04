from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NewsMarketSentimentDriver(SdkBaseModel):
    """Top asset contributing to the service-level News market sentiment."""

    ticker: str
    """Stock ticker symbol"""

    mentions: int
    """News mentions in the selected period"""

    buzz_score: float
    """Asset buzz score in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Average news sentiment score for this asset"""


class NewsMarketSentimentDriverDict(TypedDict):
    ticker: str
    mentions: int
    buzz_score: float
    sentiment_score: NotRequired[float]
