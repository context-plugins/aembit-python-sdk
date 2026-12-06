from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class AuthorizationEventDataMetaDtoAuthorizationEventDto(SdkBaseModel):
    """Metadata for an individual Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    client_ip: OptionalNullable[str] = Field(default=UNSET, alias="clientIP")
    """Remote Client IP Address of the Access Authorization Request"""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """Timestamp of the Access Authorization Request"""

    event_type: OptionalNullable[str] = Field(default=UNSET, alias="eventType")
    """Event Type of the Access Authorization Request"""

    event_id: Optional[UUID] = Field(default=UNSET, alias="eventId")
    """Unique ID of the Access Authorization Event"""

    resource_set_id: Optional[UUID] = Field(default=UNSET, alias="resourceSetId")
    """Resource Set ID of the Access Authorization Event"""

    context_id: Optional[UUID] = Field(default=UNSET, alias="contextId")
    """Context ID of the Access Authorization Events for a single Access Authorization Request"""

    directive_id: Optional[UUID] = Field(default=UNSET, alias="directiveId")
    """Directive ID of the Access Authorization Event (if available)"""

    severity: OptionalNullable[str] = UNSET
    """Severity of the Access Authorization Event (e.g. Info, Warning, Error)"""


class AuthorizationEventDataMetaDtoAuthorizationEventDtoDict(TypedDict):
    client_ip: NotRequired[str | None]
    timestamp: NotRequired[RFC3339DateTime]
    event_type: NotRequired[str | None]
    event_id: NotRequired[UUID]
    resource_set_id: NotRequired[UUID]
    context_id: NotRequired[UUID]
    directive_id: NotRequired[UUID]
    severity: NotRequired[str | None]
