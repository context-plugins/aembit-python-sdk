from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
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

LogStreamDto: TypeAlias = Annotated[
    (
        Annotated[LogStreamCrowdstrikeDestinationDto, Tag("CrowdstrikeHttpEventCollector")]
        | Annotated[LogStreamAwss3DestinationDto, Tag("AwsS3Bucket")]
        | Annotated[LogStreamSplunkDestinationDto, Tag("SplunkHttpEventCollector")]
        | Annotated[LogStreamGcsBucketDestinationDto, Tag("GcsBucket")]
        | Unknown
    ),
    WireDiscriminator("type"),
]
"""Individual Log Stream"""

LogStreamDtoDict: TypeAlias = (
    LogStreamCrowdstrikeDestinationDtoDict
    | LogStreamAwss3DestinationDtoDict
    | LogStreamSplunkDestinationDtoDict
    | LogStreamGcsBucketDestinationDtoDict
)
