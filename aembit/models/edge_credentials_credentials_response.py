from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class EdgeCredentialsCredentialsResponse(SdkBaseModel):
    """Credential data returned by your configured Credential Provider"""

    model_config = ConfigDict(extra="forbid")

    api_key: OptionalNullable[str] = Field(default=UNSET, alias="apiKey")
    """API key credential for authenticating to target services"""

    token: OptionalNullable[str] = UNSET
    """Bearer token credential for authenticating to target services/ This field contains the result for:
    GoogleWorkloadIdentityFederation (GCP WIF Token), GitLab, GitHub, and generic JWT/OIDC credentials."""

    username: OptionalNullable[str] = UNSET
    """Username for basic authentication credentials"""

    password: OptionalNullable[str] = UNSET
    """Password for basic authentication credentials"""

    aws_access_key_id: OptionalNullable[str] = Field(default=UNSET, alias="awsAccessKeyId")
    """AWS access key ID for programmatic access"""

    aws_secret_access_key: OptionalNullable[str] = Field(default=UNSET, alias="awsSecretAccessKey")
    """AWS secret access key for programmatic access"""

    aws_session_token: OptionalNullable[str] = Field(default=UNSET, alias="awsSessionToken")
    """AWS session token for temporary credentials"""


class EdgeCredentialsCredentialsResponseDict(TypedDict):
    api_key: NotRequired[str | None]
    token: NotRequired[str | None]
    username: NotRequired[str | None]
    password: NotRequired[str | None]
    aws_access_key_id: NotRequired[str | None]
    aws_secret_access_key: NotRequired[str | None]
    aws_session_token: NotRequired[str | None]
