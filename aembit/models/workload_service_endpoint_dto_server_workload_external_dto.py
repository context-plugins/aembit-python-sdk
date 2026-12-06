from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .string_string_key_value_pair import StringStringKeyValuePair, StringStringKeyValuePairDict
from .workload_service_authentication_dto_workload_service_endpoint_dto import (
    WorkloadServiceAuthenticationDtoWorkloadServiceEndpointDto,
    WorkloadServiceAuthenticationDtoWorkloadServiceEndpointDtoDict,
)


class WorkloadServiceEndpointDtoServerWorkloadExternalDto(SdkBaseModel):
    """Service Endpoint of the Server Workload"""

    model_config = ConfigDict(extra="forbid")

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """External ID of the Service Endpoint"""

    id: Optional[int] = UNSET
    """ID of the Service Endpoint"""

    host: str
    """Hostname or IP Address"""

    app_protocol: str = Field(alias="appProtocol")
    """Application Protocol"""

    transport_protocol: str = Field(alias="transportProtocol")
    """Transport Protocol (e.g. TCP)"""

    requested_port: int = Field(alias="requestedPort")
    """The target port as specified by the Client Workload"""

    requested_tls: bool = Field(alias="requestedTls")
    """The TLS encryption configuration of the Client Workload"""

    port: int
    """The target port to which the Agent/Proxy will communicate"""

    tls: bool
    """The TLS encryption configuration which will be used by the Agent/Proxy"""

    workload_service_authentication: Optional[WorkloadServiceAuthenticationDtoWorkloadServiceEndpointDto] = Field(
        default=UNSET, alias="workloadServiceAuthentication"
    )
    """Authentication configuration"""

    tls_verification: str = Field(alias="tlsVerification")
    """TLS Verification configuration for the Agent/Proxy to Server Workload connection"""

    url_path: OptionalNullable[str] = Field(default=UNSET, alias="urlPath")
    """URL Path configuration for the Client Workload to Server Workload request"""

    http_headers: OptionalNullable[list[StringStringKeyValuePair]] = Field(default=UNSET, alias="httpHeaders")
    """Static HTTP Headers to include for transmission to the Server Workload"""


class WorkloadServiceEndpointDtoServerWorkloadExternalDtoDict(TypedDict):
    external_id: NotRequired[str | None]
    id: NotRequired[int]
    host: str
    app_protocol: str
    transport_protocol: str
    requested_port: int
    requested_tls: bool
    port: int
    tls: bool
    workload_service_authentication: NotRequired[WorkloadServiceAuthenticationDtoWorkloadServiceEndpointDtoDict]
    tls_verification: str
    url_path: NotRequired[str | None]
    http_headers: NotRequired[list[StringStringKeyValuePairDict] | None]
