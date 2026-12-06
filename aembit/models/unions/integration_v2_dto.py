from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..crowd_strike_integration_dto import CrowdStrikeIntegrationDto, CrowdStrikeIntegrationDtoDict
from ..wiz_integration_dto import WizIntegrationDto, WizIntegrationDtoDict

IntegrationV2Dto: TypeAlias = Annotated[
    (
        Annotated[WizIntegrationDto, Tag("WizIntegrationApi")]
        | Annotated[CrowdStrikeIntegrationDto, Tag("CrowdStrike")]
        | Unknown
    ),
    WireDiscriminator("integrationType"),
]
"""Integration details for 3rd party data used by Access Conditions"""

IntegrationV2DtoDict: TypeAlias = WizIntegrationDtoDict | CrowdStrikeIntegrationDtoDict
