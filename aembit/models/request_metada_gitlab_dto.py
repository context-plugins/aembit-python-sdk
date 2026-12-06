from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RequestMetadaGitlabDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    namespace_path: OptionalNullable[str] = Field(default=UNSET, alias="namespacePath")
    project_path: OptionalNullable[str] = Field(default=UNSET, alias="projectPath")
    ref_path: OptionalNullable[str] = Field(default=UNSET, alias="refPath")
    subject: OptionalNullable[str] = UNSET


class RequestMetadaGitlabDtoDict(TypedDict):
    namespace_path: NotRequired[str | None]
    project_path: NotRequired[str | None]
    ref_path: NotRequired[str | None]
    subject: NotRequired[str | None]
