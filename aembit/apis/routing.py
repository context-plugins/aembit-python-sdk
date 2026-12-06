from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_routing_error import GetRoutingErrorBody, get_routing_error_mapper
from ..errors.get_routings_error import GetRoutingsErrorBody, get_routings_error_mapper
from ..errors.patch_routing_error import PatchRoutingErrorBody, patch_routing_error_mapper
from ..errors.post_routing_error import PostRoutingErrorBody, post_routing_error_mapper
from ..errors.put_routing_error import PutRoutingErrorBody, put_routing_error_mapper
from ..models.routing_dto import RoutingDto, RoutingDtoDict
from ..models.routing_dto_list_dto import RoutingDtoListDto
from ..models.routing_patch_dto import RoutingPatchDto, RoutingPatchDtoDict
from ..server.server import Server


class Routing:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RoutingWithRawResponse(client, server)

    def get_routing(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> RoutingDto:
        """Get a Routing identified by its ID.

        Args:
            id_: ID of Routing
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Routing

        Raises:
            ApiError: Bad Request Not Authenticated Forbidden Not Found Internal Server Error ``error`` is
                ``GenericResponseDto | RawError``."""
        return unwrap(self._with_raw_response.get_routing(id_, request_options=request_options))

    def get_routings(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> RoutingDtoListDto:
        """Get a page of Routings.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Routings

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_routings(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def patch_routing(
        self,
        id_: UUID,
        *,
        body: RoutingPatchDto | RoutingPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RoutingDto:
        """Patch a Routing identified by its ID.

        Args:
            id_: ID of Routing
            body: RoutingPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Routing

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_routing(id_, body=body, request_options=request_options))

    def post_routing(
        self, *, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RoutingDto:
        """Create a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Routing

        Raises:
            ApiError: Bad Request Not Authenticated Forbidden Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_routing(body=body, request_options=request_options))

    def put_routing(
        self, *, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RoutingDto:
        """Update a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Routing

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_routing(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RoutingWithRawResponse:
        return self._with_raw_response


class AsyncRouting:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRoutingWithRawResponse(client, server)

    async def get_routing(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> RoutingDto:
        """Get a Routing identified by its ID.

        Args:
            id_: ID of Routing
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Routing

        Raises:
            ApiError: Bad Request Not Authenticated Forbidden Not Found Internal Server Error ``error`` is
                ``GenericResponseDto | RawError``."""
        return unwrap(await self._with_raw_response.get_routing(id_, request_options=request_options))

    async def get_routings(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RoutingDtoListDto:
        """Get a page of Routings.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Routings

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_routings(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def patch_routing(
        self,
        id_: UUID,
        *,
        body: RoutingPatchDto | RoutingPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RoutingDto:
        """Patch a Routing identified by its ID.

        Args:
            id_: ID of Routing
            body: RoutingPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Routing

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.patch_routing(id_, body=body, request_options=request_options))

    async def post_routing(
        self,
        *,
        body: RoutingDto | RoutingDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RoutingDto:
        """Create a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Routing

        Raises:
            ApiError: Bad Request Not Authenticated Forbidden Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_routing(body=body, request_options=request_options))

    async def put_routing(
        self,
        *,
        body: RoutingDto | RoutingDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RoutingDto:
        """Update a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Routing

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_routing(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRoutingWithRawResponse:
        return self._with_raw_response


class RoutingWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_routing(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RoutingDto, GetRoutingErrorBody]:
        """Get a Routing identified by its ID.

        Args:
            id_: ID of Routing
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/routings/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[RoutingDto],
            error_mapper=get_routing_error_mapper,
            request_options=request_options,
        )

    def get_routings(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RoutingDtoListDto, GetRoutingsErrorBody]:
        """Get a page of Routings.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/routings"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[RoutingDtoListDto],
            error_mapper=get_routings_error_mapper,
            request_options=request_options,
        )

    def patch_routing(
        self,
        id_: UUID,
        *,
        body: RoutingPatchDto | RoutingPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RoutingDto, PatchRoutingErrorBody]:
        """Patch a Routing identified by its ID.

        Args:
            id_: ID of Routing
            body: RoutingPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/routings/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingPatchDto | RoutingPatchDtoDict | None](body),
            decoder=json_decoder[RoutingDto],
            error_mapper=patch_routing_error_mapper,
            request_options=request_options,
        )

    def post_routing(
        self, *, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RoutingDto, PostRoutingErrorBody]:
        """Create a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/routings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingDto | RoutingDtoDict | None](body),
            decoder=json_decoder[RoutingDto],
            error_mapper=post_routing_error_mapper,
            request_options=request_options,
        )

    def put_routing(
        self, *, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RoutingDto, PutRoutingErrorBody]:
        """Update a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/routings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingDto | RoutingDtoDict | None](body),
            decoder=json_decoder[RoutingDto],
            error_mapper=put_routing_error_mapper,
            request_options=request_options,
        )


class AsyncRoutingWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_routing(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RoutingDto, GetRoutingErrorBody]:
        """Get a Routing identified by its ID.

        Args:
            id_: ID of Routing
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/routings/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[RoutingDto],
            error_mapper=get_routing_error_mapper,
            request_options=request_options,
        )

    async def get_routings(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RoutingDtoListDto, GetRoutingsErrorBody]:
        """Get a page of Routings.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/routings"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[RoutingDtoListDto],
            error_mapper=get_routings_error_mapper,
            request_options=request_options,
        )

    async def patch_routing(
        self,
        id_: UUID,
        *,
        body: RoutingPatchDto | RoutingPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RoutingDto, PatchRoutingErrorBody]:
        """Patch a Routing identified by its ID.

        Args:
            id_: ID of Routing
            body: RoutingPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/routings/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingPatchDto | RoutingPatchDtoDict | None](body),
            decoder=async_json_decoder[RoutingDto],
            error_mapper=patch_routing_error_mapper,
            request_options=request_options,
        )

    async def post_routing(
        self,
        *,
        body: RoutingDto | RoutingDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RoutingDto, PostRoutingErrorBody]:
        """Create a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/routings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingDto | RoutingDtoDict | None](body),
            decoder=async_json_decoder[RoutingDto],
            error_mapper=post_routing_error_mapper,
            request_options=request_options,
        )

    async def put_routing(
        self,
        *,
        body: RoutingDto | RoutingDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RoutingDto, PutRoutingErrorBody]:
        """Update a Routing.

        Args:
            body: RoutingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/routings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingDto | RoutingDtoDict | None](body),
            decoder=async_json_decoder[RoutingDto],
            error_mapper=put_routing_error_mapper,
            request_options=request_options,
        )
