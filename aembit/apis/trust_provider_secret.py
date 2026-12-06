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
from ..errors.delete_trust_provider_secret_error import (
    DeleteTrustProviderSecretErrorBody,
    delete_trust_provider_secret_error_mapper,
)
from ..errors.get_trust_provider_secret_error import (
    GetTrustProviderSecretErrorBody,
    get_trust_provider_secret_error_mapper,
)
from ..errors.get_trust_providers_secrets_error import (
    GetTrustProvidersSecretsErrorBody,
    get_trust_providers_secrets_error_mapper,
)
from ..errors.post_trust_provider_secret_error import (
    PostTrustProviderSecretErrorBody,
    post_trust_provider_secret_error_mapper,
)
from ..models.trust_provider_dto import TrustProviderDto
from ..models.trust_provider_secret_dto import TrustProviderSecretDto
from ..models.trust_provider_secret_dto_list_dto import TrustProviderSecretDtoListDto
from ..models.trust_provider_secret_slim_dto import TrustProviderSecretSlimDto, TrustProviderSecretSlimDtoDict
from ..server.server import Server


class TrustProviderSecret:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TrustProviderSecretWithRawResponse(client, server)

    def delete_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Trust Provider Secret

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_trust_provider_secret(
                tp_id, secret_id, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Get a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_trust_provider_secret(
                tp_id, secret_id, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_trust_providers_secrets(
        self,
        tp_id: UUID,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderSecretDtoListDto:
        """Get a page of Trust Provider Secrets.

        Args:
            tp_id: ID of Trust Provider
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Trust Providers Secrets

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_trust_providers_secrets(
                tp_id,
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def post_trust_provider_secret(
        self,
        tp_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustProviderSecretDto:
        """Create a Trust Provider Secret.

        Args:
            tp_id: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Trust Provider Secret

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_trust_provider_secret(
                tp_id, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TrustProviderSecretWithRawResponse:
        return self._with_raw_response


class AsyncTrustProviderSecret:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTrustProviderSecretWithRawResponse(client, server)

    async def delete_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Trust Provider Secret

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_trust_provider_secret(
                tp_id, secret_id, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderDto:
        """Get a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trust Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_trust_provider_secret(
                tp_id, secret_id, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_trust_providers_secrets(
        self,
        tp_id: UUID,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderSecretDtoListDto:
        """Get a page of Trust Provider Secrets.

        Args:
            tp_id: ID of Trust Provider
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Trust Providers Secrets

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_trust_providers_secrets(
                tp_id,
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def post_trust_provider_secret(
        self,
        tp_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustProviderSecretDto:
        """Create a Trust Provider Secret.

        Args:
            tp_id: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Trust Provider Secret

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_trust_provider_secret(
                tp_id, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTrustProviderSecretWithRawResponse:
        return self._with_raw_response


class TrustProviderSecretWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustProviderSecretErrorBody]:
        """Delete a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets/{secretId}"),
            path_params=[param[UUID]("tpId", tp_id), param[UUID]("secretId", secret_id)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_trust_provider_secret_error_mapper,
            request_options=request_options,
        )

    def get_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, GetTrustProviderSecretErrorBody]:
        """Get a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets/{secretId}"),
            path_params=[param[UUID]("tpId", tp_id), param[UUID]("secretId", secret_id)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[TrustProviderDto],
            error_mapper=get_trust_provider_secret_error_mapper,
            request_options=request_options,
        )

    def get_trust_providers_secrets(
        self,
        tp_id: UUID,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderSecretDtoListDto, GetTrustProvidersSecretsErrorBody]:
        """Get a page of Trust Provider Secrets.

        Args:
            tp_id: ID of Trust Provider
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
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets"),
            path_params=[param[UUID]("tpId", tp_id)],
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[TrustProviderSecretDtoListDto],
            error_mapper=get_trust_providers_secrets_error_mapper,
            request_options=request_options,
        )

    def post_trust_provider_secret(
        self,
        tp_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderSecretDto, PostTrustProviderSecretErrorBody]:
        """Create a Trust Provider Secret.

        Args:
            tp_id: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets"),
            path_params=[param[UUID]("tpId", tp_id)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None](body),
            decoder=json_decoder[TrustProviderSecretDto],
            error_mapper=post_trust_provider_secret_error_mapper,
            request_options=request_options,
        )


class AsyncTrustProviderSecretWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustProviderSecretErrorBody]:
        """Delete a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets/{secretId}"),
            path_params=[param[UUID]("tpId", tp_id), param[UUID]("secretId", secret_id)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_trust_provider_secret_error_mapper,
            request_options=request_options,
        )

    async def get_trust_provider_secret(
        self,
        tp_id: UUID,
        secret_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderDto, GetTrustProviderSecretErrorBody]:
        """Get a Trust Provider Secret identified by its ID.

        Args:
            tp_id: ID of Trust Provider
            secret_id: ID of Trust Provider Secret
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets/{secretId}"),
            path_params=[param[UUID]("tpId", tp_id), param[UUID]("secretId", secret_id)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[TrustProviderDto],
            error_mapper=get_trust_provider_secret_error_mapper,
            request_options=request_options,
        )

    async def get_trust_providers_secrets(
        self,
        tp_id: UUID,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderSecretDtoListDto, GetTrustProvidersSecretsErrorBody]:
        """Get a page of Trust Provider Secrets.

        Args:
            tp_id: ID of Trust Provider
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
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets"),
            path_params=[param[UUID]("tpId", tp_id)],
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[TrustProviderSecretDtoListDto],
            error_mapper=get_trust_providers_secrets_error_mapper,
            request_options=request_options,
        )

    async def post_trust_provider_secret(
        self,
        tp_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustProviderSecretDto, PostTrustProviderSecretErrorBody]:
        """Create a Trust Provider Secret.

        Args:
            tp_id: ID of Trust Provider
            x_aembit_resource_set: Value sent with the request.
            body: TrustProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/trust-providers/{tpId}/secrets"),
            path_params=[param[UUID]("tpId", tp_id)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None](body),
            decoder=async_json_decoder[TrustProviderSecretDto],
            error_mapper=post_trust_provider_secret_error_mapper,
            request_options=request_options,
        )
