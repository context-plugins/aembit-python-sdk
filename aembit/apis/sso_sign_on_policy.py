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
from ..errors.put_sso_signon_policy_error import PutSsoSignonPolicyErrorBody, put_sso_signon_policy_error_mapper
from ..models.sso_sign_in_policy_dto import SsoSignInPolicyDto, SsoSignInPolicyDtoDict
from ..server.server import Server


class SsoSignOnPolicy:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SsoSignOnPolicyWithRawResponse(client, server)

    def put_sso_signon_policy(
        self,
        *,
        body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SsoSignInPolicyDto:
        """Update a SSO SignOn Policy.

        Args:
            body: SSOSignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated SSO SignOn Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_sso_signon_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SsoSignOnPolicyWithRawResponse:
        return self._with_raw_response


class AsyncSsoSignOnPolicy:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSsoSignOnPolicyWithRawResponse(client, server)

    async def put_sso_signon_policy(
        self,
        *,
        body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SsoSignInPolicyDto:
        """Update a SSO SignOn Policy.

        Args:
            body: SSOSignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated SSO SignOn Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_sso_signon_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSsoSignOnPolicyWithRawResponse:
        return self._with_raw_response


class SsoSignOnPolicyWithRawResponse(BaseRawResponse[RawClient, Server]):
    def put_sso_signon_policy(
        self,
        *,
        body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SsoSignInPolicyDto, PutSsoSignonPolicyErrorBody]:
        """Update a SSO SignOn Policy.

        Args:
            body: SSOSignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/signin-policies/sso"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None](body),
            decoder=json_decoder[SsoSignInPolicyDto],
            error_mapper=put_sso_signon_policy_error_mapper,
            request_options=request_options,
        )


class AsyncSsoSignOnPolicyWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def put_sso_signon_policy(
        self,
        *,
        body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SsoSignInPolicyDto, PutSsoSignonPolicyErrorBody]:
        """Update a SSO SignOn Policy.

        Args:
            body: SSOSignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/signin-policies/sso"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None](body),
            decoder=async_json_decoder[SsoSignInPolicyDto],
            error_mapper=put_sso_signon_policy_error_mapper,
            request_options=request_options,
        )
