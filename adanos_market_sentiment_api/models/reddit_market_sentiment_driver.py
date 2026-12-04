from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedditMarketSentimentDriver(SdkBaseModel):
    """Top asset contributing to the service-level Reddit market sentiment."""

    ticker: str
    """Stock ticker symbol"""

    mentions: int
    """Attributed mentions in the selected period, including inherited thread-context mentions"""

    buzz_score: float
    """Asset buzz score in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for this asset in the selected period"""


class RedditMarketSentimentDriverDict(TypedDict):
    ticker: str
    mentions: int
    buzz_score: float
    sentiment_score: NotRequired[float]
