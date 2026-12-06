from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class StringStringKeyValuePair(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    key: OptionalNullable[str] = UNSET
    value: OptionalNullable[str] = UNSET


class StringStringKeyValuePairDict(TypedDict):
    key: NotRequired[str | None]
    value: NotRequired[str | None]
