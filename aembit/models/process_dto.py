from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ProcessDto(SdkBaseModel):
    """Process information for Client Workload identification"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """Process name"""

    pid: Optional[int] = UNSET
    """Process identifier (PID)"""

    user_id: Optional[int] = Field(default=UNSET, alias="userId")
    """User identifier running the process"""

    user_name: OptionalNullable[str] = Field(default=UNSET, alias="userName")
    """Username running the process"""

    exe_path: OptionalNullable[str] = Field(default=UNSET, alias="exePath")
    """Executable file path of the process"""

    command_line: OptionalNullable[str] = Field(default=UNSET, alias="commandLine")
    """Command line running the process"""

    exe_hash: OptionalNullable[str] = Field(default=UNSET, alias="exeHash")
    """Executable hash of the process"""


class ProcessDtoDict(TypedDict):
    name: NotRequired[str | None]
    pid: NotRequired[int]
    user_id: NotRequired[int]
    user_name: NotRequired[str | None]
    exe_path: NotRequired[str | None]
    command_line: NotRequired[str | None]
    exe_hash: NotRequired[str | None]
