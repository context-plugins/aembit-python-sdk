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


class StandaloneTlsDecrypt:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = StandaloneTlsDecryptWithRawResponse(client, server)

    def standalone_root_ca(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Download the Standalone Root CA Certificate. This CA Certificate can be used for TLS verification when
        utilizing the Aembit TLS Decrypt feature.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.standalone_root_ca(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> StandaloneTlsDecryptWithRawResponse:
        return self._with_raw_response


class AsyncStandaloneTlsDecrypt:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncStandaloneTlsDecryptWithRawResponse(client, server)

    async def standalone_root_ca(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Download the Standalone Root CA Certificate. This CA Certificate can be used for TLS verification when
        utilizing the Aembit TLS Decrypt feature.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.standalone_root_ca(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStandaloneTlsDecryptWithRawResponse:
        return self._with_raw_response


class StandaloneTlsDecryptWithRawResponse(BaseRawResponse[RawClient, Server]):
    def standalone_root_ca(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Download the Standalone Root CA Certificate. This CA Certificate can be used for TLS verification when
        utilizing the Aembit TLS Decrypt feature.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}/root-ca"),
            path_params=[param[UUID]("id", id_)],
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncStandaloneTlsDecryptWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def standalone_root_ca(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Download the Standalone Root CA Certificate. This CA Certificate can be used for TLS verification when
        utilizing the Aembit TLS Decrypt feature.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}/root-ca"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
