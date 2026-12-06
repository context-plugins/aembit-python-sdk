from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..crowd_strike_aidr_content_security_dto import (
    CrowdStrikeAidrContentSecurityDto,
    CrowdStrikeAidrContentSecurityDtoDict,
)

ContentSecurityDto: TypeAlias = Annotated[
    Annotated[CrowdStrikeAidrContentSecurityDto, Tag("CrowdStrikeAIDR")] | Unknown, WireDiscriminator("type")
]
"""Individual Content Security"""

ContentSecurityDtoDict: TypeAlias = CrowdStrikeAidrContentSecurityDtoDict
