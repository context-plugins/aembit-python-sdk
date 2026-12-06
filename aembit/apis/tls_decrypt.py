from __future__ import annotations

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
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class TlsDecrypt:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TlsDecryptWithRawResponse(client, server)

    def root_ca(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Download the Tenant Root CA Certificate. This CA Certificate can be used for TLS verification when utilizing
        the Aembit TLS Decrypt feature.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.root_ca(request_options=request_options))

    @property
    def with_raw_response(self) -> TlsDecryptWithRawResponse:
        return self._with_raw_response


class AsyncTlsDecrypt:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTlsDecryptWithRawResponse(client, server)

    async def root_ca(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Download the Tenant Root CA Certificate. This CA Certificate can be used for TLS verification when utilizing
        the Aembit TLS Decrypt feature.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.root_ca(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTlsDecryptWithRawResponse:
        return self._with_raw_response


class TlsDecryptWithRawResponse(BaseRawResponse[RawClient, Server]):
    def root_ca(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]:
        """Download the Tenant Root CA Certificate. This CA Certificate can be used for TLS verification when utilizing
        the Aembit TLS Decrypt feature.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/root-ca"),
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTlsDecryptWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def root_ca(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ApiResult[None, RawError]:
        """Download the Tenant Root CA Certificate. This CA Certificate can be used for TLS verification when utilizing
        the Aembit TLS Decrypt feature.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/root-ca"),
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
