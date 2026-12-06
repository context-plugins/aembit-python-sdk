from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class SsoStatementRoleMappingDto(SdkBaseModel):
    """Represents a mapping of an SSO attribute to an Aembit role"""

    model_config = ConfigDict(extra="forbid")

    attribute_name: OptionalNullable[str] = Field(default=UNSET, alias="attributeName")
    """SSO Attribute name"""

    attribute_value: OptionalNullable[str] = Field(default=UNSET, alias="attributeValue")
    """SSO Attribute value"""

    role_external_id: Optional[UUID] = Field(default=UNSET, alias="roleExternalId")
    """Aembit Role ID"""


class SsoStatementRoleMappingDtoDict(TypedDict):
    attribute_name: NotRequired[str | None]
    attribute_value: NotRequired[str | None]
    role_external_id: NotRequired[UUID]
