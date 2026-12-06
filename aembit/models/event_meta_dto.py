from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class EventMetaDto(SdkBaseModel):
    timestamp: Optional[RFC3339DateTime] = UNSET
    event_type: OptionalNullable[str] = Field(default=UNSET, alias="eventType")
    event_id: OptionalNullable[str] = Field(default=UNSET, alias="eventId")
    resource_set_id: Optional[UUID] = Field(default=UNSET, alias="resourceSetId")
    policy_id: OptionalNullable[str] = Field(default=UNSET, alias="policyId")
    action: OptionalNullable[str] = UNSET
    connection_id: OptionalNullable[str] = Field(default=UNSET, alias="connectionId")
    severity: OptionalNullable[str] = UNSET
    __pydantic_extra__: dict[str, Any] = Field(init=False)


class EventMetaDtoDict(TypedDict, extra_items=Any):  # type: ignore[call-arg, unused-ignore]
    timestamp: NotRequired[RFC3339DateTime]
    event_type: NotRequired[str | None]
    event_id: NotRequired[str | None]
    resource_set_id: NotRequired[UUID]
    policy_id: NotRequired[str | None]
    action: NotRequired[str | None]
    connection_id: NotRequired[str | None]
    severity: NotRequired[str | None]
