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
from ..errors.delete_identity_provider_error import (
    DeleteIdentityProviderErrorBody,
    delete_identity_provider_error_mapper,
)
from ..errors.get_identity_provider_error import GetIdentityProviderErrorBody, get_identity_provider_error_mapper
from ..errors.get_identity_provider_verification_error import (
    GetIdentityProviderVerificationErrorBody,
    get_identity_provider_verification_error_mapper,
)
from ..errors.get_identity_providers_error import GetIdentityProvidersErrorBody, get_identity_providers_error_mapper
from ..errors.patch_identity_provider_error import PatchIdentityProviderErrorBody, patch_identity_provider_error_mapper
from ..errors.post_identity_provider_error import PostIdentityProviderErrorBody, post_identity_provider_error_mapper
from ..errors.put_identity_provider_error import PutIdentityProviderErrorBody, put_identity_provider_error_mapper
from ..models.generic_response_dto import GenericResponseDto
from ..models.sso_identity_provider_dto_list_dto import SsoIdentityProviderDtoListDto
from ..models.sso_identity_provider_patch_dto import SsoIdentityProviderPatchDto, SsoIdentityProviderPatchDtoDict
from ..models.unions.api_v1_sso_idps_request import ApiV1SsoIdpsRequest, ApiV1SsoIdpsRequestDict
from ..models.unions.api_v1_sso_idps_response import ApiV1SsoIdpsResponse
from ..server.server import Server


class SsoIdentityProvider:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SsoIdentityProviderWithRawResponse(client, server)

    def delete_identity_provider(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_identity_provider(id_, request_options=request_options))

    def get_identity_provider(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1SsoIdpsResponse:
        """Get a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_identity_provider(id_, request_options=request_options))

    def get_identity_provider_verification(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> GenericResponseDto:
        """Verify the SSO Identity Provider has all necessary configuration data.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SSO Identity Provider verification

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_identity_provider_verification(id_, request_options=request_options))

    def get_identity_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> SsoIdentityProviderDtoListDto:
        """Get a page of SSO Identity Providers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of SSO Identity Providers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_identity_providers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def patch_identity_provider(
        self,
        id_: UUID,
        *,
        body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1SsoIdpsResponse:
        """Patch a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            body: SSOIdentityProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_identity_provider(id_, body=body, request_options=request_options))

    def post_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1SsoIdpsResponse:
        """Create a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_identity_provider(body=body, request_options=request_options))

    def put_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1SsoIdpsResponse:
        """Update a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_identity_provider(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SsoIdentityProviderWithRawResponse:
        return self._with_raw_response


class AsyncSsoIdentityProvider:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSsoIdentityProviderWithRawResponse(client, server)

    async def delete_identity_provider(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_identity_provider(id_, request_options=request_options))

    async def get_identity_provider(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1SsoIdpsResponse:
        """Get a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_identity_provider(id_, request_options=request_options))

    async def get_identity_provider_verification(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GenericResponseDto:
        """Verify the SSO Identity Provider has all necessary configuration data.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SSO Identity Provider verification

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_identity_provider_verification(id_, request_options=request_options)
        )

    async def get_identity_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SsoIdentityProviderDtoListDto:
        """Get a page of SSO Identity Providers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of SSO Identity Providers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_identity_providers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def patch_identity_provider(
        self,
        id_: UUID,
        *,
        body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1SsoIdpsResponse:
        """Patch a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            body: SSOIdentityProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_identity_provider(id_, body=body, request_options=request_options)
        )

    async def post_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1SsoIdpsResponse:
        """Create a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_identity_provider(body=body, request_options=request_options))

    async def put_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1SsoIdpsResponse:
        """Update a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated SSO Identity Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_identity_provider(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSsoIdentityProviderWithRawResponse:
        return self._with_raw_response


class SsoIdentityProviderWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_identity_provider(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIdentityProviderErrorBody]:
        """Delete a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/sso-idps/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_identity_provider_error_mapper,
            request_options=request_options,
        )

    def get_identity_provider(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1SsoIdpsResponse, GetIdentityProviderErrorBody]:
        """Get a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sso-idps/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=get_identity_provider_error_mapper,
            request_options=request_options,
        )

    def get_identity_provider_verification(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GenericResponseDto, GetIdentityProviderVerificationErrorBody]:
        """Verify the SSO Identity Provider has all necessary configuration data.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sso-idps/{id}/verification"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[GenericResponseDto],
            error_mapper=get_identity_provider_verification_error_mapper,
            request_options=request_options,
        )

    def get_identity_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SsoIdentityProviderDtoListDto, GetIdentityProvidersErrorBody]:
        """Get a page of SSO Identity Providers.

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
            url_template=self._server.default("/api/v1/sso-idps"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[SsoIdentityProviderDtoListDto],
            error_mapper=get_identity_providers_error_mapper,
            request_options=request_options,
        )

    def patch_identity_provider(
        self,
        id_: UUID,
        *,
        body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SsoIdpsResponse, PatchIdentityProviderErrorBody]:
        """Patch a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            body: SSOIdentityProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/sso-idps/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None](body),
            decoder=json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=patch_identity_provider_error_mapper,
            request_options=request_options,
        )

    def post_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SsoIdpsResponse, PostIdentityProviderErrorBody]:
        """Create a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/sso-idps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None](body),
            decoder=json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=post_identity_provider_error_mapper,
            request_options=request_options,
        )

    def put_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SsoIdpsResponse, PutIdentityProviderErrorBody]:
        """Update a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/sso-idps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None](body),
            decoder=json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=put_identity_provider_error_mapper,
            request_options=request_options,
        )


class AsyncSsoIdentityProviderWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_identity_provider(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIdentityProviderErrorBody]:
        """Delete a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/sso-idps/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def get_identity_provider(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1SsoIdpsResponse, GetIdentityProviderErrorBody]:
        """Get a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sso-idps/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=get_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def get_identity_provider_verification(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GenericResponseDto, GetIdentityProviderVerificationErrorBody]:
        """Verify the SSO Identity Provider has all necessary configuration data.

        Args:
            id_: ID of SSO Identity Provider
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sso-idps/{id}/verification"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[GenericResponseDto],
            error_mapper=get_identity_provider_verification_error_mapper,
            request_options=request_options,
        )

    async def get_identity_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SsoIdentityProviderDtoListDto, GetIdentityProvidersErrorBody]:
        """Get a page of SSO Identity Providers.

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
            url_template=self._server.default("/api/v1/sso-idps"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[SsoIdentityProviderDtoListDto],
            error_mapper=get_identity_providers_error_mapper,
            request_options=request_options,
        )

    async def patch_identity_provider(
        self,
        id_: UUID,
        *,
        body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SsoIdpsResponse, PatchIdentityProviderErrorBody]:
        """Patch a SSO Identity Provider identified by its ID.

        Args:
            id_: ID of SSO Identity Provider
            body: SSOIdentityProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/sso-idps/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None](body),
            decoder=async_json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=patch_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def post_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SsoIdpsResponse, PostIdentityProviderErrorBody]:
        """Create a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/sso-idps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None](body),
            decoder=async_json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=post_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def put_identity_provider(
        self,
        *,
        body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SsoIdpsResponse, PutIdentityProviderErrorBody]:
        """Update a SSO Identity Provider.

        Args:
            body: SSOIdentityProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/sso-idps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None](body),
            decoder=async_json_decoder[ApiV1SsoIdpsResponse],
            error_mapper=put_identity_provider_error_mapper,
            request_options=request_options,
        )
