from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .discovery_integration_dto import DiscoveryIntegrationDto, DiscoveryIntegrationDtoDict


class DiscoveryIntegrationListDto(SdkBaseModel):
    """Page of Integrations"""

    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Page of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """HTTP Status Code of the response"""

    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    """Total number of Integrations"""

    integrations: OptionalNullable[list[DiscoveryIntegrationDto]] = UNSET
    """Page of Integrations"""


class DiscoveryIntegrationListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    integrations: NotRequired[list[DiscoveryIntegrationDtoDict] | None]
