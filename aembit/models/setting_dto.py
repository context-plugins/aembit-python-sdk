from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SettingDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    value: str


class SettingDtoDict(TypedDict):
    name: str
    value: str
