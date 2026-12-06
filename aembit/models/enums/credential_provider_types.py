from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderTypes(str, Enum):
    """Type of credential being requested from your configured Credential Provider. Note: Use 'OAuthToken' for Azure
    Entra ID, Microsoft, and generic OAuth2 providers."""

    UNKNOWN = "Unknown"
    API_KEY = "ApiKey"
    USERNAME_PASSWORD = "UsernamePassword"
    GOOGLE_WORKLOAD_IDENTITY_FEDERATION = "GoogleWorkloadIdentityFederation"
    O_AUTH_TOKEN = "OAuthToken"
    AWS_STS_FEDERATION = "AwsStsFederation"
    X509_SVID = "X509Svid"

    __str__ = str.__str__


CredentialProviderTypesOrStr: TypeAlias = Annotated[
    CredentialProviderTypes | str, open_enum_validator(CredentialProviderTypes)
]
