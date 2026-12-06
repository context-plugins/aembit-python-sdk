from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .client_workload_details_credentials_request import (
    ClientWorkloadDetailsCredentialsRequest,
    ClientWorkloadDetailsCredentialsRequestDict,
)
from .connection_metadata_credentials_request import (
    ConnectionMetadataCredentialsRequest,
    ConnectionMetadataCredentialsRequestDict,
)
from .enums.credential_provider_types_credentials_request import CredentialProviderTypesCredentialsRequestOrStr
from .server_workload_details_credentials_request import (
    ServerWorkloadDetailsCredentialsRequest,
    ServerWorkloadDetailsCredentialsRequestDict,
)


class CredentialsRequest(SdkBaseModel):
    """Request payload for retrieving credentials for a Client Workload"""

    model_config = ConfigDict(extra="forbid")

    client: ClientWorkloadDetailsCredentialsRequest
    """Identity and attestation details for the client workload requesting credentials. Populate this object with the
    same workload identity context used for /edge/v1/auth, including any platform-specific attestation fields required
    for that workload type (for example, Kubernetes service account token, OIDC identity token, or cloud instance
    attestation data). These fields are evaluated as part of access policy matching for the credentials request."""

    server: ServerWorkloadDetailsCredentialsRequest
    """Target resource details for which the credential is being requested."""

    credential_type: CredentialProviderTypesCredentialsRequestOrStr = Field(alias="credentialType")
    """Type of credential being requested from your configured Credential Provider"""

    connection_metadata: Optional[ConnectionMetadataCredentialsRequest] = Field(
        default=UNSET, alias="connectionMetadata"
    )
    """Filter values to be used if your access policy is configured with multiple credential providers"""

    cert_signing_request: OptionalNullable[str] = Field(default=UNSET, alias="certSigningRequest")


class CredentialsRequestDict(TypedDict):
    client: ClientWorkloadDetailsCredentialsRequestDict
    server: ServerWorkloadDetailsCredentialsRequestDict
    credential_type: CredentialProviderTypesCredentialsRequestOrStr
    connection_metadata: NotRequired[ConnectionMetadataCredentialsRequestDict]
    cert_signing_request: NotRequired[str | None]
