from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ClientIdentifierExternalDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    display_name: OptionalNullable[str] = Field(default=UNSET, alias="displayName")
    environment_path: OptionalNullable[str] = Field(default=UNSET, alias="environmentPath")
    is_supported: Optional[bool] = Field(default=UNSET, alias="isSupported")


class ClientIdentifierExternalDtoDict(TypedDict):
    name: NotRequired[str | None]
    display_name: NotRequired[str | None]
    environment_path: NotRequired[str | None]
    is_supported: NotRequired[bool]
