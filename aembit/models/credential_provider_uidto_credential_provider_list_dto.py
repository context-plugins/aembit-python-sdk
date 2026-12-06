from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .credential_provider_uidto import CredentialProviderUidto, CredentialProviderUidtoDict


class CredentialProviderUidtoCredentialProviderListDto(SdkBaseModel):
    """Page of Credential Providers"""

    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Page of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """HTTP Status Code of the response"""

    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    """Total number of Credential Providers"""

    credential_providers: OptionalNullable[list[CredentialProviderUidto]] = Field(
        default=UNSET, alias="credentialProviders"
    )
    """Page of Credential Providers"""


class CredentialProviderUidtoCredentialProviderListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    credential_providers: NotRequired[list[CredentialProviderUidtoDict] | None]
