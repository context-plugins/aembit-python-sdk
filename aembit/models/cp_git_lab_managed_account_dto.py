from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class CpGitLabManagedAccountDto(SdkBaseModel):
    """All Of CredentialProviderV2DTO, CPGitLabManagedAccountDTO."""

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

    group_ids: OptionalNullable[str] = Field(default=UNSET, alias="groupIds")
    """Comma separated list of GitLab Group Identifiers or Paths"""

    project_ids: OptionalNullable[str] = Field(default=UNSET, alias="projectIds")
    """Comma separated list of GitLab Project Identifiers or Paths"""

    access_level: int = Field(alias="accessLevel")
    """Access level code to use while assigning Managed Service Account to a group or a project"""

    lifetime_in_seconds: int = Field(alias="lifetimeInSeconds")
    """Lifetime (in seconds) of a Personal Access Token of the Managed Service Account"""

    scope: str
    """A space separated list of scopes to be specified when requesting a Personal Access Token of a Managed Service
    Account"""

    user_id: Optional[int] = Field(default=UNSET, alias="userId")
    """GitLab user ID of the Managed Service Account."""

    username: OptionalNullable[str] = UNSET
    """GitLab username of the Managed Service Account."""

    token_sensitive_data_id: Optional[UUID] = Field(default=UNSET, alias="tokenSensitiveDataId")
    token_id: OptionalNullable[str] = Field(default=UNSET, alias="tokenId")
    token_expiration: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="tokenExpiration")
    """Expiration timestamp of the Personal Access Token of the Managed Service Account."""

    last_operation_timestamp: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastOperationTimestamp")
    """Timestamp of the latest operation performed with the Personal Access Token of the Managed Service Account."""

    status: OptionalNullable[str] = UNSET
    """Status of the Personal Access Token of the Managed Service Account."""

    error_message: OptionalNullable[str] = Field(default=UNSET, alias="errorMessage")
    """Contains an error message related to the last unsuccessful operation using the Personal Access Token of the
    Managed Service Account."""

    credential_provider_integration_external_id: Optional[UUID] = Field(
        default=UNSET, alias="credentialProviderIntegrationExternalId"
    )
    """ID of the Credential Provider Integration with which this Managed GitLab Account Credential Provider is
    associated"""


class CpGitLabManagedAccountDtoDict(TypedDict):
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
    group_ids: NotRequired[str | None]
    project_ids: NotRequired[str | None]
    access_level: int
    lifetime_in_seconds: int
    scope: str
    user_id: NotRequired[int]
    username: NotRequired[str | None]
    token_sensitive_data_id: NotRequired[UUID]
    token_id: NotRequired[str | None]
    token_expiration: NotRequired[RFC3339DateTime | None]
    last_operation_timestamp: NotRequired[RFC3339DateTime | None]
    status: NotRequired[str | None]
    error_message: NotRequired[str | None]
    credential_provider_integration_external_id: NotRequired[UUID]
