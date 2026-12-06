from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .list_credential_provider_integration_dto import (
    ListCredentialProviderIntegrationDto,
    ListCredentialProviderIntegrationDtoDict,
)


class ListCredentialProviderIntegrationDtoListDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Current page number of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """HTTP StatusCode for the current result"""

    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    """Total number of entities available"""

    entities: OptionalNullable[list[ListCredentialProviderIntegrationDto]] = UNSET
    """Page of entities for this request"""


class ListCredentialProviderIntegrationDtoListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    entities: NotRequired[list[ListCredentialProviderIntegrationDtoDict] | None]
