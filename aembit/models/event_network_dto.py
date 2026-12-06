from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class EventNetworkDto(SdkBaseModel):
    client_workload_ip: OptionalNullable[str] = Field(default=UNSET, alias="clientWorkloadIP")
    client_workload_port: Optional[int] = Field(default=UNSET, alias="clientWorkloadPort")
    server_workload_ip: OptionalNullable[str] = Field(default=UNSET, alias="serverWorkloadIP")
    server_workload_port: OptionalNullable[int] = Field(default=UNSET, alias="serverWorkloadPort")
    proxy_port: OptionalNullable[int] = Field(default=UNSET, alias="proxyPort")
    __pydantic_extra__: dict[str, Any] = Field(init=False)


class EventNetworkDtoDict(TypedDict, extra_items=Any):  # type: ignore[call-arg, unused-ignore]
    client_workload_ip: NotRequired[str | None]
    client_workload_port: NotRequired[int]
    server_workload_ip: NotRequired[str | None]
    server_workload_port: NotRequired[int | None]
    proxy_port: NotRequired[int | None]
