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
from ..errors.get_access_authorization_event_error import (
    GetAccessAuthorizationEventErrorBody,
    get_access_authorization_event_error_mapper,
)
from ..errors.get_access_authorization_events_error import (
    GetAccessAuthorizationEventsErrorBody,
    get_access_authorization_events_error_mapper,
)
from ..models.authorization_event_dto import AuthorizationEventDto
from ..models.authorization_event_list_dto import AuthorizationEventListDto
from ..server.server import Server


class AccessAuthorizationEvent:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AccessAuthorizationEventWithRawResponse(client, server)

    def get_access_authorization_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorizationEventDto:
        """Get an Access Authorization Event identified by its ID.

        Args:
            id_: ID of Access Authorization Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Authorization Event

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_authorization_event(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_access_authorization_events(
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
        severity: str | None = "",
        event_type: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorizationEventListDto:
        """Get a page of Access Authorization Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            severity: Value sent with the request.
            event_type: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Authorization Events

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_authorization_events(
                page=page,
                per_page=per_page,
                order=order,
                search=search,
                span_last_minutes=span_last_minutes,
                span_last_hours=span_last_hours,
                start_date=start_date,
                end_date=end_date,
                severity=severity,
                event_type=event_type,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AccessAuthorizationEventWithRawResponse:
        return self._with_raw_response


class AsyncAccessAuthorizationEvent:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAccessAuthorizationEventWithRawResponse(client, server)

    async def get_access_authorization_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorizationEventDto:
        """Get an Access Authorization Event identified by its ID.

        Args:
            id_: ID of Access Authorization Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Authorization Event

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_authorization_event(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_access_authorization_events(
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
        severity: str | None = "",
        event_type: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorizationEventListDto:
        """Get a page of Access Authorization Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            severity: Value sent with the request.
            event_type: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Authorization Events

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_authorization_events(
                page=page,
                per_page=per_page,
                order=order,
                search=search,
                span_last_minutes=span_last_minutes,
                span_last_hours=span_last_hours,
                start_date=start_date,
                end_date=end_date,
                severity=severity,
                event_type=event_type,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccessAuthorizationEventWithRawResponse:
        return self._with_raw_response


class AccessAuthorizationEventWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_access_authorization_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizationEventDto, GetAccessAuthorizationEventErrorBody]:
        """Get an Access Authorization Event identified by its ID.

        Args:
            id_: ID of Access Authorization Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/authorization-events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[AuthorizationEventDto],
            error_mapper=get_access_authorization_event_error_mapper,
            request_options=request_options,
        )

    def get_access_authorization_events(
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
        severity: str | None = "",
        event_type: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizationEventListDto, GetAccessAuthorizationEventsErrorBody]:
        """Get a page of Access Authorization Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            severity: Value sent with the request.
            event_type: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/authorization-events"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("order", order),
                param[str | None]("search", search),
                param[int | None]("span-last-minutes", span_last_minutes),
                param[int | None]("span-last-hours", span_last_hours),
                param[RFC3339DateTime | None]("start-date", start_date),
                param[RFC3339DateTime | None]("end-date", end_date),
                param[str | None]("severity", severity),
                param[str | None]("event-type", event_type),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[AuthorizationEventListDto],
            error_mapper=get_access_authorization_events_error_mapper,
            request_options=request_options,
        )


class AsyncAccessAuthorizationEventWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_access_authorization_event(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizationEventDto, GetAccessAuthorizationEventErrorBody]:
        """Get an Access Authorization Event identified by its ID.

        Args:
            id_: ID of Access Authorization Event
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/authorization-events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[AuthorizationEventDto],
            error_mapper=get_access_authorization_event_error_mapper,
            request_options=request_options,
        )

    async def get_access_authorization_events(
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
        severity: str | None = "",
        event_type: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizationEventListDto, GetAccessAuthorizationEventsErrorBody]:
        """Get a page of Access Authorization Events.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            order: Value sent with the request.
            search: Value sent with the request.
            span_last_minutes: Value sent with the request.
            span_last_hours: Value sent with the request.
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            severity: Value sent with the request.
            event_type: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/authorization-events"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("order", order),
                param[str | None]("search", search),
                param[int | None]("span-last-minutes", span_last_minutes),
                param[int | None]("span-last-hours", span_last_hours),
                param[RFC3339DateTime | None]("start-date", start_date),
                param[RFC3339DateTime | None]("end-date", end_date),
                param[str | None]("severity", severity),
                param[str | None]("event-type", event_type),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[AuthorizationEventListDto],
            error_mapper=get_access_authorization_events_error_mapper,
            request_options=request_options,
        )
