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
from ..errors.get_workload_event_error import GetWorkloadEventErrorBody, get_workload_event_error_mapper
from ..errors.get_workload_events_error import GetWorkloadEventsErrorBody, get_workload_events_error_mapper
from ..models.event_dto import EventDto
from ..models.event_list_dto import EventListDto
from ..server.server import Server


class WorkloadEvent:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = WorkloadEventWithRawResponse(client, server)

    def get_workload_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventDto:
        """Get a Workload Event.

        Args:
            id_: ID of Workload Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workload Event

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_workload_event(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_workload_events(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_hours: int | None = 24,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        application_protocol: str | None = "",
        severity: str | None = "",
        source_workload: list[UUID] | None = None,
        target_workload: list[UUID] | None = None,
        user_id: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventListDto:
        """Get a page of Workload Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            application_protocol: Value sent with the request.
            severity: Value sent with the request.
            source_workload: Value sent with the request.
            target_workload: Value sent with the request.
            user_id: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Workload Events

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_workload_events(
                page=page,
                per_page=per_page,
                order=order,
                search=search,
                span_last_minutes=span_last_minutes,
                span_last_hours=span_last_hours,
                start_date=start_date,
                end_date=end_date,
                application_protocol=application_protocol,
                severity=severity,
                source_workload=source_workload,
                target_workload=target_workload,
                user_id=user_id,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> WorkloadEventWithRawResponse:
        return self._with_raw_response


class AsyncWorkloadEvent:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncWorkloadEventWithRawResponse(client, server)

    async def get_workload_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventDto:
        """Get a Workload Event.

        Args:
            id_: ID of Workload Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workload Event

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_workload_event(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_workload_events(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_hours: int | None = 24,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        application_protocol: str | None = "",
        severity: str | None = "",
        source_workload: list[UUID] | None = None,
        target_workload: list[UUID] | None = None,
        user_id: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventListDto:
        """Get a page of Workload Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            application_protocol: Value sent with the request.
            severity: Value sent with the request.
            source_workload: Value sent with the request.
            target_workload: Value sent with the request.
            user_id: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Workload Events

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_workload_events(
                page=page,
                per_page=per_page,
                order=order,
                search=search,
                span_last_minutes=span_last_minutes,
                span_last_hours=span_last_hours,
                start_date=start_date,
                end_date=end_date,
                application_protocol=application_protocol,
                severity=severity,
                source_workload=source_workload,
                target_workload=target_workload,
                user_id=user_id,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkloadEventWithRawResponse:
        return self._with_raw_response


class WorkloadEventWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_workload_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventDto, GetWorkloadEventErrorBody]:
        """Get a Workload Event.

        Args:
            id_: ID of Workload Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/workload-events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[EventDto],
            error_mapper=get_workload_event_error_mapper,
            request_options=request_options,
        )

    def get_workload_events(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_hours: int | None = 24,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        application_protocol: str | None = "",
        severity: str | None = "",
        source_workload: list[UUID] | None = None,
        target_workload: list[UUID] | None = None,
        user_id: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventListDto, GetWorkloadEventsErrorBody]:
        """Get a page of Workload Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            application_protocol: Value sent with the request.
            severity: Value sent with the request.
            source_workload: Value sent with the request.
            target_workload: Value sent with the request.
            user_id: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/workload-events"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("order", order),
                param[str | None]("search", search),
                param[int | None]("span-last-minutes", span_last_minutes),
                param[int | None]("span-last-hours", span_last_hours),
                param[RFC3339DateTime | None]("start-date", start_date),
                param[RFC3339DateTime | None]("end-date", end_date),
                param[str | None]("application-protocol", application_protocol),
                param[str | None]("severity", severity),
                param[list[UUID] | None]("source-workload", source_workload),
                param[list[UUID] | None]("target-workload", target_workload),
                param[str | None]("user-id", user_id),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[EventListDto],
            error_mapper=get_workload_events_error_mapper,
            request_options=request_options,
        )


class AsyncWorkloadEventWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_workload_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventDto, GetWorkloadEventErrorBody]:
        """Get a Workload Event.

        Args:
            id_: ID of Workload Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/workload-events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[EventDto],
            error_mapper=get_workload_event_error_mapper,
            request_options=request_options,
        )

    async def get_workload_events(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        order: str | None = "",
        search: str | None = "",
        span_last_minutes: int | None = 0,
        span_last_hours: int | None = 24,
        start_date: RFC3339DateTime | None = None,
        end_date: RFC3339DateTime | None = None,
        application_protocol: str | None = "",
        severity: str | None = "",
        source_workload: list[UUID] | None = None,
        target_workload: list[UUID] | None = None,
        user_id: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventListDto, GetWorkloadEventsErrorBody]:
        """Get a page of Workload Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            application_protocol: Value sent with the request.
            severity: Value sent with the request.
            source_workload: Value sent with the request.
            target_workload: Value sent with the request.
            user_id: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/workload-events"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("order", order),
                param[str | None]("search", search),
                param[int | None]("span-last-minutes", span_last_minutes),
                param[int | None]("span-last-hours", span_last_hours),
                param[RFC3339DateTime | None]("start-date", start_date),
                param[RFC3339DateTime | None]("end-date", end_date),
                param[str | None]("application-protocol", application_protocol),
                param[str | None]("severity", severity),
                param[list[UUID] | None]("source-workload", source_workload),
                param[list[UUID] | None]("target-workload", target_workload),
                param[str | None]("user-id", user_id),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[EventListDto],
            error_mapper=get_workload_events_error_mapper,
            request_options=request_options,
        )
