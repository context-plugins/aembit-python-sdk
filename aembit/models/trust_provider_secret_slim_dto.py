from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trust_provider_secret_type import TrustProviderSecretTypeOrStr


class TrustProviderSecretSlimDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    secret: str
    type_: Optional[TrustProviderSecretTypeOrStr] = Field(default=UNSET, alias="type")


class TrustProviderSecretSlimDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    secret: str
    type_: NotRequired[TrustProviderSecretTypeOrStr]
