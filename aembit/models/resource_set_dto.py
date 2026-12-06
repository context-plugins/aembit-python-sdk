from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .role_dto import RoleDto, RoleDtoDict
from .tag_dto import TagDto, TagDtoDict


class ResourceSetDto(SdkBaseModel):
    """Individual Resource Set"""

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
    server_workload_count: OptionalNullable[int] = Field(default=UNSET, alias="serverWorkloadCount")
    """Server Workloads associated with this Resource Set"""

    client_workload_count: OptionalNullable[int] = Field(default=UNSET, alias="clientWorkloadCount")
    """Client Workloads associated with this Resource Set"""

    access_policy_count: OptionalNullable[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Resource Set"""

    trust_provider_count: OptionalNullable[int] = Field(default=UNSET, alias="trustProviderCount")
    """Trust Providers associated with this Resource Set"""

    access_condition_count: OptionalNullable[int] = Field(default=UNSET, alias="accessConditionCount")
    """Access Conditions associated with this Resource Set"""

    credential_provider_count: OptionalNullable[int] = Field(default=UNSET, alias="credentialProviderCount")
    """Credential Providers associated with this Resource Set"""

    roles: OptionalNullable[list[UUID]] = UNSET
    """Roles associated with this Resource Set"""

    roles_details: OptionalNullable[list[RoleDto]] = Field(default=UNSET, alias="rolesDetails")
    """Details of the Roles associated with this Resource Set"""

    users: OptionalNullable[list[str]] = UNSET
    """Users associated with this Resource Set"""

    standalone_certificate_authority: OptionalNullable[UUID] = Field(
        default=UNSET, alias="standaloneCertificateAuthority"
    )
    """Standalone Certificate Authority associated with this Resource Set"""


class ResourceSetDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    name: str
    description: NotRequired[str | None]
    is_active: bool
    tags: NotRequired[list[TagDtoDict] | None]
    created_at: NotRequired[RFC3339DateTime]
    modified_at: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[str | None]
    modified_by: NotRequired[str | None]
    server_workload_count: NotRequired[int | None]
    client_workload_count: NotRequired[int | None]
    access_policy_count: NotRequired[int | None]
    trust_provider_count: NotRequired[int | None]
    access_condition_count: NotRequired[int | None]
    credential_provider_count: NotRequired[int | None]
    roles: NotRequired[list[UUID] | None]
    roles_details: NotRequired[list[RoleDtoDict] | None]
    users: NotRequired[list[str] | None]
    standalone_certificate_authority: NotRequired[UUID | None]
