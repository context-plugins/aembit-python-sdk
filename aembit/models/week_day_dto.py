from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class WeekDayDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    ordinal: Optional[int] = UNSET


class WeekDayDtoDict(TypedDict):
    name: NotRequired[str | None]
    ordinal: NotRequired[int]
