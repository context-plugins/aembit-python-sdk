from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaAzureDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    vm_id: OptionalNullable[str] = Field(default=UNSET, alias="vmId")
    subscription_id: OptionalNullable[str] = Field(default=UNSET, alias="subscriptionId")


class RequestMetadaAzureDtoDict(TypedDict):
    vm_id: NotRequired[str | None]
    subscription_id: NotRequired[str | None]
