from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .cp_type_o_auth2_custom_parameters import CpTypeOAuth2CustomParameters, CpTypeOAuth2CustomParametersDict
from .tag_dto import TagDto, TagDtoDict


class CpTypeOAuth2AuthorizationCodeUiv2Dto(SdkBaseModel):
    """All Of CredentialProviderV2DTO, CPTypeOAuth2AuthorizationCodeUIV2DTO."""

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

    o_auth_url: str = Field(alias="oAuthUrl")
    """OAuth well-known metadata endpoint"""

    authorization_url: str = Field(alias="authorizationUrl")
    """OAuth Authorization URL for handling authorization requests"""

    token_url: str = Field(alias="tokenUrl")
    """OAuth Token URL for handling token requests"""

    introspection_url: OptionalNullable[str] = Field(default=UNSET, alias="introspectionUrl")
    """Introspection Url of the OAuth 2.0 introspection endpoint, used to validate and obtain metadata about access
    tokens"""

    is_pkce_required: Optional[bool] = Field(default=UNSET, alias="isPkceRequired")
    """Indicates if Proof Key for Code Exchange (PKCE) protocol flow must be used"""

    call_back_url: OptionalNullable[str] = Field(default=UNSET, alias="callBackUrl")
    """The callback URL where the Authorization Server sends the Authorization Code"""

    final_callback_url: OptionalNullable[str] = Field(default=UNSET, alias="finalCallbackUrl")
    """Redirect URL after Aembit successfully completes OAuth authorization. Only available to Tenants which are
    entitled - contact Aembit support if you require this functionality."""

    user_authorization_url: OptionalNullable[str] = Field(default=UNSET, alias="userAuthorizationUrl")
    """Authorization URL to be used for authorization of the Credential Provider by a privileged user"""

    state: OptionalNullable[str] = UNSET
    """State parameter to maintain state between the authorization request and callback"""


class CpTypeOAuth2AuthorizationCodeUiv2DtoDict(TypedDict):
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
    o_auth_url: str
    authorization_url: str
    token_url: str
    introspection_url: NotRequired[str | None]
    is_pkce_required: NotRequired[bool]
    call_back_url: NotRequired[str | None]
    final_callback_url: NotRequired[str | None]
    user_authorization_url: NotRequired[str | None]
    state: NotRequired[str | None]
