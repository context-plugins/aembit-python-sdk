from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .integration_dto_access_condition_dto import IntegrationDtoAccessConditionDto, IntegrationDtoAccessConditionDtoDict
from .json_node import JsonNode, JsonNodeDict
from .tag_dto import TagDto, TagDtoDict


class AccessConditionDto(SdkBaseModel):
    """DTO of an individual Access Condition for enforcement during Access Policy evaluation"""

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

    integration_id: Optional[UUID] = Field(default=UNSET, alias="integrationID")
    """ID of the Integration Entity used by this Access Condition"""

    integration: Optional[IntegrationDtoAccessConditionDto] = UNSET
    """Integration Entity used by this Access Condition"""

    conditions: dict[str, JsonNode]
    """Rules which are enforced by the Access Condition"""

    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Access Condition"""

    integration_type: OptionalNullable[str] = Field(default=UNSET, alias="integrationType")


class AccessConditionDtoDict(TypedDict):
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
    integration_id: NotRequired[UUID]
    integration: NotRequired[IntegrationDtoAccessConditionDtoDict]
    conditions: dict[str, JsonNodeDict]
    access_policy_count: NotRequired[int]
    integration_type: NotRequired[str | None]
