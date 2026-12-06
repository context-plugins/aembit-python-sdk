from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .network_interfaces_dto import NetworkInterfacesDto, NetworkInterfacesDtoDict
from .process_dto import ProcessDto, ProcessDtoDict
from .sensors_dto import SensorsDto, SensorsDtoDict


class HostDto(SdkBaseModel):
    """Host system information for Client Workload attestation"""

    model_config = ConfigDict(extra="forbid")

    hostname: OptionalNullable[str] = UNSET
    """Client Workload hostname"""

    domain_name: OptionalNullable[str] = Field(default=UNSET, alias="domainName")
    """Domain name of the Client Workload host"""

    process: Optional[ProcessDto] = UNSET
    """Process information for Client Workload identification"""

    sensors: Optional[SensorsDto] = UNSET
    """Security sensor data for enhanced Client Workload attestation"""

    system_serial_number: OptionalNullable[str] = Field(default=UNSET, alias="systemSerialNumber")
    """Hardware serial number of the Client Workload system"""

    network_interfaces: OptionalNullable[list[NetworkInterfacesDto]] = Field(default=UNSET, alias="networkInterfaces")


class HostDtoDict(TypedDict):
    hostname: NotRequired[str | None]
    domain_name: NotRequired[str | None]
    process: NotRequired[ProcessDtoDict]
    sensors: NotRequired[SensorsDtoDict]
    system_serial_number: NotRequired[str | None]
    network_interfaces: NotRequired[list[NetworkInterfacesDtoDict] | None]
