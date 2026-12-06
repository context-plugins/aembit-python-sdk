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
from ..errors.delete_agent_controller_error import DeleteAgentControllerErrorBody, delete_agent_controller_error_mapper
from ..errors.get_agent_controller_error import GetAgentControllerErrorBody, get_agent_controller_error_mapper
from ..errors.get_agent_controllers_error import GetAgentControllersErrorBody, get_agent_controllers_error_mapper
from ..errors.patch_agent_controller_error import PatchAgentControllerErrorBody, patch_agent_controller_error_mapper
from ..errors.post_agent_controller_device_code_error import (
    PostAgentControllerDeviceCodeErrorBody,
    post_agent_controller_device_code_error_mapper,
)
from ..errors.post_agent_controller_error import PostAgentControllerErrorBody, post_agent_controller_error_mapper
from ..errors.put_agent_controller_error import PutAgentControllerErrorBody, put_agent_controller_error_mapper
from ..models.agent_controller_device_code_dto import AgentControllerDeviceCodeDto
from ..models.agent_controller_dto import AgentControllerDto, AgentControllerDtoDict
from ..models.agent_controller_list_dto import AgentControllerListDto
from ..models.agent_controller_patch_dto import AgentControllerPatchDto, AgentControllerPatchDtoDict
from ..server.server import Server


class AgentController:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AgentControllerWithRawResponse(client, server)

    def delete_agent_controller(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_agent_controller(id_, request_options=request_options))

    def get_agent_controller(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> AgentControllerDto:
        """Get an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_agent_controller(id_, request_options=request_options))

    def get_agent_controllers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        check_tls_type: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentControllerListDto:
        """Get a page of Agent Controllers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            check_tls_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Agent Controllers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_controllers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                check_tls_type=check_tls_type,
                request_options=request_options,
            ),
        )

    def patch_agent_controller(
        self,
        id_: UUID,
        *,
        body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentControllerDto:
        """Patch an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            body: AgentControllerPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_agent_controller(id_, body=body, request_options=request_options))

    def post_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentControllerDto:
        """Create an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_agent_controller(body=body, request_options=request_options))

    def post_agent_controller_device_code(
        self, agent_controller_external_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> AgentControllerDeviceCodeDto:
        """Generate a Device Code for an Agent Controller.

        Args:
            agent_controller_external_id: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Agent Controller Device Code

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_agent_controller_device_code(
                agent_controller_external_id, request_options=request_options
            ),
        )

    def put_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentControllerDto:
        """Update an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_agent_controller(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AgentControllerWithRawResponse:
        return self._with_raw_response


class AsyncAgentController:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAgentControllerWithRawResponse(client, server)

    async def delete_agent_controller(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_agent_controller(id_, request_options=request_options))

    async def get_agent_controller(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AgentControllerDto:
        """Get an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_agent_controller(id_, request_options=request_options))

    async def get_agent_controllers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        check_tls_type: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentControllerListDto:
        """Get a page of Agent Controllers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            check_tls_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Agent Controllers

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_controllers(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                check_tls_type=check_tls_type,
                request_options=request_options,
            ),
        )

    async def patch_agent_controller(
        self,
        id_: UUID,
        *,
        body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentControllerDto:
        """Patch an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            body: AgentControllerPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_agent_controller(id_, body=body, request_options=request_options)
        )

    async def post_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentControllerDto:
        """Create an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_agent_controller(body=body, request_options=request_options))

    async def post_agent_controller_device_code(
        self, agent_controller_external_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AgentControllerDeviceCodeDto:
        """Generate a Device Code for an Agent Controller.

        Args:
            agent_controller_external_id: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Agent Controller Device Code

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_agent_controller_device_code(
                agent_controller_external_id, request_options=request_options
            ),
        )

    async def put_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentControllerDto:
        """Update an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Agent Controller

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_agent_controller(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAgentControllerWithRawResponse:
        return self._with_raw_response


class AgentControllerWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_agent_controller(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAgentControllerErrorBody]:
        """Delete an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/agent-controllers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_agent_controller_error_mapper,
            request_options=request_options,
        )

    def get_agent_controller(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AgentControllerDto, GetAgentControllerErrorBody]:
        """Get an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/agent-controllers/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[AgentControllerDto],
            error_mapper=get_agent_controller_error_mapper,
            request_options=request_options,
        )

    def get_agent_controllers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        check_tls_type: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerListDto, GetAgentControllersErrorBody]:
        """Get a page of Agent Controllers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            check_tls_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/agent-controllers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
                param[bool | None]("check-tls-type", check_tls_type),
            ],
            decoder=json_decoder[AgentControllerListDto],
            error_mapper=get_agent_controllers_error_mapper,
            request_options=request_options,
        )

    def patch_agent_controller(
        self,
        id_: UUID,
        *,
        body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerDto, PatchAgentControllerErrorBody]:
        """Patch an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            body: AgentControllerPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/agent-controllers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentControllerPatchDto | AgentControllerPatchDtoDict | None](body),
            decoder=json_decoder[AgentControllerDto],
            error_mapper=patch_agent_controller_error_mapper,
            request_options=request_options,
        )

    def post_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerDto, PostAgentControllerErrorBody]:
        """Create an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/agent-controllers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentControllerDto | AgentControllerDtoDict | None](body),
            decoder=json_decoder[AgentControllerDto],
            error_mapper=post_agent_controller_error_mapper,
            request_options=request_options,
        )

    def post_agent_controller_device_code(
        self, agent_controller_external_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AgentControllerDeviceCodeDto, PostAgentControllerDeviceCodeErrorBody]:
        """Generate a Device Code for an Agent Controller.

        Args:
            agent_controller_external_id: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/agent-controllers/{agentControllerExternalId}/device-code"),
            path_params=[param[UUID]("agentControllerExternalId", agent_controller_external_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[AgentControllerDeviceCodeDto],
            error_mapper=post_agent_controller_device_code_error_mapper,
            request_options=request_options,
        )

    def put_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerDto, PutAgentControllerErrorBody]:
        """Update an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/agent-controllers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentControllerDto | AgentControllerDtoDict | None](body),
            decoder=json_decoder[AgentControllerDto],
            error_mapper=put_agent_controller_error_mapper,
            request_options=request_options,
        )


class AsyncAgentControllerWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_agent_controller(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAgentControllerErrorBody]:
        """Delete an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/agent-controllers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_agent_controller_error_mapper,
            request_options=request_options,
        )

    async def get_agent_controller(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AgentControllerDto, GetAgentControllerErrorBody]:
        """Get an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/agent-controllers/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[AgentControllerDto],
            error_mapper=get_agent_controller_error_mapper,
            request_options=request_options,
        )

    async def get_agent_controllers(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        check_tls_type: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerListDto, GetAgentControllersErrorBody]:
        """Get a page of Agent Controllers.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            check_tls_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/agent-controllers"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
                param[bool | None]("check-tls-type", check_tls_type),
            ],
            decoder=async_json_decoder[AgentControllerListDto],
            error_mapper=get_agent_controllers_error_mapper,
            request_options=request_options,
        )

    async def patch_agent_controller(
        self,
        id_: UUID,
        *,
        body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerDto, PatchAgentControllerErrorBody]:
        """Patch an Agent Controller identified by its ID.

        Args:
            id_: ID of Agent Controller
            body: AgentControllerPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/agent-controllers/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentControllerPatchDto | AgentControllerPatchDtoDict | None](body),
            decoder=async_json_decoder[AgentControllerDto],
            error_mapper=patch_agent_controller_error_mapper,
            request_options=request_options,
        )

    async def post_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerDto, PostAgentControllerErrorBody]:
        """Create an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/agent-controllers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentControllerDto | AgentControllerDtoDict | None](body),
            decoder=async_json_decoder[AgentControllerDto],
            error_mapper=post_agent_controller_error_mapper,
            request_options=request_options,
        )

    async def post_agent_controller_device_code(
        self, agent_controller_external_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AgentControllerDeviceCodeDto, PostAgentControllerDeviceCodeErrorBody]:
        """Generate a Device Code for an Agent Controller.

        Args:
            agent_controller_external_id: ID of Agent Controller
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/agent-controllers/{agentControllerExternalId}/device-code"),
            path_params=[param[UUID]("agentControllerExternalId", agent_controller_external_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[AgentControllerDeviceCodeDto],
            error_mapper=post_agent_controller_device_code_error_mapper,
            request_options=request_options,
        )

    async def put_agent_controller(
        self,
        *,
        body: AgentControllerDto | AgentControllerDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentControllerDto, PutAgentControllerErrorBody]:
        """Update an Agent Controller.

        Args:
            body: AgentControllerDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/agent-controllers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentControllerDto | AgentControllerDtoDict | None](body),
            decoder=async_json_decoder[AgentControllerDto],
            error_mapper=put_agent_controller_error_mapper,
            request_options=request_options,
        )
