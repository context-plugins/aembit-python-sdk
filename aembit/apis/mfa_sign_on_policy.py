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
from ..errors.put_mfa_signon_policy_error import PutMfaSignonPolicyErrorBody, put_mfa_signon_policy_error_mapper
from ..models.mfa_sign_in_policy_dto import MfaSignInPolicyDto, MfaSignInPolicyDtoDict
from ..server.server import Server


class MfaSignOnPolicy:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MfaSignOnPolicyWithRawResponse(client, server)

    def put_mfa_signon_policy(
        self,
        *,
        body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MfaSignInPolicyDto:
        """Update a MFA SignOn Policy.

        Args:
            body: MFASignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated MFA SignOn Policy

        Raises:
            ApiError: Bad Request Not Authenticated Forbidden Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_mfa_signon_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MfaSignOnPolicyWithRawResponse:
        return self._with_raw_response


class AsyncMfaSignOnPolicy:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMfaSignOnPolicyWithRawResponse(client, server)

    async def put_mfa_signon_policy(
        self,
        *,
        body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MfaSignInPolicyDto:
        """Update a MFA SignOn Policy.

        Args:
            body: MFASignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated MFA SignOn Policy

        Raises:
            ApiError: Bad Request Not Authenticated Forbidden Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_mfa_signon_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMfaSignOnPolicyWithRawResponse:
        return self._with_raw_response


class MfaSignOnPolicyWithRawResponse(BaseRawResponse[RawClient, Server]):
    def put_mfa_signon_policy(
        self,
        *,
        body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MfaSignInPolicyDto, PutMfaSignonPolicyErrorBody]:
        """Update a MFA SignOn Policy.

        Args:
            body: MFASignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/signin-policies/mfa"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None](body),
            decoder=json_decoder[MfaSignInPolicyDto],
            error_mapper=put_mfa_signon_policy_error_mapper,
            request_options=request_options,
        )


class AsyncMfaSignOnPolicyWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def put_mfa_signon_policy(
        self,
        *,
        body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MfaSignInPolicyDto, PutMfaSignonPolicyErrorBody]:
        """Update a MFA SignOn Policy.

        Args:
            body: MFASignInPolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/signin-policies/mfa"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None](body),
            decoder=async_json_decoder[MfaSignInPolicyDto],
            error_mapper=put_mfa_signon_policy_error_mapper,
            request_options=request_options,
        )
