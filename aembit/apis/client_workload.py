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
from ..errors.delete_client_workload_error import DeleteClientWorkloadErrorBody, delete_client_workload_error_mapper
from ..errors.get_client_identifiers_error import GetClientIdentifiersErrorBody, get_client_identifiers_error_mapper
from ..errors.get_client_workload_error import GetClientWorkloadErrorBody, get_client_workload_error_mapper
from ..errors.get_client_workloads_error import GetClientWorkloadsErrorBody, get_client_workloads_error_mapper
from ..errors.patch_client_workload_error import PatchClientWorkloadErrorBody, patch_client_workload_error_mapper
from ..errors.post_client_workload_error import PostClientWorkloadErrorBody, post_client_workload_error_mapper
from ..errors.put_client_workload_error import PutClientWorkloadErrorBody, put_client_workload_error_mapper
from ..models.client_identifier_external_dto import ClientIdentifierExternalDto
from ..models.client_workload_external_dto import ClientWorkloadExternalDto, ClientWorkloadExternalDtoDict
from ..models.client_workload_list_dto import ClientWorkloadListDto
from ..models.client_workload_patch_dto import ClientWorkloadPatchDto, ClientWorkloadPatchDtoDict
from ..server.server import Server


class ClientWorkload:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ClientWorkloadWithRawResponse(client, server)

    def delete_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_client_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_client_identifiers(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ClientIdentifierExternalDto]:
        """Get list of client identifier objects

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Client Identifiers

        Raises:
            ApiError: Bad Request Not Authenticated ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_client_identifiers(request_options=request_options))

    def get_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Get a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_client_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_client_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientWorkloadListDto:
        """Get a page of Client Workloads.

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
            Page of Client Workloads

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_client_workloads(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Patch a Client Workload.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_client_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Create a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_client_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Update a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_client_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ClientWorkloadWithRawResponse:
        return self._with_raw_response


class AsyncClientWorkload:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncClientWorkloadWithRawResponse(client, server)

    async def delete_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_client_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_client_identifiers(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ClientIdentifierExternalDto]:
        """Get list of client identifier objects

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Client Identifiers

        Raises:
            ApiError: Bad Request Not Authenticated ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_client_identifiers(request_options=request_options))

    async def get_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Get a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_client_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_client_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientWorkloadListDto:
        """Get a page of Client Workloads.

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
            Page of Client Workloads

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_client_workloads(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Patch a Client Workload.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_client_workload(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Create a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_client_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientWorkloadExternalDto:
        """Update a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Client Workload

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_client_workload(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncClientWorkloadWithRawResponse:
        return self._with_raw_response


class ClientWorkloadWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteClientWorkloadErrorBody]:
        """Delete a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/client-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_client_workload_error_mapper,
            request_options=request_options,
        )

    def get_client_identifiers(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ClientIdentifierExternalDto], GetClientIdentifiersErrorBody]:
        """Get list of client identifier objects

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/client-workloads/identifiers"),
            decoder=json_decoder[list[ClientIdentifierExternalDto]],
            error_mapper=get_client_identifiers_error_mapper,
            request_options=request_options,
        )

    def get_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, GetClientWorkloadErrorBody]:
        """Get a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/client-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ClientWorkloadExternalDto],
            error_mapper=get_client_workload_error_mapper,
            request_options=request_options,
        )

    def get_client_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadListDto, GetClientWorkloadsErrorBody]:
        """Get a page of Client Workloads.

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
            url_template=self._server.default("/api/v1/client-workloads"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ClientWorkloadListDto],
            error_mapper=get_client_workloads_error_mapper,
            request_options=request_options,
        )

    def patch_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, PatchClientWorkloadErrorBody]:
        """Patch a Client Workload.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/client-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None](body),
            decoder=json_decoder[ClientWorkloadExternalDto],
            error_mapper=patch_client_workload_error_mapper,
            request_options=request_options,
        )

    def post_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, PostClientWorkloadErrorBody]:
        """Create a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/client-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None](body),
            decoder=json_decoder[ClientWorkloadExternalDto],
            error_mapper=post_client_workload_error_mapper,
            request_options=request_options,
        )

    def put_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, PutClientWorkloadErrorBody]:
        """Update a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/client-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None](body),
            decoder=json_decoder[ClientWorkloadExternalDto],
            error_mapper=put_client_workload_error_mapper,
            request_options=request_options,
        )


class AsyncClientWorkloadWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteClientWorkloadErrorBody]:
        """Delete a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/client-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_client_workload_error_mapper,
            request_options=request_options,
        )

    async def get_client_identifiers(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ClientIdentifierExternalDto], GetClientIdentifiersErrorBody]:
        """Get list of client identifier objects

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/client-workloads/identifiers"),
            decoder=async_json_decoder[list[ClientIdentifierExternalDto]],
            error_mapper=get_client_identifiers_error_mapper,
            request_options=request_options,
        )

    async def get_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, GetClientWorkloadErrorBody]:
        """Get a Client Workload identified by its ID.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/client-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ClientWorkloadExternalDto],
            error_mapper=get_client_workload_error_mapper,
            request_options=request_options,
        )

    async def get_client_workloads(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadListDto, GetClientWorkloadsErrorBody]:
        """Get a page of Client Workloads.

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
            url_template=self._server.default("/api/v1/client-workloads"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ClientWorkloadListDto],
            error_mapper=get_client_workloads_error_mapper,
            request_options=request_options,
        )

    async def patch_client_workload(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, PatchClientWorkloadErrorBody]:
        """Patch a Client Workload.

        Args:
            id_: ID of Client Workload
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/client-workloads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None](body),
            decoder=async_json_decoder[ClientWorkloadExternalDto],
            error_mapper=patch_client_workload_error_mapper,
            request_options=request_options,
        )

    async def post_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, PostClientWorkloadErrorBody]:
        """Create a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/client-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None](body),
            decoder=async_json_decoder[ClientWorkloadExternalDto],
            error_mapper=post_client_workload_error_mapper,
            request_options=request_options,
        )

    async def put_client_workload(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientWorkloadExternalDto, PutClientWorkloadErrorBody]:
        """Update a Client Workload.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: ClientWorkloadExternalDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/client-workloads"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None](body),
            decoder=async_json_decoder[ClientWorkloadExternalDto],
            error_mapper=put_client_workload_error_mapper,
            request_options=request_options,
        )
