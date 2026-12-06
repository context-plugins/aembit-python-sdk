from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..aws_iam_role_cpi_dto import AwsIamRoleCpiDto, AwsIamRoleCpiDtoDict
from ..azure_entra_federation_credential_provider_integration_dto import (
    AzureEntraFederationCredentialProviderIntegrationDto,
    AzureEntraFederationCredentialProviderIntegrationDtoDict,
)
from ..git_lab_credential_provider_integration_dto import (
    GitLabCredentialProviderIntegrationDto,
    GitLabCredentialProviderIntegrationDtoDict,
)

CredentialProviderIntegrationDto: TypeAlias = Annotated[
    (
        Annotated[AzureEntraFederationCredentialProviderIntegrationDto, Tag("AzureEntraFederation")]
        | Annotated[AwsIamRoleCpiDto, Tag("AwsIamRole")]
        | Annotated[GitLabCredentialProviderIntegrationDto, Tag("GitLab")]
        | Unknown
    ),
    WireDiscriminator("type"),
]
"""Individual Credential Provider Integration"""

CredentialProviderIntegrationDtoDict: TypeAlias = (
    AzureEntraFederationCredentialProviderIntegrationDtoDict
    | AwsIamRoleCpiDtoDict
    | GitLabCredentialProviderIntegrationDtoDict
)
