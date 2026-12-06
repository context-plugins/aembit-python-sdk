from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AgentControllerTlsCertificateDto(SdkBaseModel):
    """Agent Controller TLS Certificate information"""

    model_config = ConfigDict(extra="forbid")

    subject: str
    """Subject of the Certificate"""

    serial_number: str = Field(alias="serialNumber")
    """Serial Number of the Certificate"""

    thumbprint: str
    """Thumbprint of the Certificate"""

    not_before: RFC3339DateTime = Field(alias="notBefore")
    """Creation Timestamp of the Certificate"""

    not_after: RFC3339DateTime = Field(alias="notAfter")
    """Expiration Timestamp of the Certificate"""

    host_name: str = Field(alias="hostName")
    """Last reported Hostname for the Agent Controller"""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Creation Timestamp for this Agent Controller TLS Certificate"""

    is_managed_by_aembit: Optional[bool] = Field(default=UNSET, alias="isManagedByAembit")
    """True if the Agent Controller TLS Certificate is managed by Aembit"""


class AgentControllerTlsCertificateDtoDict(TypedDict):
    subject: str
    serial_number: str
    thumbprint: str
    not_before: RFC3339DateTime
    not_after: RFC3339DateTime
    host_name: str
    created_at: RFC3339DateTime
    is_managed_by_aembit: NotRequired[bool]
