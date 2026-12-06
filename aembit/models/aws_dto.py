from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .aws_ecs_dto import AwsEcsDto, AwsEcsDtoDict
from .lambda_dto import LambdaDto, LambdaDtoDict
from .sts_get_caller_identity_dto import StsGetCallerIdentityDto, StsGetCallerIdentityDtoDict


class AwsDto(SdkBaseModel):
    """AWS-specific attestation data for Client Workload identification"""

    model_config = ConfigDict(extra="forbid")

    instance_identity_document: OptionalNullable[str] = Field(default=UNSET, alias="instanceIdentityDocument")
    """Base64-encoded AWS instance identity document"""

    instance_identity_document_signature: OptionalNullable[str] = Field(
        default=UNSET, alias="instanceIdentityDocumentSignature"
    )
    """Base64-encoded signature for AWS instance identity document verification"""

    lambda_: Optional[LambdaDto] = Field(default=UNSET, alias="lambda")
    """AWS Lambda function information for serverless workload attestation"""

    ecs: Optional[AwsEcsDto] = UNSET
    """AWS ECS container and task metadata for workload attestation"""

    sts_get_caller_identity: Optional[StsGetCallerIdentityDto] = Field(default=UNSET, alias="stsGetCallerIdentity")
    """AWS STS GetCallerIdentity request data for identity verification"""


class AwsDtoDict(TypedDict):
    instance_identity_document: NotRequired[str | None]
    instance_identity_document_signature: NotRequired[str | None]
    lambda_: NotRequired[LambdaDtoDict]
    ecs: NotRequired[AwsEcsDtoDict]
    sts_get_caller_identity: NotRequired[StsGetCallerIdentityDtoDict]
