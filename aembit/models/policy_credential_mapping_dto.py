from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.policy_credential_provider_mapping_types_policy_credential_mapping_dto import (
    PolicyCredentialProviderMappingTypesPolicyCredentialMappingDtoOrStr,
)


class PolicyCredentialMappingDto(SdkBaseModel):
    """Access Policy Credential Mappings"""

    model_config = ConfigDict(extra="forbid")

    credential_provider_id: UUID = Field(alias="credentialProviderId")
    """CredentialProviderId"""

    mapping_type: PolicyCredentialProviderMappingTypesPolicyCredentialMappingDtoOrStr = Field(alias="mappingType")
    """Mapping Type"""

    access_key_id: OptionalNullable[str] = Field(default=UNSET, alias="accessKeyId")
    """AWS Access Key Id"""

    account_name: OptionalNullable[str] = Field(default=UNSET, alias="accountName")
    """Snowflake Username"""

    header_name: OptionalNullable[str] = Field(default=UNSET, alias="headerName")
    """Header Name"""

    header_value: OptionalNullable[str] = Field(default=UNSET, alias="headerValue")
    """Header Value"""

    httpbody_field_path: OptionalNullable[str] = Field(default=UNSET, alias="httpbodyFieldPath")
    """HttpBody Field Path"""

    httpbody_field_value: OptionalNullable[str] = Field(default=UNSET, alias="httpbodyFieldValue")
    """HttpBody Field Value"""


class PolicyCredentialMappingDtoDict(TypedDict):
    credential_provider_id: UUID
    mapping_type: PolicyCredentialProviderMappingTypesPolicyCredentialMappingDtoOrStr
    access_key_id: NotRequired[str | None]
    account_name: NotRequired[str | None]
    header_name: NotRequired[str | None]
    header_value: NotRequired[str | None]
    httpbody_field_path: NotRequired[str | None]
    httpbody_field_value: NotRequired[str | None]
