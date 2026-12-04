from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAccountType(str, Enum):
    FREE = "free"
    HOBBY = "hobby"
    PROFESSIONAL = "professional"
    PREMIUM = "premium"

    __str__ = str.__str__


XAccountTypeOrStr: TypeAlias = Annotated[XAccountType | str, open_enum_validator(XAccountType)]
