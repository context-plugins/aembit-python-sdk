from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AuditOutcomeDtoAuditLogDto(SdkBaseModel):
    """Outcome DTO of an Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    reason: OptionalNullable[str] = UNSET
    """Reason for the outcome of this Aembit Audit Log"""

    result: OptionalNullable[str] = UNSET
    """Outcome of the action associated with this Aembit Audit Log"""


class AuditOutcomeDtoAuditLogDtoDict(TypedDict):
    reason: NotRequired[str | None]
    result: NotRequired[str | None]
