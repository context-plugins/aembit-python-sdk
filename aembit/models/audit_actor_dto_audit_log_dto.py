from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AuditActorDtoAuditLogDto(SdkBaseModel):
    """Actor DTO of an Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    """The type of Audit Log actor (e.g. User, System, or Role)"""

    display_name: OptionalNullable[str] = Field(default=UNSET, alias="displayName")
    """Fully qualified Audit Log Actor name"""

    user_name: OptionalNullable[str] = Field(default=UNSET, alias="userName")
    email: OptionalNullable[str] = UNSET
    credential_provider_id: OptionalNullable[str] = Field(default=UNSET, alias="credentialProviderId")
    """Credential Provider ID that was used to generate the Role-based Access Token for this Audit Log action"""

    access_policy_id: OptionalNullable[str] = Field(default=UNSET, alias="accessPolicyId")
    """Access Policy ID that was used to generate the Role-based Access Token for this Audit Log action"""


class AuditActorDtoAuditLogDtoDict(TypedDict):
    type_: NotRequired[str | None]
    display_name: NotRequired[str | None]
    user_name: NotRequired[str | None]
    email: NotRequired[str | None]
    credential_provider_id: NotRequired[str | None]
    access_policy_id: NotRequired[str | None]
