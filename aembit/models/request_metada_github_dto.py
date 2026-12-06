from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaGithubDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    repository: OptionalNullable[str] = UNSET
    subject: OptionalNullable[str] = UNSET


class RequestMetadaGithubDtoDict(TypedDict):
    repository: NotRequired[str | None]
    subject: NotRequired[str | None]
