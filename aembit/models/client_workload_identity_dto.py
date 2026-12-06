from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ClientWorkloadIdentityDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    value: str
    key: OptionalNullable[str] = UNSET


class ClientWorkloadIdentityDtoDict(TypedDict):
    type_: NotRequired[str | None]
    value: str
    key: NotRequired[str | None]
