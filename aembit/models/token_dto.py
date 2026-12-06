from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class TokenDto(SdkBaseModel):
    """OAuth2-style access token response with expiration details"""

    model_config = ConfigDict(extra="forbid")

    access_token: str = Field(alias="accessToken")
    """Bearer token for authenticating subsequent API requests"""

    refresh_token: OptionalNullable[str] = Field(default=UNSET, alias="refreshToken")
    """Refresh token to obtain new access tokens for future API authentication requests"""

    token_type: str = Field(alias="tokenType")
    """Token type, typically 'Bearer' for OAuth2-style tokens"""

    expires_in: int = Field(alias="expiresIn")
    """Token expiration time in seconds from issuance"""


class TokenDtoDict(TypedDict):
    access_token: str
    refresh_token: NotRequired[str | None]
    token_type: str
    expires_in: int
