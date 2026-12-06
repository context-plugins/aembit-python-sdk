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
from ..errors.get_compliance_settings2_error import (
    GetComplianceSettings2ErrorBody,
    get_compliance_settings2_error_mapper,
)
from ..errors.update_compliance_setting2_error import (
    UpdateComplianceSetting2ErrorBody,
    update_compliance_setting2_error_mapper,
)
from ..models.setting_dto import SettingDto, SettingDtoDict
from ..server.server import Server


class Policy:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PolicyWithRawResponse(client, server)

    def get_compliance_settings2(self, *, request_options: RequestOptionsOrDict | None = None) -> list[SettingDto]:
        """Gets global compliance settings which control the rules for creating access policy and other entities

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A list of compliance settings

        Raises:
            ApiError: Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto | RawError``."""
        return unwrap(self._with_raw_response.get_compliance_settings2(request_options=request_options))

    def update_compliance_setting2(
        self, *, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> SettingDto:
        """Send a ``PUT`` request.

        Args:
            body: SettingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated a compliance setting

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.update_compliance_setting2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PolicyWithRawResponse:
        return self._with_raw_response


class AsyncPolicy:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPolicyWithRawResponse(client, server)

    async def get_compliance_settings2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[SettingDto]:
        """Gets global compliance settings which control the rules for creating access policy and other entities

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A list of compliance settings

        Raises:
            ApiError: Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto | RawError``."""
        return unwrap(await self._with_raw_response.get_compliance_settings2(request_options=request_options))

    async def update_compliance_setting2(
        self,
        *,
        body: SettingDto | SettingDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SettingDto:
        """Send a ``PUT`` request.

        Args:
            body: SettingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated a compliance setting

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_compliance_setting2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPolicyWithRawResponse:
        return self._with_raw_response


class PolicyWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_compliance_settings2(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[SettingDto], GetComplianceSettings2ErrorBody]:
        """Gets global compliance settings which control the rules for creating access policy and other entities

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/compliance-settings"),
            decoder=json_decoder[list[SettingDto]],
            error_mapper=get_compliance_settings2_error_mapper,
            request_options=request_options,
        )

    def update_compliance_setting2(
        self, *, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SettingDto, UpdateComplianceSetting2ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            body: SettingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/compliance-settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SettingDto | SettingDtoDict | None](body),
            decoder=json_decoder[SettingDto],
            error_mapper=update_compliance_setting2_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_compliance_settings2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[SettingDto], GetComplianceSettings2ErrorBody]:
        """Gets global compliance settings which control the rules for creating access policy and other entities

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/compliance-settings"),
            decoder=async_json_decoder[list[SettingDto]],
            error_mapper=get_compliance_settings2_error_mapper,
            request_options=request_options,
        )

    async def update_compliance_setting2(
        self,
        *,
        body: SettingDto | SettingDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SettingDto, UpdateComplianceSetting2ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            body: SettingDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/compliance-settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SettingDto | SettingDtoDict | None](body),
            decoder=async_json_decoder[SettingDto],
            error_mapper=update_compliance_setting2_error_mapper,
            request_options=request_options,
        )
