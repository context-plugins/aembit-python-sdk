from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict
from .workload_service_endpoint_dto_server_workload_external_dto import (
    WorkloadServiceEndpointDtoServerWorkloadExternalDto,
    WorkloadServiceEndpointDtoServerWorkloadExternalDtoDict,
)


class ServerWorkloadExternalDtoPolicyExternalDto(SdkBaseModel):
    """Details of the Server Workload associated with this Access Policy"""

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

    service_endpoint: WorkloadServiceEndpointDtoServerWorkloadExternalDto = Field(alias="serviceEndpoint")
    """Service Endpoint of the Server Workload"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    """Type of Server Workload"""

    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Server Workload"""


class ServerWorkloadExternalDtoPolicyExternalDtoDict(TypedDict):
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
    service_endpoint: WorkloadServiceEndpointDtoServerWorkloadExternalDtoDict
    type_: NotRequired[str | None]
    access_policy_count: NotRequired[int]
