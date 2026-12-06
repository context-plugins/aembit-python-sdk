from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransportProtocolServerWorkloadDetails(str, Enum):
    """The protocol used to connect to the target resource. Default is TCP."""

    TCP = "TCP"

    __str__ = str.__str__


TransportProtocolServerWorkloadDetailsOrStr: TypeAlias = Annotated[
    TransportProtocolServerWorkloadDetails | str, open_enum_validator(TransportProtocolServerWorkloadDetails)
]
