from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProviderSecretType(str, Enum):
    CERTIFICATE = "Certificate"
    SYMMETRIC_KEY = "SymmetricKey"

    __str__ = str.__str__


TrustProviderSecretTypeOrStr: TypeAlias = Annotated[
    TrustProviderSecretType | str, open_enum_validator(TrustProviderSecretType)
]
