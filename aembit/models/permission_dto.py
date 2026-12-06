from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class PermissionDto(SdkBaseModel):
    """Individual Permission details"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """Name of the Permission Target"""

    read: Optional[bool] = UNSET
    """True if this permission allows access to Read the Permission Target, False otherwise"""

    write: Optional[bool] = UNSET
    """True if this permission allows access to Write the Permission Target, False otherwise"""

    is_writable: Optional[bool] = Field(default=UNSET, alias="isWritable")
    """True if this permission allows access to Write the Permission Target, False otherwise"""

    is_readable: Optional[bool] = Field(default=UNSET, alias="isReadable")
    """True if this permission allows access to Read the Permission Target, False otherwise"""

    access_level: OptionalNullable[str] = Field(default=UNSET, alias="accessLevel")
    """Description of the Permission level"""


class PermissionDtoDict(TypedDict):
    name: NotRequired[str | None]
    read: NotRequired[bool]
    write: NotRequired[bool]
    is_writable: NotRequired[bool]
    is_readable: NotRequired[bool]
    access_level: NotRequired[str | None]
