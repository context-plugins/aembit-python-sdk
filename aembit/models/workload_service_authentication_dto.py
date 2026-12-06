from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class WorkloadServiceAuthenticationDto(SdkBaseModel):
    """Authentication configuration for a Server Workload"""

    model_config = ConfigDict(extra="forbid")

    method: str
    """Authentication Method"""

    scheme: str
    """Authentication Scheme"""

    config: OptionalNullable[str] = UNSET
    """Authentication Configuration"""


class WorkloadServiceAuthenticationDtoDict(TypedDict):
    method: str
    scheme: str
    config: NotRequired[str | None]
