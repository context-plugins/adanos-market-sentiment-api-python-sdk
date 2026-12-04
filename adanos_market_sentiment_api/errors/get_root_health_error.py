from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.root_health_response import RootHealthResponse

GetRootHealthErrorBody: TypeAlias = RootHealthResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetRootHealthError:
    def map(self, status_code: int, content: bytes) -> GetRootHealthErrorBody:
        match status_code:
            case 503:
                return decode_json[RootHealthResponse](content)
            case _:
                return RawError(status_code, content)


get_root_health_error_mapper: Final[ErrorMapper[GetRootHealthErrorBody]] = _GetRootHealthError()
