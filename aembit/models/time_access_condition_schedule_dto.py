from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .week_day_dto import WeekDayDto, WeekDayDtoDict


class TimeAccessConditionScheduleDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    week_day: Optional[WeekDayDto] = Field(default=UNSET, alias="weekDay")


class TimeAccessConditionScheduleDtoDict(TypedDict):
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    week_day: NotRequired[WeekDayDtoDict]
