from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class TrustProviderMatchRuleDto(SdkBaseModel):
    """Individual Match Rule to enforce during Trust Provider attestation"""

    model_config = ConfigDict(extra="forbid")

    attribute: str
    """Match Rule Attribute"""

    value: str
    """Match Rule Attribute Value"""

    key: OptionalNullable[str] = UNSET
    """Match Rule Attribute Key"""


class TrustProviderMatchRuleDtoDict(TypedDict):
    attribute: str
    value: str
    key: NotRequired[str | None]
