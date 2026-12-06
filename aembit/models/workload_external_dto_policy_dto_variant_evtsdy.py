from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict
from .trust_provider_item_dto import TrustProviderItemDto, TrustProviderItemDtoDict
from .workload_service_endpoint_dto import WorkloadServiceEndpointDto, WorkloadServiceEndpointDtoDict


class WorkloadExternalDtoPolicyDtoVariantEvtsdy(SdkBaseModel):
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

    trust_providers: OptionalNullable[list[TrustProviderItemDto]] = Field(default=UNSET, alias="trustProviders")
    credential_provider_id: OptionalNullable[UUID] = Field(default=UNSET, alias="credentialProviderId")
    credential_provider_text: OptionalNullable[str] = Field(default=UNSET, alias="credentialProviderText")
    workload_service_endpoints: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="workloadServiceEndpoints")
    service_endpoint: Optional[WorkloadServiceEndpointDto] = Field(default=UNSET, alias="serviceEndpoint")
    """Service Endpoint for a Server Workload"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")


class WorkloadExternalDtoPolicyDtoVariantEvtsdyDict(TypedDict):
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
    trust_providers: NotRequired[list[TrustProviderItemDtoDict] | None]
    credential_provider_id: NotRequired[UUID | None]
    credential_provider_text: NotRequired[str | None]
    workload_service_endpoints: NotRequired[list[UUID] | None]
    service_endpoint: NotRequired[WorkloadServiceEndpointDtoDict]
    type_: NotRequired[str | None]
