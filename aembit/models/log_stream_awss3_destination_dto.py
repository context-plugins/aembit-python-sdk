from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class LogStreamAwss3DestinationDto(SdkBaseModel):
    """All Of LogStreamDTO, LogStreamAWSS3DestinationDTO."""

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
    id: Optional[int] = UNSET
    data_type: str = Field(alias="dataType")
    """Log Stream Data Type (e.g. AuditLogs, etc.)"""

    in_prog_transaction_count: Optional[int] = Field(default=UNSET, alias="inProgTransactionCount")
    """Log Stream In Progress Transaction Count"""

    completed_transaction_count: Optional[int] = Field(default=UNSET, alias="completedTransactionCount")
    """Log Stream Completed Transaction Count"""

    errored_transaction_count: Optional[int] = Field(default=UNSET, alias="erroredTransactionCount")
    """Log Stream Errored Transaction Count"""

    s3_bucket_region: str = Field(alias="s3BucketRegion")
    s3_bucket_name: str = Field(alias="s3BucketName")
    s3_path_prefix: OptionalNullable[str] = Field(default=UNSET, alias="s3PathPrefix")


class LogStreamAwss3DestinationDtoDict(TypedDict):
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
    id: NotRequired[int]
    data_type: str
    in_prog_transaction_count: NotRequired[int]
    completed_transaction_count: NotRequired[int]
    errored_transaction_count: NotRequired[int]
    s3_bucket_region: str
    s3_bucket_name: str
    s3_path_prefix: NotRequired[str | None]
