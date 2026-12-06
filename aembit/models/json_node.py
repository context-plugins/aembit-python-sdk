from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .json_node_options import JsonNodeOptions, JsonNodeOptionsDict


class JsonNode(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    options: Optional[JsonNodeOptions] = UNSET
    parent: Optional[JsonNode] = UNSET
    root: Optional[JsonNode] = UNSET


class JsonNodeDict(TypedDict):
    options: NotRequired[JsonNodeOptionsDict]
    parent: NotRequired[JsonNodeDict]
    root: NotRequired[JsonNodeDict]
