from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..cp_aws_sts_v2_dto import CpAwsStsV2Dto, CpAwsStsV2DtoDict
from ..cp_git_lab_managed_account_dto import CpGitLabManagedAccountDto, CpGitLabManagedAccountDtoDict
from ..cp_type_aembit_access_token_v2_dto import CpTypeAembitAccessTokenV2Dto, CpTypeAembitAccessTokenV2DtoDict
from ..cp_type_api_key_uiv2_dto import CpTypeApiKeyUiv2Dto, CpTypeApiKeyUiv2DtoDict
from ..cp_type_azure_entra_federation_v2_dto import CpTypeAzureEntraFederationV2Dto, CpTypeAzureEntraFederationV2DtoDict
from ..cp_type_azure_key_vault_value_dto import CpTypeAzureKeyVaultValueDto, CpTypeAzureKeyVaultValueDtoDict
from ..cp_type_claude_wif_v2_dto import CpTypeClaudeWifV2Dto, CpTypeClaudeWifV2DtoDict
from ..cp_type_google_workflow_id_federation_v2_dto import (
    CpTypeGoogleWorkflowIdFederationV2Dto,
    CpTypeGoogleWorkflowIdFederationV2DtoDict,
)
from ..cp_type_jwt_token_v2_dto import CpTypeJwtTokenV2Dto, CpTypeJwtTokenV2DtoDict
from ..cp_type_o_auth2_authorization_code_uiv2_dto import (
    CpTypeOAuth2AuthorizationCodeUiv2Dto,
    CpTypeOAuth2AuthorizationCodeUiv2DtoDict,
)
from ..cp_type_o_auth2_client_credentials_uiv2_dto import (
    CpTypeOAuth2ClientCredentialsUiv2Dto,
    CpTypeOAuth2ClientCredentialsUiv2DtoDict,
)
from ..cp_type_open_ai_wif_v2_dto import CpTypeOpenAiWifV2Dto, CpTypeOpenAiWifV2DtoDict
from ..cp_type_username_password_uiv2_dto import CpTypeUsernamePasswordUiv2Dto, CpTypeUsernamePasswordUiv2DtoDict
from ..cp_type_vault_client_token_v2_dto import CpTypeVaultClientTokenV2Dto, CpTypeVaultClientTokenV2DtoDict
from .credential_provider_v2_dto import CredentialProviderV2Dto, CredentialProviderV2DtoDict

ApiV2CredentialProvidersResponse: TypeAlias = Annotated[
    (
        CpTypeVaultClientTokenV2Dto
        | CpTypeAzureEntraFederationV2Dto
        | CpTypeJwtTokenV2Dto
        | CpTypeClaudeWifV2Dto
        | CpTypeOAuth2AuthorizationCodeUiv2Dto
        | CpTypeAembitAccessTokenV2Dto
        | CpGitLabManagedAccountDto
        | CpTypeGoogleWorkflowIdFederationV2Dto
        | CpTypeOAuth2ClientCredentialsUiv2Dto
        | CpTypeOpenAiWifV2Dto
        | CpTypeUsernamePasswordUiv2Dto
        | CpTypeApiKeyUiv2Dto
        | CpAwsStsV2Dto
        | CpTypeAzureKeyVaultValueDto
        | CredentialProviderV2Dto
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

ApiV2CredentialProvidersResponseDict: TypeAlias = (
    CpTypeVaultClientTokenV2DtoDict
    | CpTypeAzureEntraFederationV2DtoDict
    | CpTypeJwtTokenV2DtoDict
    | CpTypeClaudeWifV2DtoDict
    | CpTypeOAuth2AuthorizationCodeUiv2DtoDict
    | CpTypeAembitAccessTokenV2DtoDict
    | CpGitLabManagedAccountDtoDict
    | CpTypeGoogleWorkflowIdFederationV2DtoDict
    | CpTypeOAuth2ClientCredentialsUiv2DtoDict
    | CpTypeOpenAiWifV2DtoDict
    | CpTypeUsernamePasswordUiv2DtoDict
    | CpTypeApiKeyUiv2DtoDict
    | CpAwsStsV2DtoDict
    | CpTypeAzureKeyVaultValueDtoDict
    | CredentialProviderV2DtoDict
)
