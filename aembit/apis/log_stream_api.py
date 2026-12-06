from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_log_stream_error import DeleteLogStreamErrorBody, delete_log_stream_error_mapper
from ..errors.get_log_stream_error import GetLogStreamErrorBody, get_log_stream_error_mapper
from ..errors.get_log_streams_error import GetLogStreamsErrorBody, get_log_streams_error_mapper
from ..errors.patch_log_stream_error import PatchLogStreamErrorBody, patch_log_stream_error_mapper
from ..errors.post_log_stream_error import PostLogStreamErrorBody, post_log_stream_error_mapper
from ..errors.put_log_stream_error import PutLogStreamErrorBody, put_log_stream_error_mapper
from ..models.log_stream_list_dto import LogStreamListDto
from ..models.log_stream_patch_dto import LogStreamPatchDto, LogStreamPatchDtoDict
from ..models.unions.api_v1_log_streams_request import ApiV1LogStreamsRequest, ApiV1LogStreamsRequestDict
from ..models.unions.api_v1_log_streams_response import ApiV1LogStreamsResponse
from ..server.server import Server


class LogStreamApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = LogStreamApiWithRawResponse(client, server)

    def delete_log_stream(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_log_stream(id_, request_options=request_options))

    def get_log_stream(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1LogStreamsResponse:
        """Get a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_log_stream(id_, request_options=request_options))

    def get_log_streams(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> LogStreamListDto:
        """Get a page of Log Streams.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Log Streams

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_log_streams(
                page=page, per_page=per_page, filter_=filter_, order=order, request_options=request_options
            ),
        )

    def patch_log_stream(
        self,
        id_: UUID,
        *,
        body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LogStreamsResponse:
        """Patch a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            body: LogStreamPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_log_stream(id_, body=body, request_options=request_options))

    def post_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LogStreamsResponse:
        """Create a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_log_stream(body=body, request_options=request_options))

    def put_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LogStreamsResponse:
        """Update a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_log_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> LogStreamApiWithRawResponse:
        return self._with_raw_response


class AsyncLogStreamApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncLogStreamApiWithRawResponse(client, server)

    async def delete_log_stream(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_log_stream(id_, request_options=request_options))

    async def get_log_stream(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1LogStreamsResponse:
        """Get a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_log_stream(id_, request_options=request_options))

    async def get_log_streams(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LogStreamListDto:
        """Get a page of Log Streams.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Log Streams

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_log_streams(
                page=page, per_page=per_page, filter_=filter_, order=order, request_options=request_options
            ),
        )

    async def patch_log_stream(
        self,
        id_: UUID,
        *,
        body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LogStreamsResponse:
        """Patch a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            body: LogStreamPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.patch_log_stream(id_, body=body, request_options=request_options))

    async def post_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LogStreamsResponse:
        """Create a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_log_stream(body=body, request_options=request_options))

    async def put_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LogStreamsResponse:
        """Update a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Log Stream

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_log_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLogStreamApiWithRawResponse:
        return self._with_raw_response


class LogStreamApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_log_stream(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogStreamErrorBody]:
        """Delete a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/log-streams/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_log_stream_error_mapper,
            request_options=request_options,
        )

    def get_log_stream(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1LogStreamsResponse, GetLogStreamErrorBody]:
        """Get a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/log-streams/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[ApiV1LogStreamsResponse],
            error_mapper=get_log_stream_error_mapper,
            request_options=request_options,
        )

    def get_log_streams(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LogStreamListDto, GetLogStreamsErrorBody]:
        """Get a page of Log Streams.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/log-streams"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            decoder=json_decoder[LogStreamListDto],
            error_mapper=get_log_streams_error_mapper,
            request_options=request_options,
        )

    def patch_log_stream(
        self,
        id_: UUID,
        *,
        body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LogStreamsResponse, PatchLogStreamErrorBody]:
        """Patch a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            body: LogStreamPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/log-streams/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LogStreamPatchDto | LogStreamPatchDtoDict | None](body),
            decoder=json_decoder[ApiV1LogStreamsResponse],
            error_mapper=patch_log_stream_error_mapper,
            request_options=request_options,
        )

    def post_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LogStreamsResponse, PostLogStreamErrorBody]:
        """Create a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/log-streams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None](body),
            decoder=json_decoder[ApiV1LogStreamsResponse],
            error_mapper=post_log_stream_error_mapper,
            request_options=request_options,
        )

    def put_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LogStreamsResponse, PutLogStreamErrorBody]:
        """Update a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/log-streams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None](body),
            decoder=json_decoder[ApiV1LogStreamsResponse],
            error_mapper=put_log_stream_error_mapper,
            request_options=request_options,
        )


class AsyncLogStreamApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_log_stream(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogStreamErrorBody]:
        """Delete a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/log-streams/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_log_stream_error_mapper,
            request_options=request_options,
        )

    async def get_log_stream(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1LogStreamsResponse, GetLogStreamErrorBody]:
        """Get a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/log-streams/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[ApiV1LogStreamsResponse],
            error_mapper=get_log_stream_error_mapper,
            request_options=request_options,
        )

    async def get_log_streams(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LogStreamListDto, GetLogStreamsErrorBody]:
        """Get a page of Log Streams.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/log-streams"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            decoder=async_json_decoder[LogStreamListDto],
            error_mapper=get_log_streams_error_mapper,
            request_options=request_options,
        )

    async def patch_log_stream(
        self,
        id_: UUID,
        *,
        body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LogStreamsResponse, PatchLogStreamErrorBody]:
        """Patch a Log Stream identified by its ID.

        Args:
            id_: ID of Log Stream
            body: LogStreamPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/log-streams/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LogStreamPatchDto | LogStreamPatchDtoDict | None](body),
            decoder=async_json_decoder[ApiV1LogStreamsResponse],
            error_mapper=patch_log_stream_error_mapper,
            request_options=request_options,
        )

    async def post_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LogStreamsResponse, PostLogStreamErrorBody]:
        """Create a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/log-streams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None](body),
            decoder=async_json_decoder[ApiV1LogStreamsResponse],
            error_mapper=post_log_stream_error_mapper,
            request_options=request_options,
        )

    async def put_log_stream(
        self,
        *,
        body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LogStreamsResponse, PutLogStreamErrorBody]:
        """Update a Log Stream.

        Args:
            body: LogStreamDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/log-streams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None](body),
            decoder=async_json_decoder[ApiV1LogStreamsResponse],
            error_mapper=put_log_stream_error_mapper,
            request_options=request_options,
        )
