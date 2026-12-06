from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .jwt_claim_dto import JwtClaimDto, JwtClaimDtoDict
from .tag_dto import TagDto, TagDtoDict


class CpTypeVaultClientTokenV2Dto(SdkBaseModel):
    """All Of CredentialProviderV2DTO, CPTypeVaultClientTokenV2DTO."""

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

    issuer: str
    """Issuer of the Access Token"""

    subject: str
    """Subject of the Access Token"""

    subject_type: OptionalNullable[str] = Field(default=UNSET, alias="subjectType")
    """Subject type, Accepted values: 'literal', 'dynamic'"""

    lifetime: int
    """Access Token(used for authentication against vault OIDC provider) Lifetime in seconds"""

    custom_claim_names: OptionalNullable[list[JwtClaimDto]] = Field(default=UNSET, alias="customClaimNames")
    """Custom Claims that are added to the Access Token"""

    vault_host: str = Field(alias="vaultHost")
    """Vault host"""

    tls: Optional[bool] = UNSET
    """Tls enabled/disabled when connecting to the vault instance"""

    port: int
    """Port number for connecting to the vault instance"""

    authentication_path: str = Field(alias="authenticationPath")
    """Vault authentication path"""

    namespace: OptionalNullable[str] = UNSET
    """Namespace to be used when connecting to the vault instance"""

    role: OptionalNullable[str] = UNSET
    """User role to be used when connecting to the vault instance"""

    forwarding_config: OptionalNullable[str] = Field(default=UNSET, alias="forwardingConfig")
    """Forwarding configuration for the vault request. Accepted values: '', 'conditional', 'unconditional'"""

    private_network_access: Optional[bool] = Field(default=UNSET, alias="privateNetworkAccess")
    """Specifies whether the Vault instance is accessible over a private network"""


class CpTypeVaultClientTokenV2DtoDict(TypedDict):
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
    issuer: str
    subject: str
    subject_type: NotRequired[str | None]
    lifetime: int
    custom_claim_names: NotRequired[list[JwtClaimDtoDict] | None]
    vault_host: str
    tls: NotRequired[bool]
    port: int
    authentication_path: str
    namespace: NotRequired[str | None]
    role: NotRequired[str | None]
    forwarding_config: NotRequired[str | None]
    private_network_access: NotRequired[bool]
