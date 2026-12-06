from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .audit_log_dto import AuditLogDto, AuditLogDtoDict


class AuditLogListDto(SdkBaseModel):
    """Page of Aembit Audit Logs"""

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

    audit_logs: OptionalNullable[list[AuditLogDto]] = Field(default=UNSET, alias="auditLogs")
    """Page of Aembit Audit Logs"""


class AuditLogListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    audit_logs: NotRequired[list[AuditLogDtoDict] | None]
