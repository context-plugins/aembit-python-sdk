from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crowd_strike_dto import CrowdStrikeDto, CrowdStrikeDtoDict


class SensorsDto(SdkBaseModel):
    """Security sensor data for enhanced Client Workload attestation"""

    model_config = ConfigDict(extra="forbid")

    crowd_strike: Optional[CrowdStrikeDto] = Field(default=UNSET, alias="crowdStrike")
    """CrowdStrike agent information for endpoint security attestation"""


class SensorsDtoDict(TypedDict):
    crowd_strike: NotRequired[CrowdStrikeDtoDict]
