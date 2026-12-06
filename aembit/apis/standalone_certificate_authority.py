from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_standalone_certificate_authority_error import (
    DeleteStandaloneCertificateAuthorityErrorBody,
    delete_standalone_certificate_authority_error_mapper,
)
from ..errors.get_standalone_certificate_authorities_error import (
    GetStandaloneCertificateAuthoritiesErrorBody,
    get_standalone_certificate_authorities_error_mapper,
)
from ..errors.get_standalone_certificate_authority_error import (
    GetStandaloneCertificateAuthorityErrorBody,
    get_standalone_certificate_authority_error_mapper,
)
from ..errors.patch_standalone_certificate_authority_error import (
    PatchStandaloneCertificateAuthorityErrorBody,
    patch_standalone_certificate_authority_error_mapper,
)
from ..errors.post_standalone_certificate_authority_error import (
    PostStandaloneCertificateAuthorityErrorBody,
    post_standalone_certificate_authority_error_mapper,
)
from ..errors.put_standalone_certificate_authority_error import (
    PutStandaloneCertificateAuthorityErrorBody,
    put_standalone_certificate_authority_error_mapper,
)
from ..models.standalone_certificate_patch_dto import StandaloneCertificatePatchDto, StandaloneCertificatePatchDtoDict
from ..models.standalone_certificate_request_dto import (
    StandaloneCertificateRequestDto,
    StandaloneCertificateRequestDtoDict,
)
from ..models.standalone_certificate_response_dto import StandaloneCertificateResponseDto
from ..models.standalone_certificate_response_dto_list_dto import StandaloneCertificateResponseDtoListDto
from ..server.server import Server


class StandaloneCertificateAuthority:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = StandaloneCertificateAuthorityWithRawResponse(client, server)

    def delete_standalone_certificate_authority(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Delete a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_standalone_certificate_authority(id_, request_options=request_options)
        )

    def get_standalone_certificate_authorities(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDtoListDto:
        """Get a page of Standalone Certificate Authorities.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Standalone Certificate Authorities

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_standalone_certificate_authorities(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def get_standalone_certificate_authority(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> StandaloneCertificateResponseDto:
        """Get a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_standalone_certificate_authority(id_, request_options=request_options)
        )

    def patch_standalone_certificate_authority(
        self,
        id_: UUID,
        *,
        body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDto:
        """Patch a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            body: StandaloneCertificatePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_standalone_certificate_authority(
                id_, body=body, request_options=request_options
            ),
        )

    def post_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDto:
        """Create a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_standalone_certificate_authority(body=body, request_options=request_options)
        )

    def put_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDto:
        """Update a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_standalone_certificate_authority(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StandaloneCertificateAuthorityWithRawResponse:
        return self._with_raw_response


class AsyncStandaloneCertificateAuthority:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncStandaloneCertificateAuthorityWithRawResponse(client, server)

    async def delete_standalone_certificate_authority(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_standalone_certificate_authority(id_, request_options=request_options)
        )

    async def get_standalone_certificate_authorities(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDtoListDto:
        """Get a page of Standalone Certificate Authorities.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Standalone Certificate Authorities

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_standalone_certificate_authorities(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def get_standalone_certificate_authority(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StandaloneCertificateResponseDto:
        """Get a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_standalone_certificate_authority(id_, request_options=request_options)
        )

    async def patch_standalone_certificate_authority(
        self,
        id_: UUID,
        *,
        body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDto:
        """Patch a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            body: StandaloneCertificatePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_standalone_certificate_authority(
                id_, body=body, request_options=request_options
            ),
        )

    async def post_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDto:
        """Create a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_standalone_certificate_authority(
                body=body, request_options=request_options
            ),
        )

    async def put_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StandaloneCertificateResponseDto:
        """Update a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Standalone Certificate Authority

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_standalone_certificate_authority(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStandaloneCertificateAuthorityWithRawResponse:
        return self._with_raw_response


class StandaloneCertificateAuthorityWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_standalone_certificate_authority(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteStandaloneCertificateAuthorityErrorBody]:
        """Delete a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    def get_standalone_certificate_authorities(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDtoListDto, GetStandaloneCertificateAuthoritiesErrorBody]:
        """Get a page of Standalone Certificate Authorities.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/certificate-authorities"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[StandaloneCertificateResponseDtoListDto],
            error_mapper=get_standalone_certificate_authorities_error_mapper,
            request_options=request_options,
        )

    def get_standalone_certificate_authority(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StandaloneCertificateResponseDto, GetStandaloneCertificateAuthorityErrorBody]:
        """Get a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[StandaloneCertificateResponseDto],
            error_mapper=get_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    def patch_standalone_certificate_authority(
        self,
        id_: UUID,
        *,
        body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDto, PatchStandaloneCertificateAuthorityErrorBody]:
        """Patch a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            body: StandaloneCertificatePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None](body),
            decoder=json_decoder[StandaloneCertificateResponseDto],
            error_mapper=patch_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    def post_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDto, PostStandaloneCertificateAuthorityErrorBody]:
        """Create a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/certificate-authorities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None](body),
            decoder=json_decoder[StandaloneCertificateResponseDto],
            error_mapper=post_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    def put_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDto, PutStandaloneCertificateAuthorityErrorBody]:
        """Update a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/certificate-authorities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None](body),
            decoder=json_decoder[StandaloneCertificateResponseDto],
            error_mapper=put_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )


class AsyncStandaloneCertificateAuthorityWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_standalone_certificate_authority(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteStandaloneCertificateAuthorityErrorBody]:
        """Delete a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    async def get_standalone_certificate_authorities(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDtoListDto, GetStandaloneCertificateAuthoritiesErrorBody]:
        """Get a page of Standalone Certificate Authorities.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/certificate-authorities"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[StandaloneCertificateResponseDtoListDto],
            error_mapper=get_standalone_certificate_authorities_error_mapper,
            request_options=request_options,
        )

    async def get_standalone_certificate_authority(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StandaloneCertificateResponseDto, GetStandaloneCertificateAuthorityErrorBody]:
        """Get a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[StandaloneCertificateResponseDto],
            error_mapper=get_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    async def patch_standalone_certificate_authority(
        self,
        id_: UUID,
        *,
        body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDto, PatchStandaloneCertificateAuthorityErrorBody]:
        """Patch a Standalone Certificate Authority identified by its ID.

        Args:
            id_: ID of Standalone Certificate Authority
            body: StandaloneCertificatePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/certificate-authorities/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None](body),
            decoder=async_json_decoder[StandaloneCertificateResponseDto],
            error_mapper=patch_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    async def post_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDto, PostStandaloneCertificateAuthorityErrorBody]:
        """Create a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/certificate-authorities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None](body),
            decoder=async_json_decoder[StandaloneCertificateResponseDto],
            error_mapper=post_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )

    async def put_standalone_certificate_authority(
        self,
        *,
        body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StandaloneCertificateResponseDto, PutStandaloneCertificateAuthorityErrorBody]:
        """Update a Standalone Certificate Authority.

        Args:
            body: StandaloneCertificateDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/certificate-authorities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None](body),
            decoder=async_json_decoder[StandaloneCertificateResponseDto],
            error_mapper=put_standalone_certificate_authority_error_mapper,
            request_options=request_options,
        )
