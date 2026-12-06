from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaNetworkDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    source_ip: OptionalNullable[str] = Field(default=UNSET, alias="sourceIP")


class RequestMetadaNetworkDtoDict(TypedDict):
    source_ip: NotRequired[str | None]
