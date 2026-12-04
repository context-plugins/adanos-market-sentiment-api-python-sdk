from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrendVariantPaybiv(str, Enum):
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth;
    not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


TrendVariantPaybivOrStr: TypeAlias = Annotated[TrendVariantPaybiv | str, open_enum_validator(TrendVariantPaybiv)]
