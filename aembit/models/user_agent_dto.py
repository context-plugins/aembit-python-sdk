from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class UserAgentDto(SdkBaseModel):
    """DTO for the HTTP User Agent of an individual Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    browser: OptionalNullable[str] = UNSET
    """The browser as determined from the HTTP User Agent"""

    operating_system: OptionalNullable[str] = Field(default=UNSET, alias="operatingSystem")
    """The operating system as determined from the HTTP User Agent"""

    raw: OptionalNullable[str] = UNSET
    """The raw HTTP User Agent"""


class UserAgentDtoDict(TypedDict):
    browser: NotRequired[str | None]
    operating_system: NotRequired[str | None]
    raw: NotRequired[str | None]
