from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class CpTypeAembitAccessTokenV2Dto(SdkBaseModel):
    """All Of CredentialProviderV2DTO, CPTypeAembitAccessTokenV2DTO."""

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

    lifetime_time_span_seconds: Optional[int] = Field(default=UNSET, alias="lifetimeTimeSpanSeconds")
    lifetime_expiration: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lifetimeExpiration")
    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Credential Provider"""

    audience: str
    """Audience for the access token"""

    role_id: UUID = Field(alias="roleId")
    """Aembit Role Id"""

    lifetime_in_seconds: int = Field(alias="lifetimeInSeconds")
    """Access token lifetime (in seconds)"""

    absolute_token_lifetime: OptionalNullable[int] = Field(default=UNSET, alias="absoluteTokenLifetime")
    """Absolute Lifetime of the Refresh Token. Setting a value indicates Refresh Token Support will be enabled."""


class CpTypeAembitAccessTokenV2DtoDict(TypedDict):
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
    lifetime_time_span_seconds: NotRequired[int]
    lifetime_expiration: NotRequired[RFC3339DateTime | None]
    access_policy_count: NotRequired[int]
    audience: str
    role_id: UUID
    lifetime_in_seconds: int
    absolute_token_lifetime: NotRequired[int | None]
