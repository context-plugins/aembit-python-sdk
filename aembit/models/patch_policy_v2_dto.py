from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .policy_credential_mapping_dto import PolicyCredentialMappingDto, PolicyCredentialMappingDtoDict
from .tag_dto import TagDto, TagDtoDict


class PatchPolicyV2Dto(SdkBaseModel):
    """Patch request for an Access Policy"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """New Name for the identified entity"""

    description: OptionalNullable[str] = UNSET
    """New Description for the identified entity"""

    is_active: OptionalNullable[bool] = Field(default=UNSET, alias="isActive")
    """New Status for the identified entity"""

    tags: OptionalNullable[list[TagDto]] = UNSET
    """New Tags for the identified entity"""

    client_workload: Optional[UUID] = Field(default=UNSET, alias="clientWorkload")
    """Client Workload associated with this Access Policy"""

    server_workload: Optional[UUID] = Field(default=UNSET, alias="serverWorkload")
    """Server Workload associated with this Access Policy"""

    credential_providers: OptionalNullable[list[PolicyCredentialMappingDto]] = Field(
        default=UNSET, alias="credentialProviders"
    )
    """Credential Providers associated with this Access Policy"""

    trust_providers: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="trustProviders")
    """Trust Providers associated with this Access Policy"""

    access_conditions: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="accessConditions")
    """Access Conditions associated with this Access Policy"""

    content_security: OptionalNullable[list[UUID]] = Field(default=UNSET, alias="contentSecurity")
    """Content Security associated with this Access Policy"""


class PatchPolicyV2DtoDict(TypedDict):
    name: NotRequired[str | None]
    description: NotRequired[str | None]
    is_active: NotRequired[bool | None]
    tags: NotRequired[list[TagDtoDict] | None]
    client_workload: NotRequired[UUID]
    server_workload: NotRequired[UUID]
    credential_providers: NotRequired[list[PolicyCredentialMappingDtoDict] | None]
    trust_providers: NotRequired[list[UUID] | None]
    access_conditions: NotRequired[list[UUID] | None]
    content_security: NotRequired[list[UUID] | None]
