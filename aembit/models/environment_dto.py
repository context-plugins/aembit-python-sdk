from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class EnvironmentDto(SdkBaseModel):
    """Environment variables available to the Client Workload"""

    model_config = ConfigDict(extra="forbid")

    k8_s_pod_name: OptionalNullable[str] = Field(default=UNSET, alias="K8S_POD_NAME")
    """Kubernetes pod name environment variable"""

    client_workload_id: OptionalNullable[str] = Field(default=UNSET, alias="CLIENT_WORKLOAD_ID")
    """Aembit Client Workload identifier environment variable"""

    kubernetes_provider_id: OptionalNullable[str] = Field(default=UNSET, alias="KUBERNETES_PROVIDER_ID")
    """Kubernetes Trust Provider identifier environment variable"""

    aembit_resource_set_id: OptionalNullable[str] = Field(default=UNSET, alias="AEMBIT_RESOURCE_SET_ID")
    """Aembit Resource Set identifier environment variable"""


class EnvironmentDtoDict(TypedDict):
    k8_s_pod_name: NotRequired[str | None]
    client_workload_id: NotRequired[str | None]
    kubernetes_provider_id: NotRequired[str | None]
    aembit_resource_set_id: NotRequired[str | None]
