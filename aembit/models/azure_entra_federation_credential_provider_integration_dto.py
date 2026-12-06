from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class AzureEntraFederationCredentialProviderIntegrationDto(SdkBaseModel):
    """All Of CredentialProviderIntegrationDTO, AzureEntraFederationCredentialProviderIntegrationDTO."""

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

    token_expiration: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="tokenExpiration")
    last_operation_timestamp: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastOperationTimestamp")
    status: OptionalNullable[str] = UNSET
    error_message: OptionalNullable[str] = Field(default=UNSET, alias="errorMessage")
    audience: str
    """Audience of the federated OIDC token to authenticate against Azure Entra ID"""

    subject: str
    """Subject of the federated OIDC token to authenticate against Azure Entra ID"""

    azure_tenant: str = Field(alias="azureTenant")
    """Tenant ID of the Azure Entra ID to authenticate against Azure Key Vault"""

    client_id: str = Field(alias="clientId")
    """Client ID of the Azure application to authenticate against Azure Key Vault"""

    key_vault_name: str = Field(alias="keyVaultName")
    """Name of the Azure Key Vault to fetch secrets from"""

    fetch_secret_names: Optional[bool] = Field(default=UNSET, alias="fetchSecretNames")
    """Indicates whether to fetch and populate the names of secrets on Azure Key Vault Value Credential Provider UI"""


class AzureEntraFederationCredentialProviderIntegrationDtoDict(TypedDict):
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
    token_expiration: NotRequired[RFC3339DateTime | None]
    last_operation_timestamp: NotRequired[RFC3339DateTime | None]
    status: NotRequired[str | None]
    error_message: NotRequired[str | None]
    audience: str
    subject: str
    azure_tenant: str
    client_id: str
    key_vault_name: str
    fetch_secret_names: NotRequired[bool]
