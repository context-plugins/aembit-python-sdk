from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .aws_dto import AwsDto, AwsDtoDict
from .azure_attestation_dto import AzureAttestationDto, AzureAttestationDtoDict
from .gcp_attestation_dto import GcpAttestationDto, GcpAttestationDtoDict
from .host_dto import HostDto, HostDtoDict
from .identity_token_attestation_dto import IdentityTokenAttestationDto, IdentityTokenAttestationDtoDict
from .k8_s_dto import K8SDto, K8SDtoDict
from .os_dto import OsDto, OsDtoDict


class ClientWorkloadDetailsCredentialsRequest(SdkBaseModel):
    """Identity and attestation details for the client workload requesting credentials. Populate this object with the
    same workload identity context used for /edge/v1/auth, including any platform-specific attestation fields required
    for that workload type (for example, Kubernetes service account token, OIDC identity token, or cloud instance
    attestation data). These fields are evaluated as part of access policy matching for the credentials request."""

    model_config = ConfigDict(extra="forbid")

    source_ip: OptionalNullable[str] = Field(default=UNSET, alias="sourceIP")
    """IP address of the requesting Client Workload"""

    aws: Optional[AwsDto] = UNSET
    """AWS-specific attestation data for Client Workload identification"""

    azure: Optional[AzureAttestationDto] = UNSET
    """Azure-specific attestation data for Client Workload identification"""

    gcp: Optional[GcpAttestationDto] = UNSET
    """GCP-specific attestation data for Client Workload identification"""

    os: Optional[OsDto] = UNSET
    """Operating system environment information for Client Workload attestation"""

    k8s: Optional[K8SDto] = UNSET
    """Kubernetes-specific attestation data for Kubernetes pod identification"""

    host: Optional[HostDto] = UNSET
    """Host system information for Client Workload attestation"""

    github: Optional[IdentityTokenAttestationDto] = UNSET
    """JWT-based identity token attestation for CI/CD platforms"""

    terraform: Optional[IdentityTokenAttestationDto] = UNSET
    """JWT-based identity token attestation for CI/CD platforms"""

    gitlab: Optional[IdentityTokenAttestationDto] = UNSET
    """JWT-based identity token attestation for CI/CD platforms"""

    oidc: Optional[IdentityTokenAttestationDto] = UNSET
    """JWT-based identity token attestation for CI/CD platforms"""


class ClientWorkloadDetailsCredentialsRequestDict(TypedDict):
    source_ip: NotRequired[str | None]
    aws: NotRequired[AwsDtoDict]
    azure: NotRequired[AzureAttestationDtoDict]
    gcp: NotRequired[GcpAttestationDtoDict]
    os: NotRequired[OsDtoDict]
    k8s: NotRequired[K8SDtoDict]
    host: NotRequired[HostDtoDict]
    github: NotRequired[IdentityTokenAttestationDtoDict]
    terraform: NotRequired[IdentityTokenAttestationDtoDict]
    gitlab: NotRequired[IdentityTokenAttestationDtoDict]
    oidc: NotRequired[IdentityTokenAttestationDtoDict]
