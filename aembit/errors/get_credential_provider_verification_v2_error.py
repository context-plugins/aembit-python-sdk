from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

GetCredentialProviderVerificationV2ErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _GetCredentialProviderVerificationV2Error:
    def map(self, status_code: int, content: bytes) -> GetCredentialProviderVerificationV2ErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


get_credential_provider_verification_v2_error_mapper: Final[
    ErrorMapper[GetCredentialProviderVerificationV2ErrorBody]
] = _GetCredentialProviderVerificationV2Error()
