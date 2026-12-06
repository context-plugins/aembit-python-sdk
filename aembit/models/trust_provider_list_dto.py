from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .trust_provider_dto import TrustProviderDto, TrustProviderDtoDict


class TrustProviderListDto(SdkBaseModel):
    """Page of Trust Providers"""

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
    """Total number of Trust Providers"""

    trust_providers: OptionalNullable[list[TrustProviderDto]] = Field(default=UNSET, alias="trustProviders")
    """Page of Trust Providers"""


class TrustProviderListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    trust_providers: NotRequired[list[TrustProviderDtoDict] | None]
