from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgentControllerTagDto(SdkBaseModel):
    """Agent Controller Tag key and value"""

    model_config = ConfigDict(extra="forbid")

    key: str
    """Key for the Agent Controller Tag"""

    value: str
    """Value for the Agent Controller Tag"""


class AgentControllerTagDtoDict(TypedDict):
    key: str
    value: str
