from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_attested_document_dto import AzureAttestedDocumentDto, AzureAttestedDocumentDtoDict


class AzureAttestationDto(SdkBaseModel):
    """Azure-specific attestation data for Client Workload identification"""

    model_config = ConfigDict(extra="forbid")

    attested_document: Optional[AzureAttestedDocumentDto] = Field(default=UNSET, alias="attestedDocument")
    """Azure Instance Metadata Service (IMDS) Attested Data document."""


class AzureAttestationDtoDict(TypedDict):
    attested_document: NotRequired[AzureAttestedDocumentDtoDict]
