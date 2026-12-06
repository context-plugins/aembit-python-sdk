from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class CrowdStrikeAidrContentSecurityDto(SdkBaseModel):
    """All Of ContentSecurityDTO, CrowdStrikeAIDRContentSecurityDTO."""

    model_config = ConfigDict(extra="forbid")

    type_: Optional[str] = Field(default=UNSET, alias="type")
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

    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Content Security"""

    encrypted_token: OptionalNullable[str] = Field(default=UNSET, alias="encryptedToken")
    """The encrypted API token or client secret used to authenticate with the CrowdStrike Falcon AIDR (AI Detection and
    Response) service."""

    base_url: str = Field(alias="baseUrl")
    """The base URL of the CrowdStrike Falcon AIDR service endpoint or API gateway."""

    fail_open: Optional[bool] = Field(default=UNSET, alias="failOpen")
    """Indicates whether requests should be allowed (fail-open) or blocked (fail-closed) if the CrowdStrike Falcon AIDR
    service is unreachable or encounters an error."""

    timeout_ms: Optional[int] = Field(default=UNSET, alias="timeoutMs")
    """The connection timeout in milliseconds for requests sent to the CrowdStrike Falcon AIDR service."""

    max_retries: Optional[int] = Field(default=UNSET, alias="maxRetries")
    """The maximum number of retry attempts for requests to the CrowdStrike Falcon AIDR service before executing the
    fail-open or fail-closed policy."""


class CrowdStrikeAidrContentSecurityDtoDict(TypedDict):
    type_: NotRequired[str]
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
    access_policy_count: NotRequired[int]
    encrypted_token: NotRequired[str | None]
    base_url: str
    fail_open: NotRequired[bool]
    timeout_ms: NotRequired[int]
    max_retries: NotRequired[int]
