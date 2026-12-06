from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class GuidStringKeyValuePairDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    key: Optional[UUID] = UNSET
    value: OptionalNullable[str] = UNSET


class GuidStringKeyValuePairDtoDict(TypedDict):
    key: NotRequired[UUID]
    value: NotRequired[str | None]
