from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.generic_response_dto import GenericResponseDto

DeleteTrustProviderErrorBody: TypeAlias = GenericResponseDto | RawError


@dataclass(frozen=True, slots=True)
class _DeleteTrustProviderError:
    def map(self, status_code: int, content: bytes) -> DeleteTrustProviderErrorBody:
        match status_code:
            case 400 | 401 | 404:
                return RawError(status_code, content)
            case 500:
                return decode_json[GenericResponseDto](content)
            case _:
                return RawError(status_code, content)


delete_trust_provider_error_mapper: Final[ErrorMapper[DeleteTrustProviderErrorBody]] = _DeleteTrustProviderError()
