from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class EventResultDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    reason: OptionalNullable[str] = UNSET
    attribute: OptionalNullable[str] = UNSET
    expected_value: OptionalNullable[str] = Field(default=UNSET, alias="expectedValue")
    actual_value: OptionalNullable[str] = Field(default=UNSET, alias="actualValue")


class EventResultDtoDict(TypedDict):
    reason: NotRequired[str | None]
    attribute: NotRequired[str | None]
    expected_value: NotRequired[str | None]
    actual_value: NotRequired[str | None]
