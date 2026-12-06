from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaAembitDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    client_id: OptionalNullable[str] = Field(default=UNSET, alias="clientId")


class RequestMetadaAembitDtoDict(TypedDict):
    client_id: NotRequired[str | None]
