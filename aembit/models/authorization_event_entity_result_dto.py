from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class AuthorizationEventEntityResultDto(SdkBaseModel):
    """Access Entity Result of an Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[UUID] = UNSET
    """Access Entity ID"""

    name: OptionalNullable[str] = UNSET
    """Access Entity Name"""

    result: OptionalNullable[str] = UNSET
    """Access Entity processing Result for this Access Authorization Event"""

    matches: OptionalNullable[list[str]] = UNSET
    """List of matched Access Entity Identifiers"""


class AuthorizationEventEntityResultDtoDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str | None]
    result: NotRequired[str | None]
    matches: NotRequired[list[str] | None]
