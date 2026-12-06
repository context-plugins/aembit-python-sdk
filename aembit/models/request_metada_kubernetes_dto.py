from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaKubernetesDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    namespace: OptionalNullable[str] = UNSET
    pod_name: OptionalNullable[str] = Field(default=UNSET, alias="podName")
    service_account_name: OptionalNullable[str] = Field(default=UNSET, alias="serviceAccountName")
    service_account_uid: OptionalNullable[str] = Field(default=UNSET, alias="serviceAccountUID")


class RequestMetadaKubernetesDtoDict(TypedDict):
    namespace: NotRequired[str | None]
    pod_name: NotRequired[str | None]
    service_account_name: NotRequired[str | None]
    service_account_uid: NotRequired[str | None]
