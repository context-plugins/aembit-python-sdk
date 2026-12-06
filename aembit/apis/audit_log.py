from __future__ import annotations

from uuid import UUID

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_audit_log_error import GetAuditLogErrorBody, get_audit_log_error_mapper
from ..errors.get_audit_logs_error import GetAuditLogsErrorBody, get_audit_logs_error_mapper
from ..models.audit_log_dto import AuditLogDto
from ..models.audit_log_list_dto import AuditLogListDto
from ..server.server import Server


class AuditLog:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AuditLogWithRawResponse(client, server)

    def get_audit_log(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuditLogDto:
        """Get an Audit Log event identified by its ID.

        Args:
            id_: ID of Audit Log
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Audit Log

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_audit_log(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_audit_logs(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_days: int | None = 30,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        category: str | None = "",
        severity: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuditLogListDto:
        """Get a page of Audit Log events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_days: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            category: Value sent with the request.
            severity: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Audit Logs

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_audit_logs(
                page=page,
                per_page=per_page,
                order=order,
                search=search,
                span_last_minutes=span_last_minutes,
                span_last_days=span_last_days,
                start_date=start_date,
                end_date=end_date,
                category=category,
                severity=severity,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AuditLogWithRawResponse:
        return self._with_raw_response


class AsyncAuditLog:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAuditLogWithRawResponse(client, server)

    async def get_audit_log(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuditLogDto:
        """Get an Audit Log event identified by its ID.

        Args:
            id_: ID of Audit Log
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Audit Log

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_audit_log(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_audit_logs(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_days: int | None = 30,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        category: str | None = "",
        severity: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuditLogListDto:
        """Get a page of Audit Log events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_days: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            category: Value sent with the request.
            severity: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Audit Logs

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_audit_logs(
                page=page,
                per_page=per_page,
                order=order,
                search=search,
                span_last_minutes=span_last_minutes,
                span_last_days=span_last_days,
                start_date=start_date,
                end_date=end_date,
                category=category,
                severity=severity,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuditLogWithRawResponse:
        return self._with_raw_response


class AuditLogWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_audit_log(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuditLogDto, GetAuditLogErrorBody]:
        """Get an Audit Log event identified by its ID.

        Args:
            id_: ID of Audit Log
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/audit-logs/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[AuditLogDto],
            error_mapper=get_audit_log_error_mapper,
            request_options=request_options,
        )

    def get_audit_logs(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_days: int | None = 30,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        category: str | None = "",
        severity: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuditLogListDto, GetAuditLogsErrorBody]:
        """Get a page of Audit Log events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_days: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            category: Value sent with the request.
            severity: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/audit-logs"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("order", order),
                param[str | None]("search", search),
                param[int | None]("span-last-minutes", span_last_minutes),
                param[int | None]("span-last-days", span_last_days),
                param[RFC3339DateTime | None]("start-date", start_date),
                param[RFC3339DateTime | None]("end-date", end_date),
                param[str | None]("category", category),
                param[str | None]("severity", severity),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[AuditLogListDto],
            error_mapper=get_audit_logs_error_mapper,
            request_options=request_options,
        )


class AsyncAuditLogWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_audit_log(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuditLogDto, GetAuditLogErrorBody]:
        """Get an Audit Log event identified by its ID.

        Args:
            id_: ID of Audit Log
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/audit-logs/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[AuditLogDto],
            error_mapper=get_audit_log_error_mapper,
            request_options=request_options,
        )

    async def get_audit_logs(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_days: int | None = 30,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        category: str | None = "",
        severity: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuditLogListDto, GetAuditLogsErrorBody]:
        """Get a page of Audit Log events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_days: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            category: Value sent with the request.
            severity: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/audit-logs"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("order", order),
                param[str | None]("search", search),
                param[int | None]("span-last-minutes", span_last_minutes),
                param[int | None]("span-last-days", span_last_days),
                param[RFC3339DateTime | None]("start-date", start_date),
                param[RFC3339DateTime | None]("end-date", end_date),
                param[str | None]("category", category),
                param[str | None]("severity", severity),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[AuditLogListDto],
            error_mapper=get_audit_logs_error_mapper,
            request_options=request_options,
        )
