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
from ..errors.delete_credential_provider_integration_error import (
    DeleteCredentialProviderIntegrationErrorBody,
    delete_credential_provider_integration_error_mapper,
)
from ..errors.get_credential_provider_integration_error import (
    GetCredentialProviderIntegrationErrorBody,
    get_credential_provider_integration_error_mapper,
)
from ..errors.get_credential_provider_integration_list_error import (
    GetCredentialProviderIntegrationListErrorBody,
    get_credential_provider_integration_list_error_mapper,
)
from ..errors.get_credential_provider_integrations_error import (
    GetCredentialProviderIntegrationsErrorBody,
    get_credential_provider_integrations_error_mapper,
)
from ..errors.patch_credential_provider_integration_error import (
    PatchCredentialProviderIntegrationErrorBody,
    patch_credential_provider_integration_error_mapper,
)
from ..errors.post_credential_provider_integration_error import (
    PostCredentialProviderIntegrationErrorBody,
    post_credential_provider_integration_error_mapper,
)
from ..errors.put_credential_provider_integration_error import (
    PutCredentialProviderIntegrationErrorBody,
    put_credential_provider_integration_error_mapper,
)
from ..models.credential_provider_integration_patch_dto import (
    CredentialProviderIntegrationPatchDto,
    CredentialProviderIntegrationPatchDtoDict,
)
from ..models.enums.credential_provider_integration_type import CredentialProviderIntegrationTypeOrStr
from ..models.guid_string_key_value_pair_dto import GuidStringKeyValuePairDto
from ..models.list_credential_provider_integration_dto_list_dto import ListCredentialProviderIntegrationDtoListDto
from ..models.unions.api_v1_credential_integrations_request import (
    ApiV1CredentialIntegrationsRequest,
    ApiV1CredentialIntegrationsRequestDict,
)
from ..models.unions.api_v1_credential_integrations_response import ApiV1CredentialIntegrationsResponse
from ..server.server import Server


class CredentialProviderIntegration:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CredentialProviderIntegrationWithRawResponse(client, server)

    def delete_credential_provider_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Delete a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_credential_provider_integration(id_, request_options=request_options)
        )

    def get_credential_provider_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1CredentialIntegrationsResponse:
        """Get a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_credential_provider_integration(id_, request_options=request_options))

    def get_credential_provider_integration_list(
        self, type_: CredentialProviderIntegrationTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[GuidStringKeyValuePairDto]:
        """Get a list of Credential Provider Integrations by type. The most common usage is to populate a dropdown or
        selection list in the UI.

        Args:
            type_: Type of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of Credential Provider Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_credential_provider_integration_list(type_, request_options=request_options)
        )

    def get_credential_provider_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCredentialProviderIntegrationDtoListDto:
        """Get a page of Credential Provider Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Credential Provider Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_credential_provider_integrations(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def patch_credential_provider_integration(
        self,
        id_: UUID,
        *,
        body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1CredentialIntegrationsResponse:
        """Patch a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            body: CredentialProviderIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_credential_provider_integration(
                id_, body=body, request_options=request_options
            ),
        )

    def post_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1CredentialIntegrationsResponse:
        """Create a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_credential_provider_integration(body=body, request_options=request_options)
        )

    def put_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1CredentialIntegrationsResponse:
        """Update a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_credential_provider_integration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CredentialProviderIntegrationWithRawResponse:
        return self._with_raw_response


class AsyncCredentialProviderIntegration:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCredentialProviderIntegrationWithRawResponse(client, server)

    async def delete_credential_provider_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_credential_provider_integration(id_, request_options=request_options)
        )

    async def get_credential_provider_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1CredentialIntegrationsResponse:
        """Get a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_provider_integration(id_, request_options=request_options)
        )

    async def get_credential_provider_integration_list(
        self, type_: CredentialProviderIntegrationTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[GuidStringKeyValuePairDto]:
        """Get a list of Credential Provider Integrations by type. The most common usage is to populate a dropdown or
        selection list in the UI.

        Args:
            type_: Type of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of Credential Provider Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_provider_integration_list(
                type_, request_options=request_options
            ),
        )

    async def get_credential_provider_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCredentialProviderIntegrationDtoListDto:
        """Get a page of Credential Provider Integrations.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Credential Provider Integrations

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_credential_provider_integrations(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def patch_credential_provider_integration(
        self,
        id_: UUID,
        *,
        body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1CredentialIntegrationsResponse:
        """Patch a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            body: CredentialProviderIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_credential_provider_integration(
                id_, body=body, request_options=request_options
            ),
        )

    async def post_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1CredentialIntegrationsResponse:
        """Create a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_credential_provider_integration(
                body=body, request_options=request_options
            ),
        )

    async def put_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1CredentialIntegrationsResponse:
        """Update a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Credential Provider Integration

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_credential_provider_integration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCredentialProviderIntegrationWithRawResponse:
        return self._with_raw_response


class CredentialProviderIntegrationWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_credential_provider_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCredentialProviderIntegrationErrorBody]:
        """Delete a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/credential-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_integration(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, GetCredentialProviderIntegrationErrorBody]:
        """Get a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/credential-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=get_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_integration_list(
        self, type_: CredentialProviderIntegrationTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[GuidStringKeyValuePairDto], GetCredentialProviderIntegrationListErrorBody]:
        """Get a list of Credential Provider Integrations by type. The most common usage is to populate a dropdown or
        selection list in the UI.

        Args:
            type_: Type of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/credential-integrations/list/{type}"),
            path_params=[param[CredentialProviderIntegrationTypeOrStr]("type", type_)],
            decoder=json_decoder[list[GuidStringKeyValuePairDto]],
            error_mapper=get_credential_provider_integration_list_error_mapper,
            request_options=request_options,
        )

    def get_credential_provider_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCredentialProviderIntegrationDtoListDto, GetCredentialProviderIntegrationsErrorBody]:
        """Get a page of Credential Provider Integrations.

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
            url_template=self._server.default("/api/v1/credential-integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[ListCredentialProviderIntegrationDtoListDto],
            error_mapper=get_credential_provider_integrations_error_mapper,
            request_options=request_options,
        )

    def patch_credential_provider_integration(
        self,
        id_: UUID,
        *,
        body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, PatchCredentialProviderIntegrationErrorBody]:
        """Patch a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            body: CredentialProviderIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/credential-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None](
                body
            ),
            decoder=json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=patch_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    def post_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, PostCredentialProviderIntegrationErrorBody]:
        """Create a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/credential-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None](body),
            decoder=json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=post_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    def put_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, PutCredentialProviderIntegrationErrorBody]:
        """Update a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/credential-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None](body),
            decoder=json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=put_credential_provider_integration_error_mapper,
            request_options=request_options,
        )


class AsyncCredentialProviderIntegrationWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_credential_provider_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCredentialProviderIntegrationErrorBody]:
        """Delete a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/credential-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_integration(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, GetCredentialProviderIntegrationErrorBody]:
        """Get a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/credential-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=get_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_integration_list(
        self, type_: CredentialProviderIntegrationTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[GuidStringKeyValuePairDto], GetCredentialProviderIntegrationListErrorBody]:
        """Get a list of Credential Provider Integrations by type. The most common usage is to populate a dropdown or
        selection list in the UI.

        Args:
            type_: Type of Credential Provider Integration
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/credential-integrations/list/{type}"),
            path_params=[param[CredentialProviderIntegrationTypeOrStr]("type", type_)],
            decoder=async_json_decoder[list[GuidStringKeyValuePairDto]],
            error_mapper=get_credential_provider_integration_list_error_mapper,
            request_options=request_options,
        )

    async def get_credential_provider_integrations(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCredentialProviderIntegrationDtoListDto, GetCredentialProviderIntegrationsErrorBody]:
        """Get a page of Credential Provider Integrations.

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
            url_template=self._server.default("/api/v1/credential-integrations"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[ListCredentialProviderIntegrationDtoListDto],
            error_mapper=get_credential_provider_integrations_error_mapper,
            request_options=request_options,
        )

    async def patch_credential_provider_integration(
        self,
        id_: UUID,
        *,
        body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, PatchCredentialProviderIntegrationErrorBody]:
        """Patch a Credential Provider Integration identified by its ID.

        Args:
            id_: ID of Credential Provider Integration
            body: CredentialProviderIntegrationPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/credential-integrations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None](
                body
            ),
            decoder=async_json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=patch_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    async def post_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, PostCredentialProviderIntegrationErrorBody]:
        """Create a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/credential-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None](body),
            decoder=async_json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=post_credential_provider_integration_error_mapper,
            request_options=request_options,
        )

    async def put_credential_provider_integration(
        self,
        *,
        body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CredentialIntegrationsResponse, PutCredentialProviderIntegrationErrorBody]:
        """Update a Credential Provider Integration.

        Args:
            body: CredentialProviderIntegrationDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/credential-integrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None](body),
            decoder=async_json_decoder[ApiV1CredentialIntegrationsResponse],
            error_mapper=put_credential_provider_integration_error_mapper,
            request_options=request_options,
        )
