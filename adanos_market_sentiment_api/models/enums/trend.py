from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Trend(str, Enum):
    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


TrendOrStr: TypeAlias = Annotated[Trend | str, open_enum_validator(Trend)]
