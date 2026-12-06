from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class CredentialProviderPatchDto(SdkBaseModel):
    """Patch request for an individual Credential Provider"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """New Name for the identified entity"""

    description: OptionalNullable[str] = UNSET
    """New Description for the identified entity"""

    is_active: OptionalNullable[bool] = Field(default=UNSET, alias="isActive")
    """New Status for the identified entity"""

    tags: OptionalNullable[list[TagDto]] = UNSET
    """New Tags for the identified entity"""

    provider_detail_json: OptionalNullable[str] = Field(default=UNSET, alias="providerDetailJSON")
    """JSON representation of the Credential Provider configuration details"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    """Credential Provider Type (e.g. oauth-client-credential, username-password, etc.)"""


class CredentialProviderPatchDtoDict(TypedDict):
    name: NotRequired[str | None]
    description: NotRequired[str | None]
    is_active: NotRequired[bool | None]
    tags: NotRequired[list[TagDtoDict] | None]
    provider_detail_json: NotRequired[str | None]
    type_: NotRequired[str | None]
