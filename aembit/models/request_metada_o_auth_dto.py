from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaOAuthDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    redirect_uri: OptionalNullable[str] = Field(default=UNSET, alias="redirectUri")


class RequestMetadaOAuthDtoDict(TypedDict):
    redirect_uri: NotRequired[str | None]
