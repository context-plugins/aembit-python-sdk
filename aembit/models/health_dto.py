from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class HealthDto(SdkBaseModel):
    """Aembit Health Status"""

    model_config = ConfigDict(extra="forbid")

    status: OptionalNullable[str] = UNSET
    """Aembit Health Status"""

    version: OptionalNullable[str] = UNSET
    """Aembit Cloud Version"""

    git_sha: OptionalNullable[str] = Field(default=UNSET, alias="gitSHA")
    """Aembit Cloud Version Git SHA"""

    host: OptionalNullable[str] = UNSET
    """Aembit Cloud Requested Hostname"""

    user: OptionalNullable[str] = UNSET
    """Aembit Cloud Authenticated User Email"""

    user_full_name: OptionalNullable[str] = Field(default=UNSET, alias="userFullName")
    """Aembit Cloud Authenticated User Full Name"""

    tenant: OptionalNullable[str] = UNSET
    """Aembit Cloud Tenant ID"""

    session_expires_at: OptionalNullable[str] = Field(default=UNSET, alias="sessionExpiresAt")
    """Aembit Cloud Session Expiration"""


class HealthDtoDict(TypedDict):
    status: NotRequired[str | None]
    version: NotRequired[str | None]
    git_sha: NotRequired[str | None]
    host: NotRequired[str | None]
    user: NotRequired[str | None]
    user_full_name: NotRequired[str | None]
    tenant: NotRequired[str | None]
    session_expires_at: NotRequired[str | None]
