from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..log_stream_awss3_destination_dto import LogStreamAwss3DestinationDto, LogStreamAwss3DestinationDtoDict
from ..log_stream_crowdstrike_destination_dto import (
    LogStreamCrowdstrikeDestinationDto,
    LogStreamCrowdstrikeDestinationDtoDict,
)
from ..log_stream_gcs_bucket_destination_dto import (
    LogStreamGcsBucketDestinationDto,
    LogStreamGcsBucketDestinationDtoDict,
)
from ..log_stream_splunk_destination_dto import LogStreamSplunkDestinationDto, LogStreamSplunkDestinationDtoDict

ApiV1LogStreamsResponse: TypeAlias = Annotated[
    (
        LogStreamCrowdstrikeDestinationDto
        | LogStreamSplunkDestinationDto
        | LogStreamAwss3DestinationDto
        | LogStreamGcsBucketDestinationDto
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]
"""Individual Log Stream"""

ApiV1LogStreamsResponseDict: TypeAlias = (
    LogStreamCrowdstrikeDestinationDtoDict
    | LogStreamSplunkDestinationDtoDict
    | LogStreamAwss3DestinationDtoDict
    | LogStreamGcsBucketDestinationDtoDict
)
