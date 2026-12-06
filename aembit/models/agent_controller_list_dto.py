from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .agent_controller_dto import AgentControllerDto, AgentControllerDtoDict


class AgentControllerListDto(SdkBaseModel):
    """Page of Agent Controllers for Agent Proxy management"""

    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Page of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """HTTP StatusCode for the current result"""

    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    """Total number of AgentControllers available"""

    agent_controllers: OptionalNullable[list[AgentControllerDto]] = Field(default=UNSET, alias="agentControllers")
    """Page of AgentControllers for this request"""


class AgentControllerListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    agent_controllers: NotRequired[list[AgentControllerDtoDict] | None]
