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
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.get_user_error import GetUserErrorBody, get_user_error_mapper
from ..errors.get_users_error import GetUsersErrorBody, get_users_error_mapper
from ..errors.patch_user_error import PatchUserErrorBody, patch_user_error_mapper
from ..errors.post_user_error import PostUserErrorBody, post_user_error_mapper
from ..errors.post_user_unlock_error import PostUserUnlockErrorBody, post_user_unlock_error_mapper
from ..errors.put_user_error import PutUserErrorBody, put_user_error_mapper
from ..models.generic_response_dto import GenericResponseDto
from ..models.user_dto import UserDto, UserDtoDict
from ..models.user_list_dto import UserListDto
from ..models.user_patch_dto import UserPatchDto, UserPatchDtoDict
from ..server.server import Server


class User:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = UserWithRawResponse(client, server)

    def delete_user(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_user(id_, request_options=request_options))

    def get_user(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> UserDto:
        """Get a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_user(id_, request_options=request_options))

    def get_users(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> UserListDto:
        """Get a page of Users.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Users

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_users(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def patch_user(
        self,
        id_: UUID,
        *,
        body: UserPatchDto | UserPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UserDto:
        """Patch a User identified by its ID.

        Args:
            id_: ID of User
            body: UserPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_user(id_, body=body, request_options=request_options))

    def post_user(
        self, *, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> UserDto:
        """Create a User.

        Args:
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_user(body=body, request_options=request_options))

    def post_user_unlock(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> GenericResponseDto:
        """Unlock a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully unlocked User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_user_unlock(id_, request_options=request_options))

    def put_user(
        self,
        id_: str,
        *,
        body: UserDto | UserDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UserDto:
        """Update a User.

        Args:
            id_: Value sent with the request.
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_user(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UserWithRawResponse:
        return self._with_raw_response


class AsyncUser:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncUserWithRawResponse(client, server)

    async def delete_user(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_user(id_, request_options=request_options))

    async def get_user(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> UserDto:
        """Get a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_user(id_, request_options=request_options))

    async def get_users(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UserListDto:
        """Get a page of Users.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Users

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_users(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def patch_user(
        self,
        id_: UUID,
        *,
        body: UserPatchDto | UserPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UserDto:
        """Patch a User identified by its ID.

        Args:
            id_: ID of User
            body: UserPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.patch_user(id_, body=body, request_options=request_options))

    async def post_user(
        self, *, body: UserDto | UserDtoDict | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UserDto:
        """Create a User.

        Args:
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_user(body=body, request_options=request_options))

    async def post_user_unlock(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GenericResponseDto:
        """Unlock a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully unlocked User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_user_unlock(id_, request_options=request_options))

    async def put_user(
        self,
        id_: str,
        *,
        body: UserDto | UserDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UserDto:
        """Update a User.

        Args:
            id_: Value sent with the request.
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            User

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_user(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUserWithRawResponse:
        return self._with_raw_response


class UserWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_user(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Delete a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def get_user(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UserDto, GetUserErrorBody]:
        """Get a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[UserDto],
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    def get_users(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UserListDto, GetUsersErrorBody]:
        """Get a page of Users.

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
            url_template=self._server.default("/api/v1/users"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[UserListDto],
            error_mapper=get_users_error_mapper,
            request_options=request_options,
        )

    def patch_user(
        self,
        id_: UUID,
        *,
        body: UserPatchDto | UserPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UserDto, PatchUserErrorBody]:
        """Patch a User identified by its ID.

        Args:
            id_: ID of User
            body: UserPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserPatchDto | UserPatchDtoDict | None](body),
            decoder=json_decoder[UserDto],
            error_mapper=patch_user_error_mapper,
            request_options=request_options,
        )

    def post_user(
        self, *, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UserDto, PostUserErrorBody]:
        """Create a User.

        Args:
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserDto | UserDtoDict | None](body),
            decoder=json_decoder[UserDto],
            error_mapper=post_user_error_mapper,
            request_options=request_options,
        )

    def post_user_unlock(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GenericResponseDto, PostUserUnlockErrorBody]:
        """Unlock a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/users/{id}/unlock"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[GenericResponseDto],
            error_mapper=post_user_unlock_error_mapper,
            request_options=request_options,
        )

    def put_user(
        self,
        id_: str,
        *,
        body: UserDto | UserDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UserDto, PutUserErrorBody]:
        """Update a User.

        Args:
            id_: Value sent with the request.
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserDto | UserDtoDict | None](body),
            decoder=json_decoder[UserDto],
            error_mapper=put_user_error_mapper,
            request_options=request_options,
        )


class AsyncUserWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_user(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Delete a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def get_user(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UserDto, GetUserErrorBody]:
        """Get a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[UserDto],
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    async def get_users(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UserListDto, GetUsersErrorBody]:
        """Get a page of Users.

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
            url_template=self._server.default("/api/v1/users"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[UserListDto],
            error_mapper=get_users_error_mapper,
            request_options=request_options,
        )

    async def patch_user(
        self,
        id_: UUID,
        *,
        body: UserPatchDto | UserPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UserDto, PatchUserErrorBody]:
        """Patch a User identified by its ID.

        Args:
            id_: ID of User
            body: UserPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserPatchDto | UserPatchDtoDict | None](body),
            decoder=async_json_decoder[UserDto],
            error_mapper=patch_user_error_mapper,
            request_options=request_options,
        )

    async def post_user(
        self, *, body: UserDto | UserDtoDict | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UserDto, PostUserErrorBody]:
        """Create a User.

        Args:
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserDto | UserDtoDict | None](body),
            decoder=async_json_decoder[UserDto],
            error_mapper=post_user_error_mapper,
            request_options=request_options,
        )

    async def post_user_unlock(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GenericResponseDto, PostUserUnlockErrorBody]:
        """Unlock a User identified by its ID.

        Args:
            id_: ID of User
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/users/{id}/unlock"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[GenericResponseDto],
            error_mapper=post_user_unlock_error_mapper,
            request_options=request_options,
        )

    async def put_user(
        self,
        id_: str,
        *,
        body: UserDto | UserDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UserDto, PutUserErrorBody]:
        """Update a User.

        Args:
            id_: Value sent with the request.
            body: UserDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/users/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserDto | UserDtoDict | None](body),
            decoder=async_json_decoder[UserDto],
            error_mapper=put_user_error_mapper,
            request_options=request_options,
        )
