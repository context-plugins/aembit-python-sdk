from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class AuthorizationEventCpResultDtoAuthorizationEventDto(SdkBaseModel):
    """Credential Provider information for an individual Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[UUID] = UNSET
    """Access Entity ID"""

    name: OptionalNullable[str] = UNSET
    """Access Entity Name"""

    result: OptionalNullable[str] = UNSET
    """Access Entity processing Result for this Access Authorization Event"""

    matches: OptionalNullable[list[str]] = UNSET
    """List of matched Access Entity Identifiers"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    """Credential Provider Type"""

    reason: OptionalNullable[str] = UNSET
    """Credential Provider Failure Reason"""


class AuthorizationEventCpResultDtoAuthorizationEventDtoDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str | None]
    result: NotRequired[str | None]
    matches: NotRequired[list[str] | None]
    type_: NotRequired[str | None]
    reason: NotRequired[str | None]
