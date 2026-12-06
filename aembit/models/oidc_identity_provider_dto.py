from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.oidc_client_auth_type import OidcClientAuthTypeOrStr
from .sso_statement_role_mapping_dto import SsoStatementRoleMappingDto, SsoStatementRoleMappingDtoDict
from .tag_dto import TagDto, TagDtoDict


class OidcIdentityProviderDto(SdkBaseModel):
    """All Of SSOIdentityProviderDTO, OidcIdentityProviderDTO."""

    model_config = ConfigDict(extra="forbid")

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    """Type of the remote SSO Identity Provider (e.g. SAMLv2 (default) or OIDCv1)"""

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
    sso_statement_role_mappings: OptionalNullable[list[SsoStatementRoleMappingDto]] = Field(
        default=UNSET, alias="ssoStatementRoleMappings"
    )
    """Collection of mappings of SAML attributes to Aembit roles"""

    user_access_enabled: Optional[bool] = Field(default=UNSET, alias="userAccessEnabled")
    """Whether user access via this Identity Provider is enabled"""

    oidc_base_url: str = Field(alias="oidcBaseURL")
    client_id: str = Field(alias="clientId")
    scopes: str
    auth_type: OidcClientAuthTypeOrStr = Field(alias="authType")
    client_secret: OptionalNullable[str] = Field(default=UNSET, alias="clientSecret")
    pkce_required: Optional[bool] = Field(default=UNSET, alias="pkceRequired")
    aembit_redirect_url: OptionalNullable[str] = Field(default=UNSET, alias="aembitRedirectUrl")
    aembit_jwks_url: OptionalNullable[str] = Field(default=UNSET, alias="aembitJwksUrl")


class OidcIdentityProviderDtoDict(TypedDict):
    type_: NotRequired[str | None]
    external_id: NotRequired[UUID]
    name: str
    description: NotRequired[str | None]
    is_active: bool
    tags: NotRequired[list[TagDtoDict] | None]
    created_at: NotRequired[RFC3339DateTime]
    modified_at: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[str | None]
    modified_by: NotRequired[str | None]
    sso_statement_role_mappings: NotRequired[list[SsoStatementRoleMappingDtoDict] | None]
    user_access_enabled: NotRequired[bool]
    oidc_base_url: str
    client_id: str
    scopes: str
    auth_type: OidcClientAuthTypeOrStr
    client_secret: NotRequired[str | None]
    pkce_required: NotRequired[bool]
    aembit_redirect_url: NotRequired[str | None]
    aembit_jwks_url: NotRequired[str | None]
