from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .user_agent_dto_audit_client_dto import UserAgentDtoAuditClientDto, UserAgentDtoAuditClientDtoDict


class AuditClientDtoAuditLogDto(SdkBaseModel):
    """Remote Client DTO of an Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    ip_address: OptionalNullable[str] = Field(default=UNSET, alias="ipAddress")
    """IP Address of the remote client"""

    user_agent: Optional[UserAgentDtoAuditClientDto] = Field(default=UNSET, alias="userAgent")
    """HTTP User Agent of the remote client"""


class AuditClientDtoAuditLogDtoDict(TypedDict):
    ip_address: NotRequired[str | None]
    user_agent: NotRequired[UserAgentDtoAuditClientDtoDict]
