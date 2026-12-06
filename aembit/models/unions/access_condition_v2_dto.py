from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..crowd_strike_access_condition_dto import CrowdStrikeAccessConditionDto, CrowdStrikeAccessConditionDtoDict
from ..geo_ip_access_condition_dto import GeoIpAccessConditionDto, GeoIpAccessConditionDtoDict
from ..time_access_condition_dto import TimeAccessConditionDto, TimeAccessConditionDtoDict
from ..wiz_access_condition_dto import WizAccessConditionDto, WizAccessConditionDtoDict

AccessConditionV2Dto: TypeAlias = Annotated[
    (
        Annotated[CrowdStrikeAccessConditionDto, Tag("CrowdStrike")]
        | Annotated[WizAccessConditionDto, Tag("WizIntegrationApi")]
        | Annotated[GeoIpAccessConditionDto, Tag("AembitGeoIPCondition")]
        | Annotated[TimeAccessConditionDto, Tag("AembitTimeCondition")]
        | Unknown
    ),
    WireDiscriminator("integrationType"),
]

AccessConditionV2DtoDict: TypeAlias = (
    CrowdStrikeAccessConditionDtoDict
    | WizAccessConditionDtoDict
    | GeoIpAccessConditionDtoDict
    | TimeAccessConditionDtoDict
)
