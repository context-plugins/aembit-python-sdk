from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .tag_dto import TagDto, TagDtoDict


class EntityMetaDtoGetPolicyDtoVariantXsdrvt(SdkBaseModel):
    """Server Workload associated with this Access Policy"""

    model_config = ConfigDict(extra="forbid")

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    name: OptionalNullable[str] = UNSET
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    tags: OptionalNullable[list[TagDto]] = UNSET


class EntityMetaDtoGetPolicyDtoVariantXsdrvtDict(TypedDict):
    external_id: NotRequired[UUID]
    name: NotRequired[str | None]
    is_active: NotRequired[bool]
    tags: NotRequired[list[TagDtoDict] | None]
