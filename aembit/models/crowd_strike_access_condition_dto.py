from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict
from .unions.integration import Integration, IntegrationDict


class CrowdStrikeAccessConditionDto(SdkBaseModel):
    """All Of AccessConditionV2DTO, CrowdStrikeAccessConditionDTO."""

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

    integration_id: Optional[UUID] = Field(default=UNSET, alias="integrationID")
    """ID of the Integration Entity used by this Access Condition"""

    integration: OptionalNullable[Integration] = UNSET
    """Integration Entity used by this Access Condition"""

    max_last_seen_seconds: Optional[int] = Field(default=UNSET, alias="maxLastSeenSeconds")
    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Access Condition"""

    match_local_ip: Optional[bool] = Field(default=UNSET, alias="matchLocalIP")
    match_hostname: Optional[bool] = Field(default=UNSET, alias="matchHostname")
    match_mac_address: Optional[bool] = Field(default=UNSET, alias="matchMacAddress")
    match_serial_number: Optional[bool] = Field(default=UNSET, alias="matchSerialNumber")
    prevent_restricted_functionality_mode: Optional[bool] = Field(
        default=UNSET, alias="preventRestrictedFunctionalityMode"
    )


class CrowdStrikeAccessConditionDtoDict(TypedDict):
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
    integration_id: NotRequired[UUID]
    integration: NotRequired[IntegrationDict | None]
    max_last_seen_seconds: NotRequired[int]
    access_policy_count: NotRequired[int]
    match_local_ip: NotRequired[bool]
    match_hostname: NotRequired[bool]
    match_mac_address: NotRequired[bool]
    match_serial_number: NotRequired[bool]
    prevent_restricted_functionality_mode: NotRequired[bool]
