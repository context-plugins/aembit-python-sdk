from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    unwrap,
)
from ..errors.get_signon_policy_error import GetSignonPolicyErrorBody, get_signon_policy_error_mapper
from ..models.get_sign_in_policy_dto import GetSignInPolicyDto
from ..server.server import Server


class SignOnPolicy:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SignOnPolicyWithRawResponse(client, server)

    def get_signon_policy(self, *, request_options: RequestOptionsOrDict | None = None) -> GetSignInPolicyDto:
        """Get a SignOn Policy by its name.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SignOn Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_signon_policy(request_options=request_options))

    @property
    def with_raw_response(self) -> SignOnPolicyWithRawResponse:
        return self._with_raw_response


class AsyncSignOnPolicy:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSignOnPolicyWithRawResponse(client, server)

    async def get_signon_policy(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSignInPolicyDto:
        """Get a SignOn Policy by its name.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SignOn Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_signon_policy(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSignOnPolicyWithRawResponse:
        return self._with_raw_response


class SignOnPolicyWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_signon_policy(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSignInPolicyDto, GetSignonPolicyErrorBody]:
        """Get a SignOn Policy by its name.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/signin-policies"),
            decoder=json_decoder[GetSignInPolicyDto],
            error_mapper=get_signon_policy_error_mapper,
            request_options=request_options,
        )


class AsyncSignOnPolicyWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_signon_policy(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSignInPolicyDto, GetSignonPolicyErrorBody]:
        """Get a SignOn Policy by its name.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/signin-policies"),
            decoder=async_json_decoder[GetSignInPolicyDto],
            error_mapper=get_signon_policy_error_mapper,
            request_options=request_options,
        )
