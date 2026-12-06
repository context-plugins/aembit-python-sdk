from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class GeoIpAccessConditionSubdivisionDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[int] = UNSET
    name: str
    alpha2_code: OptionalNullable[str] = Field(default=UNSET, alias="alpha2Code")
    subdivision_code: OptionalNullable[str] = Field(default=UNSET, alias="subdivisionCode")
    geo_ip_access_condition_location_id: Optional[int] = Field(default=UNSET, alias="geoIPAccessConditionLocationId")


class GeoIpAccessConditionSubdivisionDtoDict(TypedDict):
    id: NotRequired[int]
    name: str
    alpha2_code: NotRequired[str | None]
    subdivision_code: NotRequired[str | None]
    geo_ip_access_condition_location_id: NotRequired[int]
