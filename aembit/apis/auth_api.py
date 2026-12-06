from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.edge_api_auth_error import EdgeApiAuthErrorBody, edge_api_auth_error_mapper
from ..models.auth_request import AuthRequest, AuthRequestDict
from ..models.token_dto import TokenDto
from ..server.server import Server


class AuthApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AuthApiWithRawResponse(client, server)

    def edge_api_auth(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AuthRequest | AuthRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TokenDto:
        """Bootstraps a session with the Aembit Edge API. This endpoint authenticates a Client Workload by verifying its
        identity against a specific Aembit Trust Provider. The Trust Provider must be configured in the Aembit Console
        to match the environment where the workload is running. Supported Trust Provider types include AWS Metadata
        Service, AWS Role, GCP Identity Token, GitHub Action ID Token, GitLab Job ID Token, Kubernetes Service Account,
        OIDC ID Token, and Terraform Cloud Identity Token.

        Args:
            x_aembit_resource_set: The Resource Set ID corresponding to the Trust Provider you want to authenticate
                with. If not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved access token

        Raises:
            ApiError: Invalid request or missing parameters Unauthorized Too many authentication requests Internal
                server error ``error`` is ``GenericResponseDto | RawError``."""
        return unwrap(
            self._with_raw_response.edge_api_auth(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AuthApiWithRawResponse:
        return self._with_raw_response


class AsyncAuthApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAuthApiWithRawResponse(client, server)

    async def edge_api_auth(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AuthRequest | AuthRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TokenDto:
        """Bootstraps a session with the Aembit Edge API. This endpoint authenticates a Client Workload by verifying its
        identity against a specific Aembit Trust Provider. The Trust Provider must be configured in the Aembit Console
        to match the environment where the workload is running. Supported Trust Provider types include AWS Metadata
        Service, AWS Role, GCP Identity Token, GitHub Action ID Token, GitLab Job ID Token, Kubernetes Service Account,
        OIDC ID Token, and Terraform Cloud Identity Token.

        Args:
            x_aembit_resource_set: The Resource Set ID corresponding to the Trust Provider you want to authenticate
                with. If not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved access token

        Raises:
            ApiError: Invalid request or missing parameters Unauthorized Too many authentication requests Internal
                server error ``error`` is ``GenericResponseDto | RawError``."""
        return unwrap(
            await self._with_raw_response.edge_api_auth(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuthApiWithRawResponse:
        return self._with_raw_response


class AuthApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def edge_api_auth(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AuthRequest | AuthRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenDto, EdgeApiAuthErrorBody]:
        """Bootstraps a session with the Aembit Edge API. This endpoint authenticates a Client Workload by verifying its
        identity against a specific Aembit Trust Provider. The Trust Provider must be configured in the Aembit Console
        to match the environment where the workload is running. Supported Trust Provider types include AWS Metadata
        Service, AWS Role, GCP Identity Token, GitHub Action ID Token, GitLab Job ID Token, Kubernetes Service Account,
        OIDC ID Token, and Terraform Cloud Identity Token.

        Args:
            x_aembit_resource_set: The Resource Set ID corresponding to the Trust Provider you want to authenticate
                with. If not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/edge/v1/auth"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthRequest | AuthRequestDict | None](body),
            decoder=json_decoder[TokenDto],
            error_mapper=edge_api_auth_error_mapper,
            request_options=request_options,
        )


class AsyncAuthApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def edge_api_auth(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AuthRequest | AuthRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenDto, EdgeApiAuthErrorBody]:
        """Bootstraps a session with the Aembit Edge API. This endpoint authenticates a Client Workload by verifying its
        identity against a specific Aembit Trust Provider. The Trust Provider must be configured in the Aembit Console
        to match the environment where the workload is running. Supported Trust Provider types include AWS Metadata
        Service, AWS Role, GCP Identity Token, GitHub Action ID Token, GitLab Job ID Token, Kubernetes Service Account,
        OIDC ID Token, and Terraform Cloud Identity Token.

        Args:
            x_aembit_resource_set: The Resource Set ID corresponding to the Trust Provider you want to authenticate
                with. If not specified, the default Resource Set will be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/edge/v1/auth"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthRequest | AuthRequestDict | None](body),
            decoder=async_json_decoder[TokenDto],
            error_mapper=edge_api_auth_error_mapper,
            request_options=request_options,
        )
