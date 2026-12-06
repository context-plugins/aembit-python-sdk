from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.credential_provider_integration_type import CredentialProviderIntegrationTypeOrStr
from .tag_dto import TagDto, TagDtoDict


class ListCredentialProviderIntegrationDto(SdkBaseModel):
    """Page of Credential Provider Integrations"""

    model_config = ConfigDict(extra="forbid")

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    name: str
    """Name of the Entity"""

    description: OptionalNullable[str] = UNSET
    """Description of the Entity"""

    is_active: bool = Field(alias="isActive")
    """True/False value that determines if this entity is Active or Disabled"""

    tags: OptionalNullable[list[TagDto]] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    modified_at: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    created_by: OptionalNullable[str] = Field(default=UNSET, alias="createdBy")
    modified_by: OptionalNullable[str] = Field(default=UNSET, alias="modifiedBy")
    url: OptionalNullable[str] = UNSET
    type_: Optional[CredentialProviderIntegrationTypeOrStr] = Field(default=UNSET, alias="type")
    status: OptionalNullable[str] = UNSET
    last_operation_timestamp: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastOperationTimestamp")


class ListCredentialProviderIntegrationDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    name: str
    description: NotRequired[str | None]
    is_active: bool
    tags: NotRequired[list[TagDtoDict] | None]
    created_at: NotRequired[RFC3339DateTime]
    modified_at: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[str | None]
    modified_by: NotRequired[str | None]
    url: NotRequired[str | None]
    type_: NotRequired[CredentialProviderIntegrationTypeOrStr]
    status: NotRequired[str | None]
    last_operation_timestamp: NotRequired[RFC3339DateTime | None]
