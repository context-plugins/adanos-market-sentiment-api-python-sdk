from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolymarketMarketSentimentDriver(SdkBaseModel):
    """Top asset contributing to the service-level Polymarket market sentiment."""

    ticker: str
    """Instrument Graph key: the company key for a stock (AAPL, BNY), the product key for an ETF (EWG)"""

    trade_count: int
    """Trade count for this asset in the selected period"""

    buzz_score: float
    """Asset buzz score in the selected period"""

    sentiment_score: Optional[float] = UNSET
    """Implied sentiment score for this asset in the selected period"""


class PolymarketMarketSentimentDriverDict(TypedDict):
    ticker: str
    trade_count: int
    buzz_score: float
    sentiment_score: NotRequired[float]
