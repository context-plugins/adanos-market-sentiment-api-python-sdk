from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Loc: TypeAlias = Annotated[str | int | Unknown, Field(union_mode="left_to_right")]

LocDict: TypeAlias = str | int
