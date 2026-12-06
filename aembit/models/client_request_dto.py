from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .network_dto import NetworkDto, NetworkDtoDict


class ClientRequestDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    version: str
    network: NetworkDto


class ClientRequestDtoDict(TypedDict):
    version: str
    network: NetworkDtoDict
