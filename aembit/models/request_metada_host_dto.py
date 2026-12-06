from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaHostDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    hostname: OptionalNullable[str] = UNSET


class RequestMetadaHostDtoDict(TypedDict):
    hostname: NotRequired[str | None]
