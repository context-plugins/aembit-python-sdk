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
from ..errors.delete_integration2_error import DeleteIntegration2ErrorBody, delete_integration2_error_mapper
from ..errors.get_integration2_error import GetIntegration2ErrorBody, get_integration2_error_mapper
from ..errors.get_integrations2_error import GetIntegrations2ErrorBody, get_integrations2_error_mapper
from ..errors.patch_integration2_error import PatchIntegration2ErrorBody, patch_integration2_error_mapper
from ..errors.post_integration2_error import PostIntegration2ErrorBody, post_integration2_error_mapper
from ..errors.put_integration2_error import PutIntegration2ErrorBody, put_integration2_error_mapper
from ..models.integration_patch_dto import IntegrationPatchDto, IntegrationPatchDtoDict
from ..models.integration_v2_dto_integration_list_dto import IntegrationV2DtoIntegrationListDto
from ..models.unions.api_v2_integrations_request import ApiV2IntegrationsRequest, ApiV2IntegrationsRequestDict
from ..models.unions.api_v2_integrations_response import ApiV2IntegrationsResponse
from ..server.server import Server


class IntegrationV2:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = IntegrationV2WithRawResponse(client, server)

    def delete_integration2(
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
            self._with_raw_response.delete_integration2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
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
            self._with_raw_response.get_integration2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_integrations2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationV2DtoIntegrationListDto:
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
            self._with_raw_response.get_integrations2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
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
            self._with_raw_response.patch_integration2(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_integration2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_integration2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IntegrationV2WithRawResponse:
        return self._with_raw_response


class AsyncIntegrationV2:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncIntegrationV2WithRawResponse(client, server)

    async def delete_integration2(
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
            await self._with_raw_response.delete_integration2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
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
            await self._with_raw_response.get_integration2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_integrations2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationV2DtoIntegrationListDto:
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
            await self._with_raw_response.get_integrations2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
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
            await self._with_raw_response.patch_integration2(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_integration2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2IntegrationsResponse:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_integration2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIntegrationV2WithRawResponse:
        return self._with_raw_response


class IntegrationV2WithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIntegration2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_integration2_error_mapper,
            request_options=request_options,
        )

    def get_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, GetIntegration2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ApiV2IntegrationsResponse],
            error_mapper=get_integration2_error_mapper,
            request_options=request_options,
        )

    def get_integrations2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationV2DtoIntegrationListDto, GetIntegrations2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[IntegrationV2DtoIntegrationListDto],
            error_mapper=get_integrations2_error_mapper,
            request_options=request_options,
        )

    def patch_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, PatchIntegration2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationPatchDto | IntegrationPatchDtoDict | None](body),
            decoder=json_decoder[ApiV2IntegrationsResponse],
            error_mapper=patch_integration2_error_mapper,
            request_options=request_options,
        )

    def post_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, PostIntegration2ErrorBody]:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None](body),
            decoder=json_decoder[ApiV2IntegrationsResponse],
            error_mapper=post_integration2_error_mapper,
            request_options=request_options,
        )

    def put_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, PutIntegration2ErrorBody]:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None](body),
            decoder=json_decoder[ApiV2IntegrationsResponse],
            error_mapper=put_integration2_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationV2WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIntegration2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_integration2_error_mapper,
            request_options=request_options,
        )

    async def get_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, GetIntegration2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ApiV2IntegrationsResponse],
            error_mapper=get_integration2_error_mapper,
            request_options=request_options,
        )

    async def get_integrations2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationV2DtoIntegrationListDto, GetIntegrations2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[IntegrationV2DtoIntegrationListDto],
            error_mapper=get_integrations2_error_mapper,
            request_options=request_options,
        )

    async def patch_integration2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, PatchIntegration2ErrorBody]:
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
            url_template=self._server.default("/api/v2/integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[IntegrationPatchDto | IntegrationPatchDtoDict | None](body),
            decoder=async_json_decoder[ApiV2IntegrationsResponse],
            error_mapper=patch_integration2_error_mapper,
            request_options=request_options,
        )

    async def post_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, PostIntegration2ErrorBody]:
        """Create an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None](body),
            decoder=async_json_decoder[ApiV2IntegrationsResponse],
            error_mapper=post_integration2_error_mapper,
            request_options=request_options,
        )

    async def put_integration2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2IntegrationsResponse, PutIntegration2ErrorBody]:
        """Update an Integration.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: IntegrationV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/integrations"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None](body),
            decoder=async_json_decoder[ApiV2IntegrationsResponse],
            error_mapper=put_integration2_error_mapper,
            request_options=request_options,
        )
