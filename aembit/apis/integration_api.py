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
from ..errors.delete_integration_error import DeleteIntegrationErrorBody, delete_integration_error_mapper
from ..errors.get_integration_error import GetIntegrationErrorBody, get_integration_error_mapper
from ..errors.get_integrations_error import GetIntegrationsErrorBody, get_integrations_error_mapper
from ..errors.patch_integration_error import PatchIntegrationErrorBody, patch_integration_error_mapper
from ..errors.post_integration_error import PostIntegrationErrorBody, post_integration_error_mapper
from ..errors.put_integration_error import PutIntegrationErrorBody, put_integration_error_mapper
from ..models.integration_dto import IntegrationDto, IntegrationDtoDict
from ..models.integration_dto_integration_list_dto import IntegrationDtoIntegrationListDto
from ..models.integration_patch_dto import IntegrationPatchDto, IntegrationPatchDtoDict
from ..server.server import Server


class IntegrationApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = IntegrationApiWithRawResponse(client, server)

    def delete_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_integration(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Get an Integration.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_integration(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationDtoIntegrationListDto:
        """Get a page of Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_integrations(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_integration(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_integration(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_integration(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IntegrationApiWithRawResponse:
        return self._with_raw_response


class AsyncIntegrationApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncIntegrationApiWithRawResponse(client, server)

    async def delete_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_integration(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Get an Integration.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_integration(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationDtoIntegrationListDto:
        """Get a page of Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_integrations(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_integration(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_integration(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationDto:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_integration(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIntegrationApiWithRawResponse:
        return self._with_raw_response


class IntegrationApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIntegrationErrorBody]:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    def get_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, GetIntegrationErrorBody]:
        """Get an Integration.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[IntegrationDto],
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    def get_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDtoIntegrationListDto, GetIntegrationsErrorBody]:
        """Get a page of Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[IntegrationDtoIntegrationListDto],
            error_mapper=get_integrations_error_mapper,
            request_options=request_options,
        )

    def patch_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, PatchIntegrationErrorBody]:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationPatchDto | IntegrationPatchDtoDict | None](body),
            decoder=json_decoder[IntegrationDto],
            error_mapper=patch_integration_error_mapper,
            request_options=request_options,
        )

    def post_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, PostIntegrationErrorBody]:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationDto | IntegrationDtoDict | None](body),
            decoder=json_decoder[IntegrationDto],
            error_mapper=post_integration_error_mapper,
            request_options=request_options,
        )

    def put_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, PutIntegrationErrorBody]:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationDto | IntegrationDtoDict | None](body),
            decoder=json_decoder[IntegrationDto],
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIntegrationErrorBody]:
        """Delete an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    async def get_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, GetIntegrationErrorBody]:
        """Get an Integration.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[IntegrationDto],
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    async def get_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDtoIntegrationListDto, GetIntegrationsErrorBody]:
        """Get a page of Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[IntegrationDtoIntegrationListDto],
            error_mapper=get_integrations_error_mapper,
            request_options=request_options,
        )

    async def patch_integration(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, PatchIntegrationErrorBody]:
        """Patch an Integration as identified by its ID.

        Args:
            id_: ID of Integration
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationPatchDto | IntegrationPatchDtoDict | None](body),
            decoder=async_json_decoder[IntegrationDto],
            error_mapper=patch_integration_error_mapper,
            request_options=request_options,
        )

    async def post_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, PostIntegrationErrorBody]:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationDto | IntegrationDtoDict | None](body),
            decoder=async_json_decoder[IntegrationDto],
            error_mapper=post_integration_error_mapper,
            request_options=request_options,
        )

    async def put_integration(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationDto | IntegrationDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationDto, PutIntegrationErrorBody]:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationDto | IntegrationDtoDict | None](body),
            decoder=async_json_decoder[IntegrationDto],
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )
