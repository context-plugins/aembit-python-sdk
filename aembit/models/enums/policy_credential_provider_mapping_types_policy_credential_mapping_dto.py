from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyCredentialProviderMappingTypesPolicyCredentialMappingDto(str, Enum):
    """Mapping Type"""

    NONE = "None"
    ACCOUNT_NAME = "AccountName"
    HTTP_HEADER = "HttpHeader"
    HTTP_BODY = "HttpBody"
    ACCESS_KEY_ID = "AccessKeyId"

    __str__ = str.__str__


PolicyCredentialProviderMappingTypesPolicyCredentialMappingDtoOrStr: TypeAlias = Annotated[
    PolicyCredentialProviderMappingTypesPolicyCredentialMappingDto | str,
    open_enum_validator(PolicyCredentialProviderMappingTypesPolicyCredentialMappingDto),
]
