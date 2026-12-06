from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class SsoIdentityProviderPatchDto(SdkBaseModel):
    """Patch request for an individual SSO Identity Provider"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """New Name for the identified entity"""

    description: OptionalNullable[str] = UNSET
    """New Description for the identified entity"""

    is_active: OptionalNullable[bool] = Field(default=UNSET, alias="isActive")
    """New Status for the identified entity"""

    tags: OptionalNullable[list[TagDto]] = UNSET
    """New Tags for the identified entity"""


class SsoIdentityProviderPatchDtoDict(TypedDict):
    name: NotRequired[str | None]
    description: NotRequired[str | None]
    is_active: NotRequired[bool | None]
    tags: NotRequired[list[TagDtoDict] | None]
