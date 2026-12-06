from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaLambdaDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    arn: OptionalNullable[str] = UNSET


class RequestMetadaLambdaDtoDict(TypedDict):
    arn: NotRequired[str | None]
