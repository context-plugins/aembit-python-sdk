from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class IdentityTokenAttestationDto(SdkBaseModel):
    """JWT-based identity token attestation for CI/CD platforms"""

    model_config = ConfigDict(extra="forbid")

    identity_token: OptionalNullable[str] = Field(default=UNSET, alias="identityToken")
    """Identity token for workload attestation"""


class IdentityTokenAttestationDtoDict(TypedDict):
    identity_token: NotRequired[str | None]
