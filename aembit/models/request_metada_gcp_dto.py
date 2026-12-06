from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaGcpDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    service_account: OptionalNullable[str] = Field(default=UNSET, alias="serviceAccount")


class RequestMetadaGcpDtoDict(TypedDict):
    service_account: NotRequired[str | None]
