from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaProcessDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    user_name: OptionalNullable[str] = Field(default=UNSET, alias="userName")
    exe_path: OptionalNullable[str] = Field(default=UNSET, alias="exePath")
    command_line: OptionalNullable[str] = Field(default=UNSET, alias="commandLine")


class RequestMetadaProcessDtoDict(TypedDict):
    name: NotRequired[str | None]
    user_name: NotRequired[str | None]
    exe_path: NotRequired[str | None]
    command_line: NotRequired[str | None]
