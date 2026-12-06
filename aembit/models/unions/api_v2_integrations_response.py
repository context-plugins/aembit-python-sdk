from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..crowd_strike_integration_dto import CrowdStrikeIntegrationDto, CrowdStrikeIntegrationDtoDict
from ..wiz_integration_dto import WizIntegrationDto, WizIntegrationDtoDict
from .integration_v2_dto import IntegrationV2Dto, IntegrationV2DtoDict

ApiV2IntegrationsResponse: TypeAlias = Annotated[
    IntegrationV2Dto | CrowdStrikeIntegrationDto | WizIntegrationDto | IntegrationV2Dto | IntegrationV2Dto | Unknown,
    Field(union_mode="left_to_right"),
]
"""Integration details for 3rd party data used by Access Conditions"""

ApiV2IntegrationsResponseDict: TypeAlias = (
    IntegrationV2DtoDict
    | CrowdStrikeIntegrationDtoDict
    | WizIntegrationDtoDict
    | IntegrationV2DtoDict
    | IntegrationV2DtoDict
)
