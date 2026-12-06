from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AwsEcsDto(SdkBaseModel):
    """AWS ECS container and task metadata for workload attestation"""

    model_config = ConfigDict(extra="forbid")

    container_metadata: OptionalNullable[str] = Field(default=UNSET, alias="containerMetadata")
    """JSON string containing AWS ECS container metadata"""

    task_metadata: OptionalNullable[str] = Field(default=UNSET, alias="taskMetadata")
    """JSON string containing AWS ECS task metadata"""


class AwsEcsDtoDict(TypedDict):
    container_metadata: NotRequired[str | None]
    task_metadata: NotRequired[str | None]
