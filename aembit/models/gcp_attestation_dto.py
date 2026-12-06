from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class GcpAttestationDto(SdkBaseModel):
    """GCP-specific attestation data for Client Workload identification"""

    model_config = ConfigDict(extra="forbid")

    identity_token: OptionalNullable[str] = Field(default=UNSET, alias="identityToken")
    """Identity token for workload attestation"""

    instance_document: OptionalNullable[str] = Field(default=UNSET, alias="instanceDocument")
    """Base64-encoded GCP instance identity document"""


class GcpAttestationDtoDict(TypedDict):
    identity_token: NotRequired[str | None]
    instance_document: NotRequired[str | None]
