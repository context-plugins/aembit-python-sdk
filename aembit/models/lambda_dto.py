from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class LambdaDto(SdkBaseModel):
    """AWS Lambda function information for serverless workload attestation"""

    model_config = ConfigDict(extra="forbid")

    arn: OptionalNullable[str] = UNSET
    """AWS Lambda function ARN"""


class LambdaDtoDict(TypedDict):
    arn: NotRequired[str | None]
