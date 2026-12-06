from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .request_metada_ecs_dto import RequestMetadaEcsDto, RequestMetadaEcsDtoDict
from .request_metada_lambda_dto import RequestMetadaLambdaDto, RequestMetadaLambdaDtoDict


class RequestMetadaAwsDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    account_id: OptionalNullable[str] = Field(default=UNSET, alias="accountId")
    instance_id: OptionalNullable[str] = Field(default=UNSET, alias="instanceId")
    region: OptionalNullable[str] = UNSET
    ecs: Optional[RequestMetadaEcsDto] = UNSET
    lambda_: Optional[RequestMetadaLambdaDto] = Field(default=UNSET, alias="lambda")


class RequestMetadaAwsDtoDict(TypedDict):
    account_id: NotRequired[str | None]
    instance_id: NotRequired[str | None]
    region: NotRequired[str | None]
    ecs: NotRequired[RequestMetadaEcsDtoDict]
    lambda_: NotRequired[RequestMetadaLambdaDtoDict]
