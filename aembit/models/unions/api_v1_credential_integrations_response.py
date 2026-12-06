from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..aws_iam_role_cpi_dto import AwsIamRoleCpiDto, AwsIamRoleCpiDtoDict
from ..azure_entra_federation_credential_provider_integration_dto import (
    AzureEntraFederationCredentialProviderIntegrationDto,
    AzureEntraFederationCredentialProviderIntegrationDtoDict,
)
from ..git_lab_credential_provider_integration_dto import (
    GitLabCredentialProviderIntegrationDto,
    GitLabCredentialProviderIntegrationDtoDict,
)
from .credential_provider_integration_dto import CredentialProviderIntegrationDto, CredentialProviderIntegrationDtoDict

ApiV1CredentialIntegrationsResponse: TypeAlias = Annotated[
    (
        AzureEntraFederationCredentialProviderIntegrationDto
        | GitLabCredentialProviderIntegrationDto
        | AwsIamRoleCpiDto
        | CredentialProviderIntegrationDto
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]
"""Individual Credential Provider Integration"""

ApiV1CredentialIntegrationsResponseDict: TypeAlias = (
    AzureEntraFederationCredentialProviderIntegrationDtoDict
    | GitLabCredentialProviderIntegrationDtoDict
    | AwsIamRoleCpiDtoDict
    | CredentialProviderIntegrationDtoDict
)
