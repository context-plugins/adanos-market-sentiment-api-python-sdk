from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrendCryptoTrendingToken(str, Enum):
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


TrendCryptoTrendingTokenOrStr: TypeAlias = Annotated[
    TrendCryptoTrendingToken | str, open_enum_validator(TrendCryptoTrendingToken)
]
