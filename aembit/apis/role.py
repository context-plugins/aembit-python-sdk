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
from ..errors.delete_role_error import DeleteRoleErrorBody, delete_role_error_mapper
from ..errors.get_role_error import GetRoleErrorBody, get_role_error_mapper
from ..errors.get_roles_error import GetRolesErrorBody, get_roles_error_mapper
from ..errors.patch_role_error import PatchRoleErrorBody, patch_role_error_mapper
from ..errors.post_role_error import PostRoleErrorBody, post_role_error_mapper
from ..errors.put_role_error import PutRoleErrorBody, put_role_error_mapper
from ..models.role_dto import RoleDto, RoleDtoDict
from ..models.role_list_dto import RoleListDto
from ..models.role_patch_dto import RolePatchDto, RolePatchDtoDict
from ..server.server import Server


class Role:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RoleWithRawResponse(client, server)

    def delete_role(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_role(id_, request_options=request_options))

    def get_role(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> RoleDto:
        """Get a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_role(id_, request_options=request_options))

    def get_roles(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> RoleListDto:
        """Get a page of Roles.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Roles

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_roles(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def patch_role(
        self,
        id_: UUID,
        *,
        body: RolePatchDto | RolePatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Patch a Role identified by its ID.

        Args:
            id_: ID of Role
            body: RolePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patch Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_role(id_, body=body, request_options=request_options))

    def post_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RoleDto:
        """Create a new Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_role(body=body, request_options=request_options))

    def put_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RoleDto:
        """Update a Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_role(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RoleWithRawResponse:
        return self._with_raw_response


class AsyncRole:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRoleWithRawResponse(client, server)

    async def delete_role(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_role(id_, request_options=request_options))

    async def get_role(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> RoleDto:
        """Get a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_role(id_, request_options=request_options))

    async def get_roles(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RoleListDto:
        """Get a page of Roles.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Roles

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_roles(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def patch_role(
        self,
        id_: UUID,
        *,
        body: RolePatchDto | RolePatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Patch a Role identified by its ID.

        Args:
            id_: ID of Role
            body: RolePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patch Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.patch_role(id_, body=body, request_options=request_options))

    async def post_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RoleDto:
        """Create a new Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_role(body=body, request_options=request_options))

    async def put_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RoleDto:
        """Update a Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Role

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_role(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRoleWithRawResponse:
        return self._with_raw_response


class RoleWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_role(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRoleErrorBody]:
        """Delete a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/roles/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_role_error_mapper,
            request_options=request_options,
        )

    def get_role(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RoleDto, GetRoleErrorBody]:
        """Get a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/roles/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[RoleDto],
            error_mapper=get_role_error_mapper,
            request_options=request_options,
        )

    def get_roles(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RoleListDto, GetRolesErrorBody]:
        """Get a page of Roles.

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
            url_template=self._server.default("/api/v1/roles"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=json_decoder[RoleListDto],
            error_mapper=get_roles_error_mapper,
            request_options=request_options,
        )

    def patch_role(
        self,
        id_: UUID,
        *,
        body: RolePatchDto | RolePatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PatchRoleErrorBody]:
        """Patch a Role identified by its ID.

        Args:
            id_: ID of Role
            body: RolePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/roles/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RolePatchDto | RolePatchDtoDict | None](body),
            decoder=empty_response,
            error_mapper=patch_role_error_mapper,
            request_options=request_options,
        )

    def post_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RoleDto, PostRoleErrorBody]:
        """Create a new Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/roles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleDto | RoleDtoDict | None](body),
            decoder=json_decoder[RoleDto],
            error_mapper=post_role_error_mapper,
            request_options=request_options,
        )

    def put_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RoleDto, PutRoleErrorBody]:
        """Update a Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/roles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleDto | RoleDtoDict | None](body),
            decoder=json_decoder[RoleDto],
            error_mapper=put_role_error_mapper,
            request_options=request_options,
        )


class AsyncRoleWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_role(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRoleErrorBody]:
        """Delete a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/roles/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_role_error_mapper,
            request_options=request_options,
        )

    async def get_role(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RoleDto, GetRoleErrorBody]:
        """Get a Role identified by its ID.

        Args:
            id_: ID of Role
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/roles/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[RoleDto],
            error_mapper=get_role_error_mapper,
            request_options=request_options,
        )

    async def get_roles(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RoleListDto, GetRolesErrorBody]:
        """Get a page of Roles.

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
            url_template=self._server.default("/api/v1/roles"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            decoder=async_json_decoder[RoleListDto],
            error_mapper=get_roles_error_mapper,
            request_options=request_options,
        )

    async def patch_role(
        self,
        id_: UUID,
        *,
        body: RolePatchDto | RolePatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PatchRoleErrorBody]:
        """Patch a Role identified by its ID.

        Args:
            id_: ID of Role
            body: RolePatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/roles/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RolePatchDto | RolePatchDtoDict | None](body),
            decoder=async_empty_response,
            error_mapper=patch_role_error_mapper,
            request_options=request_options,
        )

    async def post_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RoleDto, PostRoleErrorBody]:
        """Create a new Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/roles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleDto | RoleDtoDict | None](body),
            decoder=async_json_decoder[RoleDto],
            error_mapper=post_role_error_mapper,
            request_options=request_options,
        )

    async def put_role(
        self, *, body: RoleDto | RoleDtoDict | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RoleDto, PutRoleErrorBody]:
        """Update a Role.

        Args:
            body: RoleDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/roles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleDto | RoleDtoDict | None](body),
            decoder=async_json_decoder[RoleDto],
            error_mapper=put_role_error_mapper,
            request_options=request_options,
        )
