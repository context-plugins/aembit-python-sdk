from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class AwsIamRoleCpiDto(SdkBaseModel):
    """All Of CredentialProviderIntegrationDTO, AwsIamRoleCpiDTO."""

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
    role_arn: str = Field(alias="roleArn")
    """ARN of the AWS IAM Role to assume for access"""

    lifetime_in_seconds: Optional[int] = Field(default=UNSET, alias="lifetimeInSeconds")
    """Lifetime of the access credentials in seconds, default is 3600 seconds (1 hour)"""

    fetch_secret_arns: Optional[bool] = Field(default=UNSET, alias="fetchSecretArns")
    """Indicates whether to fetch and populate the ARNs of secrets on AWS Secrets Manager Value Credential Provider
    UI"""


class AwsIamRoleCpiDtoDict(TypedDict):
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
    role_arn: str
    lifetime_in_seconds: NotRequired[int]
    fetch_secret_arns: NotRequired[bool]
