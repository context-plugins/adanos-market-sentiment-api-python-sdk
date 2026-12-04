from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SentimentLabel(str, Enum):
    """Adanos three-class sentiment label, matching top_mentions payloads"""

    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"

    __str__ = str.__str__


SentimentLabelOrStr: TypeAlias = Annotated[SentimentLabel | str, open_enum_validator(SentimentLabel)]
