from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_dto import EnvironmentDto, EnvironmentDtoDict


class OsDto(SdkBaseModel):
    """Operating system environment information for Client Workload attestation"""

    model_config = ConfigDict(extra="forbid")

    environment: Optional[EnvironmentDto] = UNSET
    """Environment variables available to the Client Workload"""


class OsDtoDict(TypedDict):
    environment: NotRequired[EnvironmentDtoDict]
