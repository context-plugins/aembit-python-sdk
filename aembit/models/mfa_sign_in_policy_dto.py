from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MfaSignInPolicyDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    mfa_required: Optional[bool] = Field(default=UNSET, alias="mfaRequired")


class MfaSignInPolicyDtoDict(TypedDict):
    mfa_required: NotRequired[bool]
