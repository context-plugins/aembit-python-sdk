from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .network_dto import NetworkDto, NetworkDtoDict


class ClientRequestDtoAuthorizationEventDto(SdkBaseModel):
    """Client Request information for an individual Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    version: str
    network: NetworkDto


class ClientRequestDtoAuthorizationEventDtoDict(TypedDict):
    version: str
    network: NetworkDtoDict
