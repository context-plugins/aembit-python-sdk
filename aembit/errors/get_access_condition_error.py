from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

GetAccessConditionErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _GetAccessConditionError:
    def map(self, status_code: int, content: bytes) -> GetAccessConditionErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


get_access_condition_error_mapper: Final[ErrorMapper[GetAccessConditionErrorBody]] = _GetAccessConditionError()
