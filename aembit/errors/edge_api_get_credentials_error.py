from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.credentials_response import CredentialsResponse
from ..models.generic_response_dto import GenericResponseDto

EdgeApiGetCredentialsErrorBody: TypeAlias = GenericResponseDto | CredentialsResponse | RawError


@dataclass(frozen=True, slots=True)
class _EdgeApiGetCredentialsError:
    def map(self, status_code: int, content: bytes) -> EdgeApiGetCredentialsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return decode_json[GenericResponseDto](content)
            case 404:
                return decode_json[CredentialsResponse](content)
            case _:
                return RawError(status_code, content)


edge_api_get_credentials_error_mapper: Final[
    ErrorMapper[EdgeApiGetCredentialsErrorBody]
] = _EdgeApiGetCredentialsError()
