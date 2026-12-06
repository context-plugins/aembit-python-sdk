from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .sso_statement_role_mapping_dto import SsoStatementRoleMappingDto, SsoStatementRoleMappingDtoDict
from .tag_dto import TagDto, TagDtoDict


class SamlIdentityProviderDto(SdkBaseModel):
    """All Of SSOIdentityProviderDTO, SamlIdentityProviderDTO."""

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
    sso_statement_role_mappings: OptionalNullable[list[SsoStatementRoleMappingDto]] = Field(
        default=UNSET, alias="ssoStatementRoleMappings"
    )
    """Collection of mappings of SAML attributes to Aembit roles"""

    user_access_enabled: Optional[bool] = Field(default=UNSET, alias="userAccessEnabled")
    """Whether user access via this Identity Provider is enabled"""

    entity_id: OptionalNullable[str] = Field(default=UNSET, alias="entityId")
    """SAML Entity ID of the remote SSO Identity Provider"""

    metadata_url: OptionalNullable[str] = Field(default=UNSET, alias="metadataUrl")
    """Metadata URL of the remote SSO Identity Provider"""

    metadata_xml: OptionalNullable[str] = Field(default=UNSET, alias="metadataXml")
    """Metadata XML content of the remote SSO Identity Provider"""

    service_provider_entity_id: OptionalNullable[str] = Field(default=UNSET, alias="serviceProviderEntityId")
    service_provider_sso_url: OptionalNullable[str] = Field(default=UNSET, alias="serviceProviderSsoUrl")


class SamlIdentityProviderDtoDict(TypedDict):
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
    sso_statement_role_mappings: NotRequired[list[SsoStatementRoleMappingDtoDict] | None]
    user_access_enabled: NotRequired[bool]
    entity_id: NotRequired[str | None]
    metadata_url: NotRequired[str | None]
    metadata_xml: NotRequired[str | None]
    service_provider_entity_id: NotRequired[str | None]
    service_provider_sso_url: NotRequired[str | None]
