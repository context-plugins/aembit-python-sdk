from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderIntegrationType(str, Enum):
    GIT_LAB = "GitLab"
    AWS_IAM_ROLE = "AwsIamRole"
    AZURE_ENTRA_FEDERATION = "AzureEntraFederation"

    __str__ = str.__str__


CredentialProviderIntegrationTypeOrStr: TypeAlias = Annotated[
    CredentialProviderIntegrationType | str, open_enum_validator(CredentialProviderIntegrationType)
]
