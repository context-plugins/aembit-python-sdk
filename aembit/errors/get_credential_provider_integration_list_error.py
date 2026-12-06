from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

GetCredentialProviderIntegrationListErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _GetCredentialProviderIntegrationListError:
    def map(self, status_code: int, content: bytes) -> GetCredentialProviderIntegrationListErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


get_credential_provider_integration_list_error_mapper: Final[
    ErrorMapper[GetCredentialProviderIntegrationListErrorBody]
] = _GetCredentialProviderIntegrationListError()
