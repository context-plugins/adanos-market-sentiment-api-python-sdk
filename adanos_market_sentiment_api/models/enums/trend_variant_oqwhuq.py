from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrendVariantOqwhuq(str, Enum):
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


TrendVariantOqwhuqOrStr: TypeAlias = Annotated[TrendVariantOqwhuq | str, open_enum_validator(TrendVariantOqwhuq)]
