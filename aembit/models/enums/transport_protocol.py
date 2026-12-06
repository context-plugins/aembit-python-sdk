from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransportProtocol(str, Enum):
    TCP = "TCP"

    __str__ = str.__str__


TransportProtocolOrStr: TypeAlias = Annotated[TransportProtocol | str, open_enum_validator(TransportProtocol)]
