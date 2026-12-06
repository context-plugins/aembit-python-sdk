from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class UserTokensDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[UUID] = UNSET
    name: OptionalNullable[str] = UNSET
    verified: Optional[bool] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")


class UserTokensDtoDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str | None]
    verified: NotRequired[bool]
    created_at: NotRequired[RFC3339DateTime]
