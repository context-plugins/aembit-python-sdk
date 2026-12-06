from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ConnectionMetadataCredentialsRequest(SdkBaseModel):
    """Filter values to be used if your access policy is configured with multiple credential providers"""

    model_config = ConfigDict(extra="forbid")

    account_name: OptionalNullable[str] = Field(default=UNSET, alias="accountName")
    """The Snowflake username to filter on"""

    access_key_id: OptionalNullable[str] = Field(default=UNSET, alias="accessKeyId")
    """The AWS access key ID to filter on"""

    header_name: OptionalNullable[str] = Field(default=UNSET, alias="headerName")
    """The Header Name to filter on"""

    header_value: OptionalNullable[str] = Field(default=UNSET, alias="headerValue")
    """The Header Value to filter on"""

    http_body_field_path: OptionalNullable[str] = Field(default=UNSET, alias="httpBodyFieldPath")
    """The HTTP Body Field Path to filter on"""

    http_body_field_value: OptionalNullable[str] = Field(default=UNSET, alias="httpBodyFieldValue")
    """The HTTP Body Field Value to filter on"""


class ConnectionMetadataCredentialsRequestDict(TypedDict):
    account_name: NotRequired[str | None]
    access_key_id: NotRequired[str | None]
    header_name: NotRequired[str | None]
    header_value: NotRequired[str | None]
    http_body_field_path: NotRequired[str | None]
    http_body_field_value: NotRequired[str | None]
