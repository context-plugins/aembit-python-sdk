from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class StsGetCallerIdentityDto(SdkBaseModel):
    """AWS STS GetCallerIdentity request data for identity verification"""

    model_config = ConfigDict(extra="forbid")

    headers: OptionalNullable[dict[str, str | None]] = UNSET
    """HTTP headers for AWS STS GetCallerIdentity request"""

    region: OptionalNullable[str] = UNSET
    """AWS region for STS GetCallerIdentity request"""


class StsGetCallerIdentityDtoDict(TypedDict):
    headers: NotRequired[dict[str, str | None] | None]
    region: NotRequired[str | None]
