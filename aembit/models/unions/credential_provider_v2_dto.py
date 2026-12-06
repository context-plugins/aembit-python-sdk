from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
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

CredentialProviderV2Dto: TypeAlias = Annotated[
    (
        Annotated[CpGitLabManagedAccountDto, Tag("gitlab-managed-account")]
        | Annotated[CpTypeOAuth2ClientCredentialsUiv2Dto, Tag("oauth-client-credential")]
        | Annotated[CpTypeAembitAccessTokenV2Dto, Tag("aembit-access-token")]
        | Annotated[CpTypeAzureKeyVaultValueDto, Tag("azure-key-vault-value")]
        | Annotated[CpTypeGoogleWorkflowIdFederationV2Dto, Tag("gcp-identity-federation")]
        | Annotated[CpTypeVaultClientTokenV2Dto, Tag("vaultClientToken")]
        | Annotated[CpTypeClaudeWifV2Dto, Tag("claude-wif")]
        | Annotated[CpTypeOAuth2AuthorizationCodeUiv2Dto, Tag("oauth-authorization-code")]
        | Annotated[CpTypeJwtTokenV2Dto, Tag("signed-jwt")]
        | Annotated[CpTypeUsernamePasswordUiv2Dto, Tag("username-password")]
        | Annotated[CpTypeOpenAiWifV2Dto, Tag("openai-wif")]
        | Annotated[CpAwsStsV2Dto, Tag("aws-sts-oidc")]
        | Annotated[CpTypeApiKeyUiv2Dto, Tag("apikey")]
        | Annotated[CpTypeAzureEntraFederationV2Dto, Tag("azure-entra-federation")]
        | Unknown
    ),
    WireDiscriminator("type"),
]

CredentialProviderV2DtoDict: TypeAlias = (
    CpGitLabManagedAccountDtoDict
    | CpTypeOAuth2ClientCredentialsUiv2DtoDict
    | CpTypeAembitAccessTokenV2DtoDict
    | CpTypeAzureKeyVaultValueDtoDict
    | CpTypeGoogleWorkflowIdFederationV2DtoDict
    | CpTypeVaultClientTokenV2DtoDict
    | CpTypeClaudeWifV2DtoDict
    | CpTypeOAuth2AuthorizationCodeUiv2DtoDict
    | CpTypeJwtTokenV2DtoDict
    | CpTypeUsernamePasswordUiv2DtoDict
    | CpTypeOpenAiWifV2DtoDict
    | CpAwsStsV2DtoDict
    | CpTypeApiKeyUiv2DtoDict
    | CpTypeAzureEntraFederationV2DtoDict
)
