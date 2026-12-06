from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaEcsDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    task_family: OptionalNullable[str] = Field(default=UNSET, alias="taskFamily")
    service_name: OptionalNullable[str] = Field(default=UNSET, alias="serviceName")


class RequestMetadaEcsDtoDict(TypedDict):
    task_family: NotRequired[str | None]
    service_name: NotRequired[str | None]
