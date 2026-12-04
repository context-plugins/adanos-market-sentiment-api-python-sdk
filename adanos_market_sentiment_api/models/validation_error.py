from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.loc import Loc, LocDict


class ValidationError(SdkBaseModel):
    """FastAPI/Pydantic validation error item."""

    loc: list[Loc]
    """Location of the invalid input"""

    msg: str
    """Validation failure message"""

    type_: str = Field(alias="type")
    """Validation error type"""


class ValidationErrorDict(TypedDict):
    loc: list[LocDict]
    msg: str
    type_: str
