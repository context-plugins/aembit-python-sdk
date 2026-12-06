from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .access_condition_dto import AccessConditionDto, AccessConditionDtoDict
from .client_workload_external_dto_policy_external_dto import (
    ClientWorkloadExternalDtoPolicyExternalDto,
    ClientWorkloadExternalDtoPolicyExternalDtoDict,
)
from .credential_provider_dto_policy_external_dto import (
    CredentialProviderDtoPolicyExternalDto,
    CredentialProviderDtoPolicyExternalDtoDict,
)
from .policy_note_dto import PolicyNoteDto, PolicyNoteDtoDict
from .server_workload_external_dto_policy_external_dto import (
    ServerWorkloadExternalDtoPolicyExternalDto,
    ServerWorkloadExternalDtoPolicyExternalDtoDict,
)
from .tag_dto import TagDto, TagDtoDict
from .trust_provider_dto import TrustProviderDto, TrustProviderDtoDict
from .unions.content_security import ContentSecurity, ContentSecurityDict


class PolicyExternalDto(SdkBaseModel):
    """Individual Access Policy"""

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

    client_workload: Optional[ClientWorkloadExternalDtoPolicyExternalDto] = Field(default=UNSET, alias="clientWorkload")
    """Details of the Client Workload associated with this Access Policy"""

    trust_providers: OptionalNullable[list[TrustProviderDto]] = Field(default=UNSET, alias="trustProviders")
    """Details of the Trust Providers associated with this Access Policy"""

    access_conditions: OptionalNullable[list[AccessConditionDto]] = Field(default=UNSET, alias="accessConditions")
    """Details of the Access Conditions associated with this Access Policy"""

    content_security: OptionalNullable[list[ContentSecurity]] = Field(default=UNSET, alias="contentSecurity")
    """Details of the Content Security associated with this Access Policy"""

    credential_provider: Optional[CredentialProviderDtoPolicyExternalDto] = Field(
        default=UNSET, alias="credentialProvider"
    )
    """Credential Provider associated with this Access Policy"""

    server_workload: Optional[ServerWorkloadExternalDtoPolicyExternalDto] = Field(default=UNSET, alias="serverWorkload")
    """Details of the Server Workload associated with this Access Policy"""

    policy_notes: OptionalNullable[list[PolicyNoteDto]] = Field(default=UNSET, alias="policyNotes")
    """Policy Notes for this Access Policy"""


class PolicyExternalDtoDict(TypedDict):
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
    client_workload: NotRequired[ClientWorkloadExternalDtoPolicyExternalDtoDict]
    trust_providers: NotRequired[list[TrustProviderDtoDict] | None]
    access_conditions: NotRequired[list[AccessConditionDtoDict] | None]
    content_security: NotRequired[list[ContentSecurityDict] | None]
    credential_provider: NotRequired[CredentialProviderDtoPolicyExternalDtoDict]
    server_workload: NotRequired[ServerWorkloadExternalDtoPolicyExternalDtoDict]
    policy_notes: NotRequired[list[PolicyNoteDtoDict] | None]
