from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.edge_api_get_credentials_error import (
    EdgeApiGetCredentialsErrorBody,
    edge_api_get_credentials_error_mapper,
)
from ..models.credentials_request import CredentialsRequest, CredentialsRequestDict
from ..models.credentials_response import CredentialsResponse
from ..server.server import Server


class Credentials:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CredentialsWithRawResponse(client, server, auth)

    def edge_api_get_credentials(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialsRequest | CredentialsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CredentialsResponse:
        """Retrieves credentials for a Client Workload based on configured Access Policies

        Args:
            x_aembit_resource_set: The Resource Set ID of the Access Policy to be used for this credential request. If
                not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Credentials returned for specified Client Workload

        Raises:
            ApiError: Invalid request or missing parameters Unauthorized access Not applicable for this request No
                client/server workload or access policy was found. Response will be of type ApiCredentialsResponse with
                credential type set to Unknown Too many credential requests Internal server error ``error`` is
                ``GenericResponseDto | CredentialsResponse | RawError``."""
        return unwrap(
            self._with_raw_response.edge_api_get_credentials(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CredentialsWithRawResponse:
        return self._with_raw_response


class AsyncCredentials:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCredentialsWithRawResponse(client, server, auth)

    async def edge_api_get_credentials(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialsRequest | CredentialsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CredentialsResponse:
        """Retrieves credentials for a Client Workload based on configured Access Policies

        Args:
            x_aembit_resource_set: The Resource Set ID of the Access Policy to be used for this credential request. If
                not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Credentials returned for specified Client Workload

        Raises:
            ApiError: Invalid request or missing parameters Unauthorized access Not applicable for this request No
                client/server workload or access policy was found. Response will be of type ApiCredentialsResponse with
                credential type set to Unknown Too many credential requests Internal server error ``error`` is
                ``GenericResponseDto | CredentialsResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.edge_api_get_credentials(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCredentialsWithRawResponse:
        return self._with_raw_response


class CredentialsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def edge_api_get_credentials(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialsRequest | CredentialsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialsResponse, EdgeApiGetCredentialsErrorBody]:
        """Retrieves credentials for a Client Workload based on configured Access Policies

        Args:
            x_aembit_resource_set: The Resource Set ID of the Access Policy to be used for this credential request. If
                not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/edge/v1/credentials"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialsRequest | CredentialsRequestDict | None](body),
            auth_scheme=self._auth.edge_api_auth,
            decoder=json_decoder[CredentialsResponse],
            error_mapper=edge_api_get_credentials_error_mapper,
            request_options=request_options,
        )


class AsyncCredentialsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def edge_api_get_credentials(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: CredentialsRequest | CredentialsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CredentialsResponse, EdgeApiGetCredentialsErrorBody]:
        """Retrieves credentials for a Client Workload based on configured Access Policies

        Args:
            x_aembit_resource_set: The Resource Set ID of the Access Policy to be used for this credential request. If
                not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/edge/v1/credentials"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CredentialsRequest | CredentialsRequestDict | None](body),
            auth_scheme=self._auth.edge_api_auth,
            decoder=async_json_decoder[CredentialsResponse],
            error_mapper=edge_api_get_credentials_error_mapper,
            request_options=request_options,
        )
