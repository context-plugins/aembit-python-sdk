from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagDto(SdkBaseModel):
    """Aembit Entity Tag Details"""

    model_config = ConfigDict(extra="forbid")

    key: str
    """Tag Key"""

    value: str
    """Tag Key Value"""


class TagDtoDict(TypedDict):
    key: str
    value: str
