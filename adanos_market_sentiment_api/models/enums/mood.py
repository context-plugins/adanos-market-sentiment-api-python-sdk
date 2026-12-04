from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mood(str, Enum):
    """Current compact Polymarket interpretation for this ticker"""

    BULLISH = "bullish"
    BEARISH = "bearish"
    MIXED = "mixed"
    EVENT_DRIVEN = "event_driven"
    ILLIQUID = "illiquid"
    UNCLEAR = "unclear"

    __str__ = str.__str__


MoodOrStr: TypeAlias = Annotated[Mood | str, open_enum_validator(Mood)]
