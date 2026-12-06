from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JsonNodeOptions(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    property_name_case_insensitive: Optional[bool] = Field(default=UNSET, alias="propertyNameCaseInsensitive")


class JsonNodeOptionsDict(TypedDict):
    property_name_case_insensitive: NotRequired[bool]
