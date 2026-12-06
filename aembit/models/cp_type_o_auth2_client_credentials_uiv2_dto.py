from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .cp_type_o_auth2_custom_parameters import CpTypeOAuth2CustomParameters, CpTypeOAuth2CustomParametersDict
from .tag_dto import TagDto, TagDtoDict


class CpTypeOAuth2ClientCredentialsUiv2Dto(SdkBaseModel):
    """All Of CredentialProviderV2DTO, CPTypeOAuth2ClientCredentialsUIV2DTO."""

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

    client_id: str = Field(alias="clientID")
    """OAuth Client ID"""

    client_secret: OptionalNullable[str] = Field(default=UNSET, alias="clientSecret")
    """OAuth Client Secret"""

    scope: OptionalNullable[str] = UNSET
    """OAuth Scopes"""

    custom_parameters: OptionalNullable[list[CpTypeOAuth2CustomParameters]] = Field(
        default=UNSET, alias="customParameters"
    )
    """Custom Claims that are added to the Access Token"""

    url: str
    """OAuth Token URL for handling token requests"""

    credential_style: OptionalNullable[str] = Field(default=UNSET, alias="credentialStyle")
    """Defines how credential would be transmitted. Accepted value: 'postBody', 'authHeader'"""


class CpTypeOAuth2ClientCredentialsUiv2DtoDict(TypedDict):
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
    client_id: str
    client_secret: NotRequired[str | None]
    scope: NotRequired[str | None]
    custom_parameters: NotRequired[list[CpTypeOAuth2CustomParametersDict] | None]
    url: str
    credential_style: NotRequired[str | None]
