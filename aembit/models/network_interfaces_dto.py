from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class NetworkInterfacesDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """Name of the network interface"""

    mac_address: OptionalNullable[str] = Field(default=UNSET, alias="macAddress")
    """MAC address of the network interface"""

    ipv4_addresses: OptionalNullable[list[str]] = Field(default=UNSET, alias="ipv4Addresses")
    """List of IPv4 addresses"""

    ipv6_addresses: OptionalNullable[list[str]] = Field(default=UNSET, alias="ipv6Addresses")
    """List of IPv6 addresses"""


class NetworkInterfacesDtoDict(TypedDict):
    name: NotRequired[str | None]
    mac_address: NotRequired[str | None]
    ipv4_addresses: NotRequired[list[str] | None]
    ipv6_addresses: NotRequired[list[str] | None]
