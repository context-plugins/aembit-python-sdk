from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_meta_dto import EventMetaDto, EventMetaDtoDict
from .event_network_dto import EventNetworkDto, EventNetworkDtoDict
from .event_outcome_dto import EventOutcomeDto, EventOutcomeDtoDict


class EventDto(SdkBaseModel):
    meta: Optional[EventMetaDto] = UNSET
    network: Optional[EventNetworkDto] = UNSET
    outcome: Optional[EventOutcomeDto] = UNSET
    __pydantic_extra__: dict[str, Any] = Field(init=False)


class EventDtoDict(TypedDict, extra_items=Any):  # type: ignore[call-arg, unused-ignore]
    meta: NotRequired[EventMetaDtoDict]
    network: NotRequired[EventNetworkDtoDict]
    outcome: NotRequired[EventOutcomeDtoDict]
