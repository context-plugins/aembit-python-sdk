from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class K8SDto(SdkBaseModel):
    """Kubernetes-specific attestation data for Kubernetes pod identification"""

    model_config = ConfigDict(extra="forbid")

    service_account_token: OptionalNullable[str] = Field(default=UNSET, alias="serviceAccountToken")
    """Kubernetes service account JWT token"""


class K8SDtoDict(TypedDict):
    service_account_token: NotRequired[str | None]
