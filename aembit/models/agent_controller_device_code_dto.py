from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AgentControllerDeviceCodeDto(SdkBaseModel):
    """DTO of an individual Agent Controller Device Code"""

    model_config = ConfigDict(extra="forbid")

    device_code: OptionalNullable[str] = UNSET
    """One time use OAuth 2 Device Code for use during AgentController deployment and registration"""


class AgentControllerDeviceCodeDtoDict(TypedDict):
    device_code: NotRequired[str | None]
