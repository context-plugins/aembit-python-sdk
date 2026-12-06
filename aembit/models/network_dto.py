from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class NetworkDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    source_ip: str = Field(alias="sourceIP")
    source_port: int = Field(alias="sourcePort")
    transport_protocol: str = Field(alias="transportProtocol")
    proxy_port: int = Field(alias="proxyPort")
    target_host: OptionalNullable[str] = Field(default=UNSET, alias="targetHost")
    target_port: Optional[int] = Field(default=UNSET, alias="targetPort")


class NetworkDtoDict(TypedDict):
    source_ip: str
    source_port: int
    transport_protocol: str
    proxy_port: int
    target_host: NotRequired[str | None]
    target_port: NotRequired[int]
