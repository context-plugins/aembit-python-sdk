from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSignInPolicyDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    sso_required: Optional[bool] = Field(default=UNSET, alias="ssoRequired")
    mfa_required: Optional[bool] = Field(default=UNSET, alias="mfaRequired")


class GetSignInPolicyDtoDict(TypedDict):
    sso_required: NotRequired[bool]
    mfa_required: NotRequired[bool]
