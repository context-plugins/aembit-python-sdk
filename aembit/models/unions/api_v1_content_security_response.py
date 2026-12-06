from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..crowd_strike_aidr_content_security_dto import (
    CrowdStrikeAidrContentSecurityDto,
    CrowdStrikeAidrContentSecurityDtoDict,
)
from .content_security_dto import ContentSecurityDto, ContentSecurityDtoDict

ApiV1ContentSecurityResponse: TypeAlias = Annotated[
    CrowdStrikeAidrContentSecurityDto | ContentSecurityDto | Unknown, Field(union_mode="left_to_right")
]
"""Individual Content Security"""

ApiV1ContentSecurityResponseDict: TypeAlias = CrowdStrikeAidrContentSecurityDtoDict | ContentSecurityDtoDict
