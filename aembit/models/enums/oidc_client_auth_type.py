from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OidcClientAuthType(str, Enum):
    KEY_PAIR = "KeyPair"
    CLIENT_SECRET = "ClientSecret"

    __str__ = str.__str__


OidcClientAuthTypeOrStr: TypeAlias = Annotated[OidcClientAuthType | str, open_enum_validator(OidcClientAuthType)]
