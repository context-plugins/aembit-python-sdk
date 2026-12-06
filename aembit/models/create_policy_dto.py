from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .policy_credential_mapping_dto import PolicyCredentialMappingDto, PolicyCredentialMappingDtoDict
from .tag_dto import TagDto, TagDtoDict


class CreatePolicyDto(SdkBaseModel):
    """Create/Update Access Policy"""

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
    resource_set: UUID = Field(alias="resourceSet")
    """ID of the Resource Set in which this Access Entity exists"""

    credential_providers: OptionalNullable[list[PolicyCredentialMappingDto]] = Field(
        default=UNSET, alias="credentialProviders"
    )
    """Credential Providers associated with this Access Policy"""

    trust_providers: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="trustProviders")
    """Trust Providers associated with this Access Policy"""

    access_conditions: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="accessConditions")
    """Access Conditions associated with this Access Policy"""

    content_security: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="contentSecurity")
    """Content Security associated with this Access Policy"""

    client_workload: Optional[UUID] = Field(default=UNSET, alias="clientWorkload")
    """Client Workload associated with this Access Policy"""

    server_workload: Optional[UUID] = Field(default=UNSET, alias="serverWorkload")
    """Server Workload associated with this Access Policy"""


class CreatePolicyDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    name: str
    description: NotRequired[str | None]
    is_active: bool
    tags: NotRequired[list[TagDtoDict] | None]
    created_at: NotRequired[RFC3339DateTime]
    modified_at: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[str | None]
    modified_by: NotRequired[str | None]
    resource_set: UUID
    credential_providers: NotRequired[list[PolicyCredentialMappingDtoDict] | None]
    trust_providers: NotRequired[list[UUID] | None]
    access_conditions: NotRequired[list[UUID] | None]
    content_security: NotRequired[list[UUID] | None]
    client_workload: NotRequired[UUID]
    server_workload: NotRequired[UUID]
