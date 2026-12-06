from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class CpTypeOAuth2CustomParameters(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    key: OptionalNullable[str] = UNSET
    value: OptionalNullable[str] = UNSET
    value_type: OptionalNullable[str] = Field(default=UNSET, alias="valueType")


class CpTypeOAuth2CustomParametersDict(TypedDict):
    key: NotRequired[str | None]
    value: NotRequired[str | None]
    value_type: NotRequired[str | None]
