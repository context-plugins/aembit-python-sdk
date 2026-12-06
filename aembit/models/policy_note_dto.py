from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class PolicyNoteDto(SdkBaseModel):
    """Individual Note created for an Access Policy"""

    model_config = ConfigDict(extra="forbid")

    note: str
    """Note added to an Access Policy by a User"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Timestamp the Note was created"""

    created_by: OptionalNullable[str] = Field(default=UNSET, alias="createdBy")
    """Email address of the User who created the Access Policy Note"""


class PolicyNoteDtoDict(TypedDict):
    note: str
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str | None]
