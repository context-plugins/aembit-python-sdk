from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class CrowdStrikeIntegrationDto(SdkBaseModel):
    """All Of IntegrationV2DTO, CrowdStrikeIntegrationDTO."""

    model_config = ConfigDict(extra="forbid")

    integration_type: Optional[str] = Field(default=UNSET, alias="integrationType")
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

    type_: str = Field(alias="type")
    sync_frequency_seconds: int = Field(alias="syncFrequencySeconds")
    last_sync: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastSync")
    last_sync_status: OptionalNullable[str] = Field(default=UNSET, alias="lastSyncStatus")
    endpoint: str
    access_conditions_count: Optional[int] = Field(default=UNSET, alias="accessConditionsCount")
    client_id: OptionalNullable[str] = Field(default=UNSET, alias="clientId")
    token_url: OptionalNullable[str] = Field(default=UNSET, alias="tokenUrl")
    client_secret: OptionalNullable[str] = Field(default=UNSET, alias="clientSecret")
    audience: OptionalNullable[str] = UNSET


class CrowdStrikeIntegrationDtoDict(TypedDict):
    integration_type: NotRequired[str]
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
    type_: str
    sync_frequency_seconds: int
    last_sync: NotRequired[RFC3339DateTime | None]
    last_sync_status: NotRequired[str | None]
    endpoint: str
    access_conditions_count: NotRequired[int]
    client_id: NotRequired[str | None]
    token_url: NotRequired[str | None]
    client_secret: NotRequired[str | None]
    audience: NotRequired[str | None]
