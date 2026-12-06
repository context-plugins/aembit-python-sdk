from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .agent_controller_tag_dto import AgentControllerTagDto, AgentControllerTagDtoDict
from .agent_controller_tls_certificate_dto import AgentControllerTlsCertificateDto, AgentControllerTlsCertificateDtoDict
from .trust_provider_dto_agent_controller_dto import (
    TrustProviderDtoAgentControllerDto,
    TrustProviderDtoAgentControllerDtoDict,
)


class AgentControllerDto(SdkBaseModel):
    """DTO of an individual Agent Controller for Agent Proxy management"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[int] = UNSET
    """ID of the Agent Controller"""

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    """ID of the Agent Controller"""

    created_at: Optional[Date] = Field(default=UNSET, alias="createdAt")
    """Agent Controller creation Timestamp"""

    version: OptionalNullable[str] = UNSET
    """Last reported software version of the Agent Controller"""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """Active status of the Agent Controller"""

    name: str
    """Name of the Agent Controller"""

    description: OptionalNullable[str] = UNSET
    """Description of the Agent Controller"""

    tags: OptionalNullable[list[AgentControllerTagDto]] = UNSET
    """Tags assigned to the Agent Controller"""

    tls_certificates: OptionalNullable[list[AgentControllerTlsCertificateDto]] = Field(
        default=UNSET, alias="tlsCertificates"
    )
    """TLS Certificates associated with the Agent Controller"""

    trust_provider_id: OptionalNullable[UUID] = Field(default=UNSET, alias="trustProviderId")
    """Trust Provider ID of the Agent Controller used for attested authentication"""

    trust_provider: Optional[TrustProviderDtoAgentControllerDto] = Field(default=UNSET, alias="trustProvider")
    """Trust Provider of the Agent Controller used for attested authentication"""

    modified_at: Optional[Date] = Field(default=UNSET, alias="modifiedAt")
    """Agent Controller modification Timestamp"""

    is_healthy: Optional[bool] = Field(default=UNSET, alias="isHealthy")
    """Recently reported Agent Controller Health Status"""

    last_reported_uptime: Optional[int] = Field(default=UNSET, alias="lastReportedUptime")
    """Last Reported Agent Controller Uptime (in seconds)"""

    last_reported_health_time: OptionalNullable[Date] = Field(default=UNSET, alias="lastReportedHealthTime")
    """Last Reported Agent Controller Health Time"""

    allowed_tls_hostname: OptionalNullable[str] = Field(default=UNSET, alias="allowedTlsHostname")
    """Allowed TLS Hostname for Aembit Managed TLS"""


class AgentControllerDtoDict(TypedDict):
    id: NotRequired[int]
    external_id: NotRequired[UUID]
    created_at: NotRequired[Date]
    version: NotRequired[str | None]
    is_active: NotRequired[bool]
    name: str
    description: NotRequired[str | None]
    tags: NotRequired[list[AgentControllerTagDtoDict] | None]
    tls_certificates: NotRequired[list[AgentControllerTlsCertificateDtoDict] | None]
    trust_provider_id: NotRequired[UUID | None]
    trust_provider: NotRequired[TrustProviderDtoAgentControllerDtoDict]
    modified_at: NotRequired[Date]
    is_healthy: NotRequired[bool]
    last_reported_uptime: NotRequired[int]
    last_reported_health_time: NotRequired[Date | None]
    allowed_tls_hostname: NotRequired[str | None]
