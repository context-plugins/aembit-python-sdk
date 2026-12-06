from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class PublicKeyValidationDto(SdkBaseModel):
    """Response to a request for Public Key Validation"""

    model_config = ConfigDict(extra="forbid")

    is_valid_content: Optional[bool] = Field(default=UNSET, alias="isValidContent")
    """True if the Public Key was valid, False otherwise"""

    thumbprint: OptionalNullable[str] = UNSET
    """Thumbprint of the Public Key"""

    expiration_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    """Expiration of the Public Key Certificate"""

    expiration_date_string: OptionalNullable[str] = Field(default=UNSET, alias="expirationDateString")
    """Expiration of the Public Key Certificate in String Format"""

    certificate_subject: OptionalNullable[str] = Field(default=UNSET, alias="certificateSubject")
    """Subject of the Public Key Certificate"""

    serial_number: OptionalNullable[str] = Field(default=UNSET, alias="serialNumber")
    """Serial Number of the Public Key Certificate"""

    message: OptionalNullable[str] = UNSET
    """Message describing why the Public Key was not valid if IsValidContent is False"""

    pem_type: OptionalNullable[str] = Field(default=UNSET, alias="pemType")
    """Certificate or Public Key"""


class PublicKeyValidationDtoDict(TypedDict):
    is_valid_content: NotRequired[bool]
    thumbprint: NotRequired[str | None]
    expiration_date: NotRequired[RFC3339DateTime | None]
    expiration_date_string: NotRequired[str | None]
    certificate_subject: NotRequired[str | None]
    serial_number: NotRequired[str | None]
    message: NotRequired[str | None]
    pem_type: NotRequired[str | None]
