from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class TimeAccessConditionTimezoneDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    group: OptionalNullable[str] = UNSET
    label: OptionalNullable[str] = UNSET
    timezone: OptionalNullable[str] = UNSET


class TimeAccessConditionTimezoneDtoDict(TypedDict):
    group: NotRequired[str | None]
    label: NotRequired[str | None]
    timezone: NotRequired[str | None]
