from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .authorization_event_atttestation_result_dto import (
    AuthorizationEventAtttestationResultDto,
    AuthorizationEventAtttestationResultDtoDict,
)
from .authorization_event_cp_result_dto_authorization_event_dto import (
    AuthorizationEventCpResultDtoAuthorizationEventDto,
    AuthorizationEventCpResultDtoAuthorizationEventDtoDict,
)
from .authorization_event_data_meta_dto_authorization_event_dto import (
    AuthorizationEventDataMetaDtoAuthorizationEventDto,
    AuthorizationEventDataMetaDtoAuthorizationEventDtoDict,
)
from .authorization_event_entity_result_dto import (
    AuthorizationEventEntityResultDto,
    AuthorizationEventEntityResultDtoDict,
)
from .authorization_event_entity_result_dto_authorization_event_dto import (
    AuthorizationEventEntityResultDtoAuthorizationEventDto,
    AuthorizationEventEntityResultDtoAuthorizationEventDtoDict,
)
from .authorization_event_entity_result_dto_authorization_event_dto_variant_muzteg import (
    AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantMuzteg,
    AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantMuztegDict,
)
from .authorization_event_entity_result_dto_authorization_event_dto_variant_pswnjv import (
    AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantPswnjv,
    AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantPswnjvDict,
)
from .authorization_event_environment_data_dto import (
    AuthorizationEventEnvironmentDataDto,
    AuthorizationEventEnvironmentDataDtoDict,
)
from .authorization_event_outcome_dto_authorization_event_dto import (
    AuthorizationEventOutcomeDtoAuthorizationEventDto,
    AuthorizationEventOutcomeDtoAuthorizationEventDtoDict,
)
from .client_request_dto_authorization_event_dto import (
    ClientRequestDtoAuthorizationEventDto,
    ClientRequestDtoAuthorizationEventDtoDict,
)


class AuthorizationEventDto(SdkBaseModel):
    """An individual Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    authorization_chain: OptionalNullable[list[str]] = Field(default=UNSET, alias="authorizationChain")
    meta: Optional[AuthorizationEventDataMetaDtoAuthorizationEventDto] = UNSET
    """Metadata for an individual Aembit Access Authorization Event"""

    outcome: Optional[AuthorizationEventOutcomeDtoAuthorizationEventDto] = UNSET
    """Outcome information for an individual Aembit Access Authorization Event"""

    client_request: Optional[ClientRequestDtoAuthorizationEventDto] = Field(default=UNSET, alias="clientRequest")
    """Client Request information for an individual Aembit Access Authorization Event"""

    environment: Optional[AuthorizationEventEnvironmentDataDto] = UNSET
    client_workload: Optional[AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantPswnjv] = Field(
        default=UNSET, alias="clientWorkload"
    )
    """Client Workload information for an individual Aembit Access Authorization Event"""

    client_workloads: OptionalNullable[list[AuthorizationEventEntityResultDto]] = Field(
        default=UNSET, alias="clientWorkloads"
    )
    """Client Workload information for an individual Aembit Access Authorization Event"""

    server_workload: Optional[AuthorizationEventEntityResultDtoAuthorizationEventDto] = Field(
        default=UNSET, alias="serverWorkload"
    )
    """Server Workload information for an individual Aembit Access Authorization Event"""

    server_workloads: OptionalNullable[list[AuthorizationEventEntityResultDto]] = Field(
        default=UNSET, alias="serverWorkloads"
    )
    """Server Workload information for an individual Aembit Access Authorization Event"""

    access_policy: Optional[AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantMuzteg] = Field(
        default=UNSET, alias="accessPolicy"
    )
    """Access Policy information for an individual Aembit Access Authorization Event"""

    access_policies: OptionalNullable[list[AuthorizationEventEntityResultDto]] = Field(
        default=UNSET, alias="accessPolicies"
    )
    """Access Policy information for an individual Aembit Access Authorization Event"""

    trust_providers: OptionalNullable[list[AuthorizationEventAtttestationResultDto]] = Field(
        default=UNSET, alias="trustProviders"
    )
    """Trust Provider information for an individual Aembit Access Authorization Event"""

    access_conditions: OptionalNullable[list[AuthorizationEventAtttestationResultDto]] = Field(
        default=UNSET, alias="accessConditions"
    )
    """Access Condition information for an individual Aembit Access Authorization Event"""

    content_security: OptionalNullable[list[AuthorizationEventAtttestationResultDto]] = Field(
        default=UNSET, alias="contentSecurity"
    )
    """Content Security information for an individual Aembit Access Authorization Event"""

    credential_provider: Optional[AuthorizationEventCpResultDtoAuthorizationEventDto] = Field(
        default=UNSET, alias="credentialProvider"
    )
    """Credential Provider information for an individual Aembit Access Authorization Event"""

    user: OptionalNullable[str] = UNSET
    """User information of the Aembit Access Authorization Event"""


class AuthorizationEventDtoDict(TypedDict):
    authorization_chain: NotRequired[list[str] | None]
    meta: NotRequired[AuthorizationEventDataMetaDtoAuthorizationEventDtoDict]
    outcome: NotRequired[AuthorizationEventOutcomeDtoAuthorizationEventDtoDict]
    client_request: NotRequired[ClientRequestDtoAuthorizationEventDtoDict]
    environment: NotRequired[AuthorizationEventEnvironmentDataDtoDict]
    client_workload: NotRequired[AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantPswnjvDict]
    client_workloads: NotRequired[list[AuthorizationEventEntityResultDtoDict] | None]
    server_workload: NotRequired[AuthorizationEventEntityResultDtoAuthorizationEventDtoDict]
    server_workloads: NotRequired[list[AuthorizationEventEntityResultDtoDict] | None]
    access_policy: NotRequired[AuthorizationEventEntityResultDtoAuthorizationEventDtoVariantMuztegDict]
    access_policies: NotRequired[list[AuthorizationEventEntityResultDtoDict] | None]
    trust_providers: NotRequired[list[AuthorizationEventAtttestationResultDtoDict] | None]
    access_conditions: NotRequired[list[AuthorizationEventAtttestationResultDtoDict] | None]
    content_security: NotRequired[list[AuthorizationEventAtttestationResultDtoDict] | None]
    credential_provider: NotRequired[AuthorizationEventCpResultDtoAuthorizationEventDtoDict]
    user: NotRequired[str | None]
