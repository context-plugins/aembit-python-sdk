from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SsoSignInPolicyDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    sso_required: Optional[bool] = Field(default=UNSET, alias="ssoRequired")


class SsoSignInPolicyDtoDict(TypedDict):
    sso_required: NotRequired[bool]
