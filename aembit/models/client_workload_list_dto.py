from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .client_workload_external_dto import ClientWorkloadExternalDto, ClientWorkloadExternalDtoDict


class ClientWorkloadListDto(SdkBaseModel):
    """Page of Client Workloads"""

    model_config = ConfigDict(extra="forbid")

    page: Optional[int] = UNSET
    """Page of entities"""

    per_page: Optional[int] = Field(default=UNSET, alias="perPage")
    """Number of entities requested for the current page"""

    order: OptionalNullable[str] = UNSET
    """Ordering criteria used for the current page"""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    records_total: Optional[int] = Field(default=UNSET, alias="recordsTotal")
    client_workloads: OptionalNullable[list[ClientWorkloadExternalDto]] = Field(default=UNSET, alias="clientWorkloads")


class ClientWorkloadListDtoDict(TypedDict):
    page: NotRequired[int]
    per_page: NotRequired[int]
    order: NotRequired[str | None]
    status_code: NotRequired[int]
    records_total: NotRequired[int]
    client_workloads: NotRequired[list[ClientWorkloadExternalDtoDict] | None]
