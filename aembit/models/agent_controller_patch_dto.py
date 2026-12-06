from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AgentControllerPatchDto(SdkBaseModel):
    """Patch Request DTO for individual Agent Controller"""

    model_config = ConfigDict(extra="forbid")

    version: OptionalNullable[str] = UNSET
    is_active: OptionalNullable[bool] = Field(default=UNSET, alias="isActive")
    """New Status for the identified Agent Controller"""

    trust_provider_id: OptionalNullable[UUID] = Field(default=UNSET, alias="trustProviderId")
    """New Trust Provider to use for the identified Agent Controller"""


class AgentControllerPatchDtoDict(TypedDict):
    version: NotRequired[str | None]
    is_active: NotRequired[bool | None]
    trust_provider_id: NotRequired[UUID | None]
