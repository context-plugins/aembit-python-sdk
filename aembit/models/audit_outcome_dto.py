from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AuditOutcomeDto(SdkBaseModel):
    """DTO for the Outcome of an individual Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    reason: OptionalNullable[str] = UNSET
    """Reason for the outcome of this Aembit Audit Log"""

    result: OptionalNullable[str] = UNSET
    """Outcome of the action associated with this Aembit Audit Log"""


class AuditOutcomeDtoDict(TypedDict):
    reason: NotRequired[str | None]
    result: NotRequired[str | None]
