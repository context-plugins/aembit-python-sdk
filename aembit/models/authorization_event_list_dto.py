from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .authorization_event_dto import AuthorizationEventDto, AuthorizationEventDtoDict


class AuthorizationEventListDto(SdkBaseModel):
    """Page of Aembit Access Authorization Events"""

    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Page of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """HTTP Status Code of the response"""

    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    """Total number of Aembit Audit Logs"""

    authorization_events: OptionalNullable[list[AuthorizationEventDto]] = Field(
        default=UNSET, alias="authorizationEvents"
    )
    """Page of Aembit Access Authorization Events"""


class AuthorizationEventListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    authorization_events: NotRequired[list[AuthorizationEventDtoDict] | None]
