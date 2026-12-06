from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaTerraformDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    workspace_id: OptionalNullable[str] = Field(default=UNSET, alias="workspaceId")
    organization_id: OptionalNullable[str] = Field(default=UNSET, alias="organizationId")
    project_id: OptionalNullable[str] = Field(default=UNSET, alias="projectId")


class RequestMetadaTerraformDtoDict(TypedDict):
    workspace_id: NotRequired[str | None]
    organization_id: NotRequired[str | None]
    project_id: NotRequired[str | None]
