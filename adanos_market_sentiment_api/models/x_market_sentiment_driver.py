from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class XMarketSentimentDriver(SdkBaseModel):
    """Top asset contributing to the service-level X market sentiment."""

    ticker: str
    """Stock ticker symbol"""

    mentions: int
    """Tweet mentions in the selected period"""

    buzz_score: float
    """Asset buzz score in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Average tweet sentiment score for this asset"""


class XMarketSentimentDriverDict(TypedDict):
    ticker: str
    mentions: int
    buzz_score: float
    sentiment_score: NotRequired[float]
