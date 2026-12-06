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
from ..errors.delete_credential_provider_error import (
    DeleteCredentialProviderErrorBody,
    delete_credential_provider_error_mapper,
)
from ..errors.get_credential_provider_authorization_error import (
    GetCredentialProviderAuthorizationErrorBody,
    get_credential_provider_authorization_error_mapper,
)
from ..errors.get_credential_provider_error import GetCredentialProviderErrorBody, get_credential_provider_error_mapper
from ..errors.get_credential_provider_verification_error import (
    GetCredentialProviderVerificationErrorBody,
    get_credential_provider_verification_error_mapper,
)
from ..errors.get_credential_providers_error import (
    GetCredentialProvidersErrorBody,
    get_credential_providers_error_mapper,
)
from ..errors.patch_credential_provider_error import (
    PatchCredentialProviderErrorBody,
    patch_credential_provider_error_mapper,
)
from ..errors.post_credential_provider_error import (
    PostCredentialProviderErrorBody,
    post_credential_provider_error_mapper,
)
from ..errors.put_credential_provider_error import PutCredentialProviderErrorBody, put_credential_provider_error_mapper
from ..models.credential_provider_dto import CredentialProviderDto, CredentialProviderDtoDict
from ..models.credential_provider_patch_dto import CredentialProviderPatchDto, CredentialProviderPatchDtoDict
from ..models.credential_provider_uidto import CredentialProviderUidto
from ..models.credential_provider_uidto_credential_provider_list_dto import (
    CredentialProviderUidtoCredentialProviderListDto,
)
from ..models.generic_response_dto import GenericResponseDto
from ..server.server import Server


class CredentialProviderDeprecated:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CredentialProviderDeprecatedWithRawResponse(client, server)

    def delete_credential_provider(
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
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_credential_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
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
            self._with_raw_response.get_credential_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_provider_authorization(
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
            self._with_raw_response.get_credential_provider_authorization(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_provider_verification(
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
            self._with_raw_response.get_credential_provider_verification(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_credential_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidtoCredentialProviderListDto:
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
            self._with_raw_response.get_credential_providers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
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
            self._with_raw_response.patch_credential_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_credential_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_credential_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CredentialProviderDeprecatedWithRawResponse:
        return self._with_raw_response


class AsyncCredentialProviderDeprecated:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCredentialProviderDeprecatedWithRawResponse(client, server)

    async def delete_credential_provider(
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
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_credential_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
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
            await self._with_raw_response.get_credential_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_provider_authorization(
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
            await self._with_raw_response.get_credential_provider_authorization(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_provider_verification(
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
            await self._with_raw_response.get_credential_provider_verification(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_credential_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidtoCredentialProviderListDto:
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
            await self._with_raw_response.get_credential_providers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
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
            await self._with_raw_response.patch_credential_provider(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_credential_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialProviderUidto:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Credential Provider

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_credential_provider(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCredentialProviderDeprecatedWithRawResponse:
        return self._with_raw_response


class CredentialProviderDeprecatedWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCredentialProviderErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_credential_provider_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, GetCredentialProviderErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[CredentialProviderUidto],
            error_mapper=get_credential_provider_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_authorization(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialProviderAuthorizationErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}/authorize"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=empty_response,
            error_mapper=get_credential_provider_authorization_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_verification(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponseDto, GetCredentialProviderVerificationErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}/verification"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[GenericResponseDto],
            error_mapper=get_credential_provider_verification_error_mapper,
            request_options=request_options,
        )

    def get_credential_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidtoCredentialProviderListDto, GetCredentialProvidersErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[CredentialProviderUidtoCredentialProviderListDto],
            error_mapper=get_credential_providers_error_mapper,
            request_options=request_options,
        )

    def patch_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, PatchCredentialProviderErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None](body),
            decoder=json_decoder[CredentialProviderUidto],
            error_mapper=patch_credential_provider_error_mapper,
            request_options=request_options,
        )

    def post_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, PostCredentialProviderErrorBody]:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderDto | CredentialProviderDtoDict | None](body),
            decoder=json_decoder[CredentialProviderUidto],
            error_mapper=post_credential_provider_error_mapper,
            request_options=request_options,
        )

    def put_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, PutCredentialProviderErrorBody]:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderDto | CredentialProviderDtoDict | None](body),
            decoder=json_decoder[CredentialProviderUidto],
            error_mapper=put_credential_provider_error_mapper,
            request_options=request_options,
        )


class AsyncCredentialProviderDeprecatedWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCredentialProviderErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, GetCredentialProviderErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[CredentialProviderUidto],
            error_mapper=get_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_authorization(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialProviderAuthorizationErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}/authorize"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_empty_response,
            error_mapper=get_credential_provider_authorization_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_verification(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponseDto, GetCredentialProviderVerificationErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}/verification"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[GenericResponseDto],
            error_mapper=get_credential_provider_verification_error_mapper,
            request_options=request_options,
        )

    async def get_credential_providers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidtoCredentialProviderListDto, GetCredentialProvidersErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[CredentialProviderUidtoCredentialProviderListDto],
            error_mapper=get_credential_providers_error_mapper,
            request_options=request_options,
        )

    async def patch_credential_provider(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, PatchCredentialProviderErrorBody]:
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
            url_template=self._server.default("/api/v1/credential-providers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None](body),
            decoder=async_json_decoder[CredentialProviderUidto],
            error_mapper=patch_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def post_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, PostCredentialProviderErrorBody]:
        """Create a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderDto | CredentialProviderDtoDict | None](body),
            decoder=async_json_decoder[CredentialProviderUidto],
            error_mapper=post_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def put_credential_provider(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialProviderDto | CredentialProviderDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialProviderUidto, PutCredentialProviderErrorBody]:
        """Update a Credential Provider.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: CredentialProviderDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/credential-providers"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialProviderDto | CredentialProviderDtoDict | None](body),
            decoder=async_json_decoder[CredentialProviderUidto],
            error_mapper=put_credential_provider_error_mapper,
            request_options=request_options,
        )
