from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Value: TypeAlias = Annotated[str | int | Unknown, Field(union_mode="left_to_right")]
"""Invalid query parameter value"""

ValueDict: TypeAlias = str | int
