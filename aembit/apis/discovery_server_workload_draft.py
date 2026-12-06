from __future__ import annotations

from uuid import UUID

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class DiscoveryServerWorkloadDraft:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DiscoveryServerWorkloadDraftWithRawResponse(client, server)

    def get_api_alpha_server_workload_drafts_by_id(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_api_alpha_server_workload_drafts_by_id(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DiscoveryServerWorkloadDraftWithRawResponse:
        return self._with_raw_response


class AsyncDiscoveryServerWorkloadDraft:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDiscoveryServerWorkloadDraftWithRawResponse(client, server)

    async def get_api_alpha_server_workload_drafts_by_id(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_alpha_server_workload_drafts_by_id(
                id_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDiscoveryServerWorkloadDraftWithRawResponse:
        return self._with_raw_response


class DiscoveryServerWorkloadDraftWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_api_alpha_server_workload_drafts_by_id(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/alpha/server-workload-drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDiscoveryServerWorkloadDraftWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_api_alpha_server_workload_drafts_by_id(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/alpha/server-workload-drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
