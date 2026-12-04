from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CryptoMarketSentimentDriver(SdkBaseModel):
    """Top asset contributing to the service-level Reddit Crypto market sentiment."""

    symbol: str
    """Crypto symbol"""

    mentions: int
    """Attributed Reddit mentions in the selected period, including inherited thread-context mentions"""

    buzz_score: float
    """Asset buzz score in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Average sentiment score for this asset"""


class CryptoMarketSentimentDriverDict(TypedDict):
    symbol: str
    mentions: int
    buzz_score: float
    sentiment_score: NotRequired[float]
