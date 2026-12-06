from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .client_workload_identity_dto import ClientWorkloadIdentityDto, ClientWorkloadIdentityDtoDict
from .tag_dto import TagDto, TagDtoDict


class ClientWorkloadExternalDtoPolicyExternalDto(SdkBaseModel):
    """Details of the Client Workload associated with this Access Policy"""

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

    identities: OptionalNullable[list[ClientWorkloadIdentityDto]] = UNSET
    standalone_certificate_authority: OptionalNullable[UUID] = Field(
        default=UNSET, alias="standaloneCertificateAuthority"
    )
    """Standalone Certificate Authority associated with this Client Workload"""

    enforce_sso: Optional[bool] = Field(default=UNSET, alias="enforceSso")
    """Whether SSO is enforced for MCP authorization"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Client Workload"""

    sso_identity_providers: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="ssoIdentityProviders")


class ClientWorkloadExternalDtoPolicyExternalDtoDict(TypedDict):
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
    identities: NotRequired[list[ClientWorkloadIdentityDtoDict] | None]
    standalone_certificate_authority: NotRequired[UUID | None]
    enforce_sso: NotRequired[bool]
    type_: NotRequired[str | None]
    access_policy_count: NotRequired[int]
    sso_identity_providers: NotRequired[list[UUID] | None]
