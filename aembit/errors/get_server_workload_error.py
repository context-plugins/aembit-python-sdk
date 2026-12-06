from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

GetServerWorkloadErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _GetServerWorkloadError:
    def map(self, status_code: int, content: bytes) -> GetServerWorkloadErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


get_server_workload_error_mapper: Final[ErrorMapper[GetServerWorkloadErrorBody]] = _GetServerWorkloadError()
