from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

PatchClientWorkloadErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _PatchClientWorkloadError:
    def map(self, status_code: int, content: bytes) -> PatchClientWorkloadErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


patch_client_workload_error_mapper: Final[ErrorMapper[PatchClientWorkloadErrorBody]] = _PatchClientWorkloadError()
