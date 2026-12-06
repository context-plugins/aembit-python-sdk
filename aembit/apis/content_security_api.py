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
from ..errors.delete_content_security_error import DeleteContentSecurityErrorBody, delete_content_security_error_mapper
from ..errors.get_content_security_error import GetContentSecurityErrorBody, get_content_security_error_mapper
from ..errors.get_content_security_list_error import (
    GetContentSecurityListErrorBody,
    get_content_security_list_error_mapper,
)
from ..errors.patch_content_security_error import PatchContentSecurityErrorBody, patch_content_security_error_mapper
from ..errors.post_content_security_error import PostContentSecurityErrorBody, post_content_security_error_mapper
from ..errors.put_content_security_error import PutContentSecurityErrorBody, put_content_security_error_mapper
from ..models.content_security_dto_list_dto import ContentSecurityDtoListDto
from ..models.content_security_patch_dto import ContentSecurityPatchDto, ContentSecurityPatchDtoDict
from ..models.unions.api_v1_content_security_request import ApiV1ContentSecurityRequest, ApiV1ContentSecurityRequestDict
from ..models.unions.api_v1_content_security_response import ApiV1ContentSecurityResponse
from ..server.server import Server


class ContentSecurityApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ContentSecurityApiWithRawResponse(client, server)

    def delete_content_security(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_content_security(id_, request_options=request_options))

    def get_content_security(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1ContentSecurityResponse:
        """Get a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_content_security(id_, request_options=request_options))

    def get_content_security_list(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContentSecurityDtoListDto:
        """Get a page of Content Security.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_content_security_list(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def patch_content_security(
        self,
        id_: UUID,
        *,
        body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ContentSecurityResponse:
        """Patch a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            body: ContentSecurityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_content_security(id_, body=body, request_options=request_options))

    def post_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ContentSecurityResponse:
        """Create a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_content_security(body=body, request_options=request_options))

    def put_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ContentSecurityResponse:
        """Update a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_content_security(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ContentSecurityApiWithRawResponse:
        return self._with_raw_response


class AsyncContentSecurityApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncContentSecurityApiWithRawResponse(client, server)

    async def delete_content_security(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_content_security(id_, request_options=request_options))

    async def get_content_security(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1ContentSecurityResponse:
        """Get a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_content_security(id_, request_options=request_options))

    async def get_content_security_list(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContentSecurityDtoListDto:
        """Get a page of Content Security.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_content_security_list(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def patch_content_security(
        self,
        id_: UUID,
        *,
        body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ContentSecurityResponse:
        """Patch a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            body: ContentSecurityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_content_security(id_, body=body, request_options=request_options)
        )

    async def post_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ContentSecurityResponse:
        """Create a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_content_security(body=body, request_options=request_options))

    async def put_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ContentSecurityResponse:
        """Update a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Content Security

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_content_security(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncContentSecurityApiWithRawResponse:
        return self._with_raw_response


class ContentSecurityApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_content_security(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContentSecurityErrorBody]:
        """Delete a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/content-security/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_content_security_error_mapper,
            request_options=request_options,
        )

    def get_content_security(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1ContentSecurityResponse, GetContentSecurityErrorBody]:
        """Get a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/content-security/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=get_content_security_error_mapper,
            request_options=request_options,
        )

    def get_content_security_list(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContentSecurityDtoListDto, GetContentSecurityListErrorBody]:
        """Get a page of Content Security.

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
            url_template=self._server.default("/api/v1/content-security"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[ContentSecurityDtoListDto],
            error_mapper=get_content_security_list_error_mapper,
            request_options=request_options,
        )

    def patch_content_security(
        self,
        id_: UUID,
        *,
        body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContentSecurityResponse, PatchContentSecurityErrorBody]:
        """Patch a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            body: ContentSecurityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/content-security/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None](body),
            decoder=json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=patch_content_security_error_mapper,
            request_options=request_options,
        )

    def post_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContentSecurityResponse, PostContentSecurityErrorBody]:
        """Create a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/content-security"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None](body),
            decoder=json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=post_content_security_error_mapper,
            request_options=request_options,
        )

    def put_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContentSecurityResponse, PutContentSecurityErrorBody]:
        """Update a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/content-security"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None](body),
            decoder=json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=put_content_security_error_mapper,
            request_options=request_options,
        )


class AsyncContentSecurityApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_content_security(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContentSecurityErrorBody]:
        """Delete a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/content-security/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_content_security_error_mapper,
            request_options=request_options,
        )

    async def get_content_security(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1ContentSecurityResponse, GetContentSecurityErrorBody]:
        """Get a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/content-security/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=get_content_security_error_mapper,
            request_options=request_options,
        )

    async def get_content_security_list(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContentSecurityDtoListDto, GetContentSecurityListErrorBody]:
        """Get a page of Content Security.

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
            url_template=self._server.default("/api/v1/content-security"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[ContentSecurityDtoListDto],
            error_mapper=get_content_security_list_error_mapper,
            request_options=request_options,
        )

    async def patch_content_security(
        self,
        id_: UUID,
        *,
        body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContentSecurityResponse, PatchContentSecurityErrorBody]:
        """Patch a Content Security identified by its ID.

        Args:
            id_: ID of Content Security
            body: ContentSecurityPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/content-security/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None](body),
            decoder=async_json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=patch_content_security_error_mapper,
            request_options=request_options,
        )

    async def post_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContentSecurityResponse, PostContentSecurityErrorBody]:
        """Create a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/content-security"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None](body),
            decoder=async_json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=post_content_security_error_mapper,
            request_options=request_options,
        )

    async def put_content_security(
        self,
        *,
        body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContentSecurityResponse, PutContentSecurityErrorBody]:
        """Update a Content Security.

        Args:
            body: ContentSecurityDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/content-security"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None](body),
            decoder=async_json_decoder[ApiV1ContentSecurityResponse],
            error_mapper=put_content_security_error_mapper,
            request_options=request_options,
        )
