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
from ..errors.delete_credential_provider2_error import (
    DeleteCredentialProvider2ErrorBody,
    delete_credential_provider2_error_mapper,
)
from ..errors.get_credential_provider2_error import (
    GetCredentialProvider2ErrorBody,
    get_credential_provider2_error_mapper,
)
from ..errors.get_credential_provider_authorization_v2_error import (
    GetCredentialProviderAuthorizationV2ErrorBody,
    get_credential_provider_authorization_v2_error_mapper,
)
from ..errors.get_credential_provider_verification_v2_error import (
    GetCredentialProviderVerificationV2ErrorBody,
    get_credential_provider_verification_v2_error_mapper,
)
from ..errors.get_credential_providers_v2_error import (
    GetCredentialProvidersV2ErrorBody,
    get_credential_providers_v2_error_mapper,
)
from ..errors.patch_credential_provider_v2_error import (
    PatchCredentialProviderV2ErrorBody,
    patch_credential_provider_v2_error_mapper,
)
from ..errors.post_credential_provider2_error import (
    PostCredentialProvider2ErrorBody,
    post_credential_provider2_error_mapper,
)
from ..errors.put_credential_provider2_error import (
    PutCredentialProvider2ErrorBody,
    put_credential_provider2_error_mapper,
)
from ..models.credential_provider_patch_dto import CredentialProviderPatchDto, CredentialProviderPatchDtoDict
from ..models.credential_provider_v2_dto_credential_provider_list_dto import (
    CredentialProviderV2DtoCredentialProviderListDto,
)
from ..models.generic_response_dto import GenericResponseDto
from ..models.unions.api_v2_credential_providers_request import (
    ApiV2CredentialProvidersRequest,
    ApiV2CredentialProvidersRequestDict,
)
from ..models.unions.api_v2_credential_providers_response import ApiV2CredentialProvidersResponse
from ..server.server import Server


class CredentialProviderV2:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CredentialProviderV2WithRawResponse(client, server)

    def delete_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_credential_provider2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_provider_authorization_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Get a Credential Provider Authorization URL identified by the Credential Provider ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_credential_provider_authorization_v2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_provider_verification_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericResponseDto:
        """Verify the Credential Provider will successfully return a credential.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Details on the verification of a Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_credential_provider_verification_v2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Get a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_credential_provider2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_providers_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialProviderV2DtoCredentialProviderListDto:
        """Get a page of Credential Providers.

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
            Page of Credential Providers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_credential_providers_v2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_credential_provider_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Patch a Credential Provider.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_credential_provider_v2(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_credential_provider2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_credential_provider2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CredentialProviderV2WithRawResponse:
        return self._with_raw_response


class AsyncCredentialProviderV2:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCredentialProviderV2WithRawResponse(client, server)

    async def delete_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_credential_provider2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_provider_authorization_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Get a Credential Provider Authorization URL identified by the Credential Provider ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_provider_authorization_v2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_provider_verification_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericResponseDto:
        """Verify the Credential Provider will successfully return a credential.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Details on the verification of a Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_provider_verification_v2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Get a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_provider2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_providers_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialProviderV2DtoCredentialProviderListDto:
        """Get a page of Credential Providers.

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
            Page of Credential Providers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_providers_v2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_credential_provider_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Patch a Credential Provider.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_credential_provider_v2(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_credential_provider2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2CredentialProvidersResponse:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_credential_provider2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCredentialProviderV2WithRawResponse:
        return self._with_raw_response


class CredentialProviderV2WithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCredentialProvider2ErrorBody]:
        """Delete a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v2/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_credential_provider2_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_authorization_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialProviderAuthorizationV2ErrorBody]:
        """Get a Credential Provider Authorization URL identified by the Credential Provider ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/credential-providers/{id}/authorize"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=empty_response,
            error_mapper=get_credential_provider_authorization_v2_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_verification_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponseDto, GetCredentialProviderVerificationV2ErrorBody]:
        """Verify the Credential Provider will successfully return a credential.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/credential-providers/{id}/verification"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[GenericResponseDto],
            error_mapper=get_credential_provider_verification_v2_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, GetCredentialProvider2ErrorBody]:
        """Get a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=get_credential_provider2_error_mapper,
            request_options=request_options,
        )

    def get_credential_providers_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderV2DtoCredentialProviderListDto, GetCredentialProvidersV2ErrorBody]:
        """Get a page of Credential Providers.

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
            url_template=self._server.default("/api/v2/credential-providers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[CredentialProviderV2DtoCredentialProviderListDto],
            error_mapper=get_credential_providers_v2_error_mapper,
            request_options=request_options,
        )

    def patch_credential_provider_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, PatchCredentialProviderV2ErrorBody]:
        """Patch a Credential Provider.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v2/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None](body),
            decoder=json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=patch_credential_provider_v2_error_mapper,
            request_options=request_options,
        )

    def post_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, PostCredentialProvider2ErrorBody]:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None](body),
            decoder=json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=post_credential_provider2_error_mapper,
            request_options=request_options,
        )

    def put_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, PutCredentialProvider2ErrorBody]:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None](body),
            decoder=json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=put_credential_provider2_error_mapper,
            request_options=request_options,
        )


class AsyncCredentialProviderV2WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCredentialProvider2ErrorBody]:
        """Delete a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v2/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_credential_provider2_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_authorization_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialProviderAuthorizationV2ErrorBody]:
        """Get a Credential Provider Authorization URL identified by the Credential Provider ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/credential-providers/{id}/authorize"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_empty_response,
            error_mapper=get_credential_provider_authorization_v2_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_verification_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponseDto, GetCredentialProviderVerificationV2ErrorBody]:
        """Verify the Credential Provider will successfully return a credential.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/credential-providers/{id}/verification"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[GenericResponseDto],
            error_mapper=get_credential_provider_verification_v2_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, GetCredentialProvider2ErrorBody]:
        """Get a Credential Provider identified by its ID.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=get_credential_provider2_error_mapper,
            request_options=request_options,
        )

    async def get_credential_providers_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderV2DtoCredentialProviderListDto, GetCredentialProvidersV2ErrorBody]:
        """Get a page of Credential Providers.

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
            url_template=self._server.default("/api/v2/credential-providers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[CredentialProviderV2DtoCredentialProviderListDto],
            error_mapper=get_credential_providers_v2_error_mapper,
            request_options=request_options,
        )

    async def patch_credential_provider_v2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, PatchCredentialProviderV2ErrorBody]:
        """Patch a Credential Provider.

        Args:
            id_: ID of Credential Provider
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v2/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None](body),
            decoder=async_json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=patch_credential_provider_v2_error_mapper,
            request_options=request_options,
        )

    async def post_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, PostCredentialProvider2ErrorBody]:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None](body),
            decoder=async_json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=post_credential_provider2_error_mapper,
            request_options=request_options,
        )

    async def put_credential_provider2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2CredentialProvidersResponse, PutCredentialProvider2ErrorBody]:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None](body),
            decoder=async_json_decoder[ApiV2CredentialProvidersResponse],
            error_mapper=put_credential_provider2_error_mapper,
            request_options=request_options,
        )
