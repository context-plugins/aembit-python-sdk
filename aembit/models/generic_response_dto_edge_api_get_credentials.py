from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class GenericResponseDtoEdgeApiGetCredentials(SdkBaseModel):
    """DTO for a Generic API Response"""

    model_config = ConfigDict(extra="forbid")

    success: Optional[bool] = UNSET
    """True if the API call was successful, False otherwise"""

    message: OptionalNullable[str] = UNSET
    """Message to indicate why the API call failed"""

    id: Optional[int] = UNSET
    """Unique identifier of the API response"""


class GenericResponseDtoEdgeApiGetCredentialsDict(TypedDict):
    success: NotRequired[bool]
    message: NotRequired[str | None]
    id: NotRequired[int]
