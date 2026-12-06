from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .role_dto import RoleDto, RoleDtoDict
from .tag_dto import TagDto, TagDtoDict
from .user_tokens_dto import UserTokensDto, UserTokensDtoDict


class UserDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    roles: OptionalNullable[list[UUID]] = UNSET
    roles_details: OptionalNullable[list[RoleDto]] = Field(default=UNSET, alias="rolesDetails")
    first_name: str = Field(alias="firstName")
    last_name: str = Field(alias="lastName")
    phone_number: OptionalNullable[str] = Field(default=UNSET, alias="phoneNumber")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    two_factor_enabled: Optional[bool] = Field(default=UNSET, alias="twoFactorEnabled")
    is_locked: Optional[bool] = Field(default=UNSET, alias="isLocked")
    tags: OptionalNullable[list[TagDto]] = UNSET
    user_tokens: OptionalNullable[list[UserTokensDto]] = Field(default=UNSET, alias="userTokens")


class UserDtoDict(TypedDict):
    email: EmailStr
    external_id: NotRequired[UUID]
    roles: NotRequired[list[UUID] | None]
    roles_details: NotRequired[list[RoleDtoDict] | None]
    first_name: str
    last_name: str
    phone_number: NotRequired[str | None]
    created_at: NotRequired[RFC3339DateTime]
    is_active: NotRequired[bool]
    two_factor_enabled: NotRequired[bool]
    is_locked: NotRequired[bool]
    tags: NotRequired[list[TagDtoDict] | None]
    user_tokens: NotRequired[list[UserTokensDtoDict] | None]
