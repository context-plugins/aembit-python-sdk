from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogStreamDestinationType(str, Enum):
    AWS_S3_BUCKET = "AwsS3Bucket"
    GCS_BUCKET = "GcsBucket"
    SPLUNK_HTTP_EVENT_COLLECTOR = "SplunkHttpEventCollector"
    CROWDSTRIKE_HTTP_EVENT_COLLECTOR = "CrowdstrikeHttpEventCollector"

    __str__ = str.__str__


LogStreamDestinationTypeOrStr: TypeAlias = Annotated[
    LogStreamDestinationType | str, open_enum_validator(LogStreamDestinationType)
]
