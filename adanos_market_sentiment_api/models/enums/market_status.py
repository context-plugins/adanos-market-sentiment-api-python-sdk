from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketStatus(str, Enum):
    """Compact current market status derived from active, closed, accepting_orders and end_date"""

    TRADABLE = "tradable"
    OPEN = "open"
    RESOLVED = "resolved"
    INACTIVE = "inactive"
    EXPIRED = "expired"

    __str__ = str.__str__


MarketStatusOrStr: TypeAlias = Annotated[MarketStatus | str, open_enum_validator(MarketStatus)]
