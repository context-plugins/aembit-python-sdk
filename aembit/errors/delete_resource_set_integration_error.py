from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

DeleteResourceSetIntegrationErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _DeleteResourceSetIntegrationError:
    def map(self, status_code: int, content: bytes) -> DeleteResourceSetIntegrationErrorBody:
        match status_code:
            case 400 | 401 | 404:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


delete_resource_set_integration_error_mapper: Final[
    ErrorMapper[DeleteResourceSetIntegrationErrorBody]
] = _DeleteResourceSetIntegrationError()
