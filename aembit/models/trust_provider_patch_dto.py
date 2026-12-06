from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .public_key_validation_dto import PublicKeyValidationDto, PublicKeyValidationDtoDict
from .tag_dto import TagDto, TagDtoDict
from .trust_provider_match_rule_dto import TrustProviderMatchRuleDto, TrustProviderMatchRuleDtoDict


class TrustProviderPatchDto(SdkBaseModel):
    """Patch request for an individual Trust Provider"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """New Name for the identified entity"""

    description: OptionalNullable[str] = UNSET
    """New Description for the identified entity"""

    is_active: OptionalNullable[bool] = Field(default=UNSET, alias="isActive")
    """New Status for the identified entity"""

    tags: OptionalNullable[list[TagDto]] = UNSET
    """New Tags for the identified entity"""

    provider: OptionalNullable[str] = UNSET
    """Trust Provider Type"""

    match_rules: OptionalNullable[list[TrustProviderMatchRuleDto]] = Field(default=UNSET, alias="matchRules")
    """Trust Provider Match Rules"""

    oidc_url: OptionalNullable[str] = Field(default=UNSET, alias="oidcUrl")
    """OIDC URL to use for retrieving JWKS Public Keys"""

    pem_type: OptionalNullable[str] = Field(default=UNSET, alias="pemType")
    """PEM Input Type"""

    certificate: OptionalNullable[str] = UNSET
    """Trust Provider Certificate or Public Key for cryptographic attestation"""

    jwks: OptionalNullable[str] = UNSET
    """Jwks Content for cryptographic attestation"""

    symmetric_key: OptionalNullable[str] = Field(default=UNSET, alias="symmetricKey")
    """Symmetric Key"""

    public_key_validation: Optional[PublicKeyValidationDto] = Field(default=UNSET, alias="publicKeyValidation")
    """Response to a request for Public Key Validation"""

    metadata_url: OptionalNullable[str] = Field(default=UNSET, alias="metadataUrl")
    """Metadata URL of the remote SSO Identity Provider"""

    metadata_xml: OptionalNullable[str] = Field(default=UNSET, alias="metadataXml")
    """Metadata XML content of the remote SSO Identity Provider"""


class TrustProviderPatchDtoDict(TypedDict):
    name: NotRequired[str | None]
    description: NotRequired[str | None]
    is_active: NotRequired[bool | None]
    tags: NotRequired[list[TagDtoDict] | None]
    provider: NotRequired[str | None]
    match_rules: NotRequired[list[TrustProviderMatchRuleDtoDict] | None]
    oidc_url: NotRequired[str | None]
    pem_type: NotRequired[str | None]
    certificate: NotRequired[str | None]
    jwks: NotRequired[str | None]
    symmetric_key: NotRequired[str | None]
    public_key_validation: NotRequired[PublicKeyValidationDtoDict]
    metadata_url: NotRequired[str | None]
    metadata_xml: NotRequired[str | None]
