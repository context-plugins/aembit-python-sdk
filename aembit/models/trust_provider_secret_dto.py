from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class TrustProviderSecretDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    name: OptionalNullable[str] = UNSET
    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    subject: OptionalNullable[str] = UNSET
    expires_at: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")


class TrustProviderSecretDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    name: NotRequired[str | None]
    type_: NotRequired[str | None]
    subject: NotRequired[str | None]
    expires_at: NotRequired[RFC3339DateTime | None]
