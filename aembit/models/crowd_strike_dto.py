from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class CrowdStrikeDto(SdkBaseModel):
    """CrowdStrike agent information for endpoint security attestation"""

    model_config = ConfigDict(extra="forbid")

    agent_id: OptionalNullable[str] = Field(default=UNSET, alias="agentId")
    """Unique identifier for the CrowdStrike agent"""


class CrowdStrikeDtoDict(TypedDict):
    agent_id: NotRequired[str | None]
