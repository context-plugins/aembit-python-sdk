from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class UserPatchDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    email: OptionalNullable[str] = UNSET
    first_name: OptionalNullable[str] = Field(default=UNSET, alias="firstName")
    last_name: OptionalNullable[str] = Field(default=UNSET, alias="lastName")
    phone_number: OptionalNullable[str] = Field(default=UNSET, alias="phoneNumber")
    is_active: OptionalNullable[bool] = Field(default=UNSET, alias="isActive")


class UserPatchDtoDict(TypedDict):
    email: NotRequired[str | None]
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    phone_number: NotRequired[str | None]
    is_active: NotRequired[bool | None]
