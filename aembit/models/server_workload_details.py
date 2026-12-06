from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.transport_protocol_server_workload_details import TransportProtocolServerWorkloadDetailsOrStr


class ServerWorkloadDetails(SdkBaseModel):
    """Target resource details for which the credential is being requested. These fields are used to match the request
    against your configured Access Policies."""

    model_config = ConfigDict(extra="forbid")

    transport_protocol: Optional[TransportProtocolServerWorkloadDetailsOrStr] = Field(
        default=UNSET, alias="transportProtocol"
    )
    """The protocol used to connect to the target resource. Default is TCP."""

    host: OptionalNullable[str] = UNSET
    """The hostname, IP address, or FQDN of the target resource"""

    port: Optional[int] = UNSET
    """The port number of the target resource."""


class ServerWorkloadDetailsDict(TypedDict):
    transport_protocol: NotRequired[TransportProtocolServerWorkloadDetailsOrStr]
    host: NotRequired[str | None]
    port: NotRequired[int]
