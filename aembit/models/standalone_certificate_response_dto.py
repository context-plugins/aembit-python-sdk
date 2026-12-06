from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class StandaloneCertificateResponseDto(SdkBaseModel):
    """Individual Standalone Certificate Authority"""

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

    leaf_lifetime: int = Field(alias="leafLifetime")
    """Leaf certificate lifetime value for this Standalone Certificate Authority"""

    not_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notBefore")
    """Not before value of the Root CA for this Standalone Certificate Authority"""

    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notAfter")
    """Not after value of the Root CA for this Standalone Certificate Authority"""

    client_workload_count: OptionalNullable[int] = Field(default=UNSET, alias="clientWorkloadCount")
    """Client Workloads associated with this Standalone Certificate Authority"""


class StandaloneCertificateResponseDtoDict(TypedDict):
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
    leaf_lifetime: int
    not_before: NotRequired[RFC3339DateTime]
    not_after: NotRequired[RFC3339DateTime]
    client_workload_count: NotRequired[int | None]
