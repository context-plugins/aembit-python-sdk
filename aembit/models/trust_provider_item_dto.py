from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TrustProviderItemDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    name: OptionalNullable[str] = UNSET


class TrustProviderItemDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    name: NotRequired[str | None]
