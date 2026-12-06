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
from ..errors.delete_server_workload_error import DeleteServerWorkloadErrorBody, delete_server_workload_error_mapper
from ..errors.get_server_workload_error import GetServerWorkloadErrorBody, get_server_workload_error_mapper
from ..errors.get_server_workloads_error import GetServerWorkloadsErrorBody, get_server_workloads_error_mapper
from ..errors.patch_server_workload_error import PatchServerWorkloadErrorBody, patch_server_workload_error_mapper
from ..errors.post_server_workload_error import PostServerWorkloadErrorBody, post_server_workload_error_mapper
from ..errors.put_server_workload_error import PutServerWorkloadErrorBody, put_server_workload_error_mapper
from ..models.entity_patch_dto import EntityPatchDto, EntityPatchDtoDict
from ..models.server_workload_external_dto import ServerWorkloadExternalDto, ServerWorkloadExternalDtoDict
from ..models.server_workload_list_dto import ServerWorkloadListDto
from ..server.server import Server


class ServerWorkload:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ServerWorkloadWithRawResponse(client, server)

    def delete_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_server_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Get a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_server_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_server_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ServerWorkloadListDto:
        """Get a page of Server Workloads.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Server Workloads

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_server_workloads(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: EntityPatchDto | EntityPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Patch a Server Workload.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            body: EntityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_server_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Create a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_server_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Update a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_server_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ServerWorkloadWithRawResponse:
        return self._with_raw_response


class AsyncServerWorkload:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncServerWorkloadWithRawResponse(client, server)

    async def delete_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_server_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Get a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_server_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_server_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ServerWorkloadListDto:
        """Get a page of Server Workloads.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Server Workloads

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_server_workloads(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: EntityPatchDto | EntityPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Patch a Server Workload.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            body: EntityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_server_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Create a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_server_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ServerWorkloadExternalDto:
        """Update a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Server Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_server_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncServerWorkloadWithRawResponse:
        return self._with_raw_response


class ServerWorkloadWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerWorkloadErrorBody]:
        """Delete a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/server-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_server_workload_error_mapper,
            request_options=request_options,
        )

    def get_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, GetServerWorkloadErrorBody]:
        """Get a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/server-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ServerWorkloadExternalDto],
            error_mapper=get_server_workload_error_mapper,
            request_options=request_options,
        )

    def get_server_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadListDto, GetServerWorkloadsErrorBody]:
        """Get a page of Server Workloads.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/server-workloads"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ServerWorkloadListDto],
            error_mapper=get_server_workloads_error_mapper,
            request_options=request_options,
        )

    def patch_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: EntityPatchDto | EntityPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, PatchServerWorkloadErrorBody]:
        """Patch a Server Workload.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            body: EntityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/server-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[EntityPatchDto | EntityPatchDtoDict | None](body),
            decoder=json_decoder[ServerWorkloadExternalDto],
            error_mapper=patch_server_workload_error_mapper,
            request_options=request_options,
        )

    def post_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, PostServerWorkloadErrorBody]:
        """Create a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/server-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None](body),
            decoder=json_decoder[ServerWorkloadExternalDto],
            error_mapper=post_server_workload_error_mapper,
            request_options=request_options,
        )

    def put_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, PutServerWorkloadErrorBody]:
        """Update a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/server-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None](body),
            decoder=json_decoder[ServerWorkloadExternalDto],
            error_mapper=put_server_workload_error_mapper,
            request_options=request_options,
        )


class AsyncServerWorkloadWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerWorkloadErrorBody]:
        """Delete a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/server-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_server_workload_error_mapper,
            request_options=request_options,
        )

    async def get_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, GetServerWorkloadErrorBody]:
        """Get a Server Workload identified by its ID.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/server-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ServerWorkloadExternalDto],
            error_mapper=get_server_workload_error_mapper,
            request_options=request_options,
        )

    async def get_server_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadListDto, GetServerWorkloadsErrorBody]:
        """Get a page of Server Workloads.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/server-workloads"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ServerWorkloadListDto],
            error_mapper=get_server_workloads_error_mapper,
            request_options=request_options,
        )

    async def patch_server_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: EntityPatchDto | EntityPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, PatchServerWorkloadErrorBody]:
        """Patch a Server Workload.

        Args:
            id_: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            body: EntityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/server-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[EntityPatchDto | EntityPatchDtoDict | None](body),
            decoder=async_json_decoder[ServerWorkloadExternalDto],
            error_mapper=patch_server_workload_error_mapper,
            request_options=request_options,
        )

    async def post_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, PostServerWorkloadErrorBody]:
        """Create a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/server-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None](body),
            decoder=async_json_decoder[ServerWorkloadExternalDto],
            error_mapper=post_server_workload_error_mapper,
            request_options=request_options,
        )

    async def put_server_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ServerWorkloadExternalDto, PutServerWorkloadErrorBody]:
        """Update a Server Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ServerWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/server-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None](body),
            decoder=async_json_decoder[ServerWorkloadExternalDto],
            error_mapper=put_server_workload_error_mapper,
            request_options=request_options,
        )
