from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadataOidcDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    sub: OptionalNullable[str] = UNSET
    aud: OptionalNullable[str] = UNSET
    iss: OptionalNullable[str] = UNSET


class RequestMetadataOidcDtoDict(TypedDict):
    sub: NotRequired[str | None]
    aud: NotRequired[str | None]
    iss: NotRequired[str | None]
