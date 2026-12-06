from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .public_key_validation_dto import PublicKeyValidationDto, PublicKeyValidationDtoDict
from .tag_dto import TagDto, TagDtoDict
from .trust_provider_match_rule_dto import TrustProviderMatchRuleDto, TrustProviderMatchRuleDtoDict


class TrustProviderDtoAgentControllerDto(SdkBaseModel):
    """Trust Provider of the Agent Controller used for attested authentication"""

    model_config = ConfigDict(extra="forbid")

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

    id: Optional[int] = UNSET
    """Trust Provider Id"""

    provider: str
    """Trust Provider Type"""

    match_rules: OptionalNullable[list[TrustProviderMatchRuleDto]] = Field(default=UNSET, alias="matchRules")
    """Trust Provider Match Rules"""

    certificate: OptionalNullable[str] = UNSET
    """Trust Provider Certificate or Public Key for cryptographic attestation"""

    jwks: OptionalNullable[str] = UNSET
    """Jwks Content for cryptographic attestation"""

    public_key_validation: Optional[PublicKeyValidationDto] = Field(default=UNSET, alias="publicKeyValidation")
    """Response to a request for Public Key Validation"""

    oidc_url: OptionalNullable[str] = Field(default=UNSET, alias="oidcUrl")
    """OIDC URL to use for retrieving JWKS Public Keys"""

    pem_type: OptionalNullable[str] = Field(default=UNSET, alias="pemType")
    """PEM Input Type"""

    access_policy_count: Optional[int] = Field(default=UNSET, alias="accessPolicyCount")
    """Access Policies associated with this Trust Provider"""

    agent_controllers_count: Optional[int] = Field(default=UNSET, alias="agentControllersCount")
    """Agent Controllers associated with this Trust Provider"""

    agent_controller_ids: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="agentControllerIds")
    """Agent Controller IDs associated with this Trust Provider"""

    is_aembit_tenant_oidc_token: Optional[bool] = Field(default=UNSET, alias="isAembitTenantOidcToken")
    metadata_url: OptionalNullable[str] = Field(default=UNSET, alias="metadataUrl")
    """Metadata URL of the remote SSO Identity Provider"""

    metadata_xml: OptionalNullable[str] = Field(default=UNSET, alias="metadataXml")
    """Metadata XML content of the remote SSO Identity Provider"""


class TrustProviderDtoAgentControllerDtoDict(TypedDict):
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
    id: NotRequired[int]
    provider: str
    match_rules: NotRequired[list[TrustProviderMatchRuleDtoDict] | None]
    certificate: NotRequired[str | None]
    jwks: NotRequired[str | None]
    public_key_validation: NotRequired[PublicKeyValidationDtoDict]
    oidc_url: NotRequired[str | None]
    pem_type: NotRequired[str | None]
    access_policy_count: NotRequired[int]
    agent_controllers_count: NotRequired[int]
    agent_controller_ids: NotRequired[list[UUID] | None]
    is_aembit_tenant_oidc_token: NotRequired[bool]
    metadata_url: NotRequired[str | None]
    metadata_xml: NotRequired[str | None]
