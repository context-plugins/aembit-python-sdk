from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

GetTrustProvidersSecretsErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _GetTrustProvidersSecretsError:
    def map(self, status_code: int, content: bytes) -> GetTrustProvidersSecretsErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


get_trust_providers_secrets_error_mapper: Final[
    ErrorMapper[GetTrustProvidersSecretsErrorBody]
] = _GetTrustProvidersSecretsError()
