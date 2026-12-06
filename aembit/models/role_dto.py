from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .permission_dto import PermissionDto, PermissionDtoDict
from .tag_dto import TagDto, TagDtoDict

if TYPE_CHECKING:
    from .resource_set_dto import ResourceSetDto, ResourceSetDtoDict


class RoleDto(SdkBaseModel):
    """Individual Role"""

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
    users_count: Optional[int] = Field(default=UNSET, alias="usersCount")
    """Number of Users associated with this Role"""

    credential_providers_count: Optional[int] = Field(default=UNSET, alias="credentialProvidersCount")
    """Number of Credential Providers associated with this Role"""

    is_system: Optional[bool] = Field(default=UNSET, alias="isSystem")
    """True if this is a system included Role (e.g. SuperAdmin or Auditor)"""

    permissions: OptionalNullable[list[PermissionDto]] = UNSET
    """Permissions assigned to this Role"""

    resource_sets: OptionalNullable[list[ResourceSetDto]] = Field(default=UNSET, alias="resourceSets")
    """Resource Sets assigned to this Role"""


class RoleDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    name: str
    description: NotRequired[str | None]
    is_active: bool
    tags: NotRequired[list[TagDtoDict] | None]
    created_at: NotRequired[RFC3339DateTime]
    modified_at: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[str | None]
    modified_by: NotRequired[str | None]
    users_count: NotRequired[int]
    credential_providers_count: NotRequired[int]
    is_system: NotRequired[bool]
    permissions: NotRequired[list[PermissionDtoDict] | None]
    resource_sets: NotRequired[list[ResourceSetDtoDict] | None]
