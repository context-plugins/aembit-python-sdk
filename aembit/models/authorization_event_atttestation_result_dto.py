from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class AuthorizationEventAtttestationResultDto(SdkBaseModel):
    """Individual Access Entity Attestation Result of an Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[UUID] = UNSET
    """Access Entity ID"""

    name: OptionalNullable[str] = UNSET
    """Access Entity Name"""

    result: OptionalNullable[str] = UNSET
    """Access Entity processing Result for this Access Authorization Event"""

    matches: OptionalNullable[list[str]] = UNSET
    """List of matched Access Entity Identifiers"""

    reason: OptionalNullable[str] = UNSET
    attribute: OptionalNullable[str] = UNSET
    expected_value: OptionalNullable[str] = Field(default=UNSET, alias="expectedValue")
    expected_values: OptionalNullable[list[str]] = Field(default=UNSET, alias="expectedValues")
    actual_value: OptionalNullable[str] = Field(default=UNSET, alias="actualValue")


class AuthorizationEventAtttestationResultDtoDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str | None]
    result: NotRequired[str | None]
    matches: NotRequired[list[str] | None]
    reason: NotRequired[str | None]
    attribute: NotRequired[str | None]
    expected_value: NotRequired[str | None]
    expected_values: NotRequired[list[str] | None]
    actual_value: NotRequired[str | None]
