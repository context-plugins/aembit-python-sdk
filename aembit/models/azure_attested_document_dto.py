from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AzureAttestedDocumentDto(SdkBaseModel):
    """Azure Instance Metadata Service (IMDS) Attested Data document."""

    model_config = ConfigDict(extra="forbid")

    encoding: OptionalNullable[str] = UNSET
    """The encoding of the IMDS document."""

    signature: OptionalNullable[str] = UNSET
    """The Base64-encoded signature (PKCS7 container) returned by the Azure IMDS 'document' field."""

    nonce: OptionalNullable[str] = UNSET
    """The cryptographic nonce passed to the IMDS endpoint."""


class AzureAttestedDocumentDtoDict(TypedDict):
    encoding: NotRequired[str | None]
    signature: NotRequired[str | None]
    nonce: NotRequired[str | None]
