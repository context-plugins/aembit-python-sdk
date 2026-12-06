from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

EdgeApiAuthErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _EdgeApiAuthError:
    def map(self, status_code: int, content: bytes) -> EdgeApiAuthErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


edge_api_auth_error_mapper: Final[ErrorMapper[EdgeApiAuthErrorBody]] = _EdgeApiAuthError()
