from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_metada_aembit_dto import RequestMetadaAembitDto, RequestMetadaAembitDtoDict
from .request_metada_aws_dto import RequestMetadaAwsDto, RequestMetadaAwsDtoDict
from .request_metada_azure_dto import RequestMetadaAzureDto, RequestMetadaAzureDtoDict
from .request_metada_gcp_dto import RequestMetadaGcpDto, RequestMetadaGcpDtoDict
from .request_metada_github_dto import RequestMetadaGithubDto, RequestMetadaGithubDtoDict
from .request_metada_gitlab_dto import RequestMetadaGitlabDto, RequestMetadaGitlabDtoDict
from .request_metada_host_dto import RequestMetadaHostDto, RequestMetadaHostDtoDict
from .request_metada_kubernetes_dto import RequestMetadaKubernetesDto, RequestMetadaKubernetesDtoDict
from .request_metada_network_dto import RequestMetadaNetworkDto, RequestMetadaNetworkDtoDict
from .request_metada_o_auth_dto import RequestMetadaOAuthDto, RequestMetadaOAuthDtoDict
from .request_metada_process_dto import RequestMetadaProcessDto, RequestMetadaProcessDtoDict
from .request_metada_terraform_dto import RequestMetadaTerraformDto, RequestMetadaTerraformDtoDict
from .request_metadata_oidc_dto import RequestMetadataOidcDto, RequestMetadataOidcDtoDict


class AuthorizationEventEnvironmentDataDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    network: Optional[RequestMetadaNetworkDto] = UNSET
    host: Optional[RequestMetadaHostDto] = UNSET
    process: Optional[RequestMetadaProcessDto] = UNSET
    aembit: Optional[RequestMetadaAembitDto] = UNSET
    aws: Optional[RequestMetadaAwsDto] = UNSET
    gcp: Optional[RequestMetadaGcpDto] = UNSET
    azure: Optional[RequestMetadaAzureDto] = UNSET
    kubernetes: Optional[RequestMetadaKubernetesDto] = UNSET
    gitlab: Optional[RequestMetadaGitlabDto] = UNSET
    github: Optional[RequestMetadaGithubDto] = UNSET
    oidc: Optional[RequestMetadataOidcDto] = UNSET
    terraform: Optional[RequestMetadaTerraformDto] = UNSET
    oauth: Optional[RequestMetadaOAuthDto] = UNSET


class AuthorizationEventEnvironmentDataDtoDict(TypedDict):
    network: NotRequired[RequestMetadaNetworkDtoDict]
    host: NotRequired[RequestMetadaHostDtoDict]
    process: NotRequired[RequestMetadaProcessDtoDict]
    aembit: NotRequired[RequestMetadaAembitDtoDict]
    aws: NotRequired[RequestMetadaAwsDtoDict]
    gcp: NotRequired[RequestMetadaGcpDtoDict]
    azure: NotRequired[RequestMetadaAzureDtoDict]
    kubernetes: NotRequired[RequestMetadaKubernetesDtoDict]
    gitlab: NotRequired[RequestMetadaGitlabDtoDict]
    github: NotRequired[RequestMetadaGithubDtoDict]
    oidc: NotRequired[RequestMetadataOidcDtoDict]
    terraform: NotRequired[RequestMetadaTerraformDtoDict]
    oauth: NotRequired[RequestMetadaOAuthDtoDict]
