from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .event_dto import EventDto, EventDtoDict


class EventListDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Page of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    workload_events: OptionalNullable[list[EventDto]] = Field(default=UNSET, alias="workloadEvents")


class EventListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    workload_events: NotRequired[list[EventDtoDict] | None]
