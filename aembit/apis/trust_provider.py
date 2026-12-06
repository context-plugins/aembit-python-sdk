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
from ..errors.delete_trust_provider_error import DeleteTrustProviderErrorBody, delete_trust_provider_error_mapper
from ..errors.get_trust_provider_error import GetTrustProviderErrorBody, get_trust_provider_error_mapper
from ..errors.get_trust_providers_error import GetTrustProvidersErrorBody, get_trust_providers_error_mapper
from ..errors.patch_trust_provider_error import PatchTrustProviderErrorBody, patch_trust_provider_error_mapper
from ..errors.post_trust_provider_error import PostTrustProviderErrorBody, post_trust_provider_error_mapper
from ..errors.put_trust_provider_error import PutTrustProviderErrorBody, put_trust_provider_error_mapper
from ..models.trust_provider_dto import TrustProviderDto, TrustProviderDtoDict
from ..models.trust_provider_list_dto import TrustProviderListDto
from ..models.trust_provider_patch_dto import TrustProviderPatchDto, TrustProviderPatchDtoDict
from ..server.server import Server


class TrustProvider:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TrustProviderWithRawResponse(client, server)

    def delete_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_trust_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Get a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_trust_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_trust_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        active: bool | None = None,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderListDto:
        """Get a page of Trust Providers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            active: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Trust Providers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_trust_providers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                active=active,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Patch a Trust Provider.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_trust_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Create a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_trust_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Update a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_trust_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TrustProviderWithRawResponse:
        return self._with_raw_response


class AsyncTrustProvider:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTrustProviderWithRawResponse(client, server)

    async def delete_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_trust_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Get a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_trust_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_trust_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        active: bool | None = None,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderListDto:
        """Get a page of Trust Providers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            active: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Trust Providers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_trust_providers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                active=active,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Patch a Trust Provider.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_trust_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Create a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_trust_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Update a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_trust_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTrustProviderWithRawResponse:
        return self._with_raw_response


class TrustProviderWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustProviderErrorBody]:
        """Delete a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/trust-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_trust_provider_error_mapper,
            request_options=request_options,
        )

    def get_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, GetTrustProviderErrorBody]:
        """Get a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trust-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[TrustProviderDto],
            error_mapper=get_trust_provider_error_mapper,
            request_options=request_options,
        )

    def get_trust_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        active: bool | None = None,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderListDto, GetTrustProvidersErrorBody]:
        """Get a page of Trust Providers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            active: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trust-providers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
                param[bool | None]("active", active),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[TrustProviderListDto],
            error_mapper=get_trust_providers_error_mapper,
            request_options=request_options,
        )

    def patch_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, PatchTrustProviderErrorBody]:
        """Patch a Trust Provider.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/trust-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderPatchDto | TrustProviderPatchDtoDict | None](body),
            decoder=json_decoder[TrustProviderDto],
            error_mapper=patch_trust_provider_error_mapper,
            request_options=request_options,
        )

    def post_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, PostTrustProviderErrorBody]:
        """Create a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/trust-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderDto | TrustProviderDtoDict | None](body),
            decoder=json_decoder[TrustProviderDto],
            error_mapper=post_trust_provider_error_mapper,
            request_options=request_options,
        )

    def put_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, PutTrustProviderErrorBody]:
        """Update a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/trust-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderDto | TrustProviderDtoDict | None](body),
            decoder=json_decoder[TrustProviderDto],
            error_mapper=put_trust_provider_error_mapper,
            request_options=request_options,
        )


class AsyncTrustProviderWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustProviderErrorBody]:
        """Delete a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/trust-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_trust_provider_error_mapper,
            request_options=request_options,
        )

    async def get_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, GetTrustProviderErrorBody]:
        """Get a Trust Provider identified by its ID.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trust-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[TrustProviderDto],
            error_mapper=get_trust_provider_error_mapper,
            request_options=request_options,
        )

    async def get_trust_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        active: bool | None = None,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderListDto, GetTrustProvidersErrorBody]:
        """Get a page of Trust Providers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            active: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trust-providers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
                param[bool | None]("active", active),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[TrustProviderListDto],
            error_mapper=get_trust_providers_error_mapper,
            request_options=request_options,
        )

    async def patch_trust_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, PatchTrustProviderErrorBody]:
        """Patch a Trust Provider.

        Args:
            id_: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/trust-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderPatchDto | TrustProviderPatchDtoDict | None](body),
            decoder=async_json_decoder[TrustProviderDto],
            error_mapper=patch_trust_provider_error_mapper,
            request_options=request_options,
        )

    async def post_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, PostTrustProviderErrorBody]:
        """Create a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/trust-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderDto | TrustProviderDtoDict | None](body),
            decoder=async_json_decoder[TrustProviderDto],
            error_mapper=post_trust_provider_error_mapper,
            request_options=request_options,
        )

    async def put_trust_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderDto | TrustProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, PutTrustProviderErrorBody]:
        """Update a Trust Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/trust-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderDto | TrustProviderDtoDict | None](body),
            decoder=async_json_decoder[TrustProviderDto],
            error_mapper=put_trust_provider_error_mapper,
            request_options=request_options,
        )
