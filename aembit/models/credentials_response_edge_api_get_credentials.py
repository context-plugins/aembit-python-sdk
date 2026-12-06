from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .edge_credentials_credentials_response import (
    EdgeCredentialsCredentialsResponse,
    EdgeCredentialsCredentialsResponseDict,
)
from .enums.credential_provider_types_credentials_response import CredentialProviderTypesCredentialsResponseOrStr


class CredentialsResponseEdgeApiGetCredentials(SdkBaseModel):
    """Response containing credentials that a Client Workload requests with expiration details"""

    model_config = ConfigDict(extra="forbid")

    credential_type: Optional[CredentialProviderTypesCredentialsResponseOrStr] = Field(
        default=UNSET, alias="credentialType"
    )
    """Type of credential returned by your configured Credential Provider"""

    expires_at: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """Token expiration time in ISO 8601 format, null for non-expiring credentials"""

    data: Optional[EdgeCredentialsCredentialsResponse] = UNSET
    """Credential data returned by your configured Credential Provider"""


class CredentialsResponseEdgeApiGetCredentialsDict(TypedDict):
    credential_type: NotRequired[CredentialProviderTypesCredentialsResponseOrStr]
    expires_at: NotRequired[RFC3339DateTime | None]
    data: NotRequired[EdgeCredentialsCredentialsResponseDict]
