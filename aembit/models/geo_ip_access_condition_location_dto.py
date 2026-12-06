from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .geo_ip_access_condition_subdivision_dto import (
    GeoIpAccessConditionSubdivisionDto,
    GeoIpAccessConditionSubdivisionDtoDict,
)


class GeoIpAccessConditionLocationDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[int] = UNSET
    short_name: str = Field(alias="shortName")
    alpha2_code: OptionalNullable[str] = Field(default=UNSET, alias="alpha2Code")
    subdivisions: OptionalNullable[list[GeoIpAccessConditionSubdivisionDto]] = UNSET
    geo_ip_access_condition_id: Optional[int] = Field(default=UNSET, alias="geoIPAccessConditionId")


class GeoIpAccessConditionLocationDtoDict(TypedDict):
    id: NotRequired[int]
    short_name: str
    alpha2_code: NotRequired[str | None]
    subdivisions: NotRequired[list[GeoIpAccessConditionSubdivisionDtoDict] | None]
    geo_ip_access_condition_id: NotRequired[int]
