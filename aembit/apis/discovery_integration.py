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
from ..errors.delete_discovery_integration_error import (
    DeleteDiscoveryIntegrationErrorBody,
    delete_discovery_integration_error_mapper,
)
from ..errors.get_discovery_integration_error import (
    GetDiscoveryIntegrationErrorBody,
    get_discovery_integration_error_mapper,
)
from ..errors.get_discovery_integrations_error import (
    GetDiscoveryIntegrationsErrorBody,
    get_discovery_integrations_error_mapper,
)
from ..errors.patch_discovery_integration_error import (
    PatchDiscoveryIntegrationErrorBody,
    patch_discovery_integration_error_mapper,
)
from ..errors.post_discovery_integration_error import (
    PostDiscoveryIntegrationErrorBody,
    post_discovery_integration_error_mapper,
)
from ..errors.put_discovery_integration_error import (
    PutDiscoveryIntegrationErrorBody,
    put_discovery_integration_error_mapper,
)
from ..models.discovery_integration_dto import DiscoveryIntegrationDto, DiscoveryIntegrationDtoDict
from ..models.discovery_integration_list_dto import DiscoveryIntegrationListDto
from ..models.discovery_integration_patch_dto import DiscoveryIntegrationPatchDto, DiscoveryIntegrationPatchDtoDict
from ..server.server import Server


class DiscoveryIntegration:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DiscoveryIntegrationWithRawResponse(client, server)

    def delete_discovery_integration(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_discovery_integration(id_, request_options=request_options))

    def get_discovery_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> DiscoveryIntegrationDto:
        """Get an Integration.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_discovery_integration(id_, request_options=request_options))

    def get_discovery_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationListDto:
        """Get a page of Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_discovery_integrations(
                page=page, per_page=per_page, filter_=filter_, order=order, request_options=request_options
            ),
        )

    def patch_discovery_integration(
        self,
        id_: UUID,
        *,
        body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationDto:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            body: DiscoveryIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_discovery_integration(id_, body=body, request_options=request_options)
        )

    def post_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationDto:
        """Create an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_discovery_integration(body=body, request_options=request_options))

    def put_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationDto:
        """Update an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_discovery_integration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DiscoveryIntegrationWithRawResponse:
        return self._with_raw_response


class AsyncDiscoveryIntegration:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDiscoveryIntegrationWithRawResponse(client, server)

    async def delete_discovery_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_discovery_integration(id_, request_options=request_options))

    async def get_discovery_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DiscoveryIntegrationDto:
        """Get an Integration.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_discovery_integration(id_, request_options=request_options))

    async def get_discovery_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationListDto:
        """Get a page of Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_discovery_integrations(
                page=page, per_page=per_page, filter_=filter_, order=order, request_options=request_options
            ),
        )

    async def patch_discovery_integration(
        self,
        id_: UUID,
        *,
        body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationDto:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            body: DiscoveryIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_discovery_integration(id_, body=body, request_options=request_options)
        )

    async def post_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationDto:
        """Create an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_discovery_integration(body=body, request_options=request_options)
        )

    async def put_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DiscoveryIntegrationDto:
        """Update an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_discovery_integration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDiscoveryIntegrationWithRawResponse:
        return self._with_raw_response


class DiscoveryIntegrationWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_discovery_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDiscoveryIntegrationErrorBody]:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/discovery-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_discovery_integration_error_mapper,
            request_options=request_options,
        )

    def get_discovery_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DiscoveryIntegrationDto, GetDiscoveryIntegrationErrorBody]:
        """Get an Integration.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/discovery-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[DiscoveryIntegrationDto],
            error_mapper=get_discovery_integration_error_mapper,
            request_options=request_options,
        )

    def get_discovery_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationListDto, GetDiscoveryIntegrationsErrorBody]:
        """Get a page of Integrations.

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
            url_template=self._server.default("/api/v1/discovery-integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            decoder=json_decoder[DiscoveryIntegrationListDto],
            error_mapper=get_discovery_integrations_error_mapper,
            request_options=request_options,
        )

    def patch_discovery_integration(
        self,
        id_: UUID,
        *,
        body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationDto, PatchDiscoveryIntegrationErrorBody]:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            body: DiscoveryIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/discovery-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None](body),
            decoder=json_decoder[DiscoveryIntegrationDto],
            error_mapper=patch_discovery_integration_error_mapper,
            request_options=request_options,
        )

    def post_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationDto, PostDiscoveryIntegrationErrorBody]:
        """Create an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/discovery-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None](body),
            decoder=json_decoder[DiscoveryIntegrationDto],
            error_mapper=post_discovery_integration_error_mapper,
            request_options=request_options,
        )

    def put_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationDto, PutDiscoveryIntegrationErrorBody]:
        """Update an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/discovery-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None](body),
            decoder=json_decoder[DiscoveryIntegrationDto],
            error_mapper=put_discovery_integration_error_mapper,
            request_options=request_options,
        )


class AsyncDiscoveryIntegrationWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_discovery_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDiscoveryIntegrationErrorBody]:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/discovery-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_discovery_integration_error_mapper,
            request_options=request_options,
        )

    async def get_discovery_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DiscoveryIntegrationDto, GetDiscoveryIntegrationErrorBody]:
        """Get an Integration.

        Args:
            id_: ID of Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/discovery-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[DiscoveryIntegrationDto],
            error_mapper=get_discovery_integration_error_mapper,
            request_options=request_options,
        )

    async def get_discovery_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationListDto, GetDiscoveryIntegrationsErrorBody]:
        """Get a page of Integrations.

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
            url_template=self._server.default("/api/v1/discovery-integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            decoder=async_json_decoder[DiscoveryIntegrationListDto],
            error_mapper=get_discovery_integrations_error_mapper,
            request_options=request_options,
        )

    async def patch_discovery_integration(
        self,
        id_: UUID,
        *,
        body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationDto, PatchDiscoveryIntegrationErrorBody]:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            body: DiscoveryIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/discovery-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None](body),
            decoder=async_json_decoder[DiscoveryIntegrationDto],
            error_mapper=patch_discovery_integration_error_mapper,
            request_options=request_options,
        )

    async def post_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationDto, PostDiscoveryIntegrationErrorBody]:
        """Create an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/discovery-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None](body),
            decoder=async_json_decoder[DiscoveryIntegrationDto],
            error_mapper=post_discovery_integration_error_mapper,
            request_options=request_options,
        )

    async def put_discovery_integration(
        self,
        *,
        body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DiscoveryIntegrationDto, PutDiscoveryIntegrationErrorBody]:
        """Update an Integration.

        Args:
            body: DiscoveryIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/discovery-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None](body),
            decoder=async_json_decoder[DiscoveryIntegrationDto],
            error_mapper=put_discovery_integration_error_mapper,
            request_options=request_options,
        )
