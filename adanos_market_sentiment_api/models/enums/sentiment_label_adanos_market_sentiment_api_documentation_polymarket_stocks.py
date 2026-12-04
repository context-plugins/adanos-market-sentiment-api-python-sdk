from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocks(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

    __str__ = str.__str__


SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocksOrStr: TypeAlias = Annotated[
    SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocks | str,
    open_enum_validator(SentimentLabelAdanosMarketSentimentApiDocumentationPolymarketStocks),
]
