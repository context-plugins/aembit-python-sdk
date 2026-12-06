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
from ..errors.delete_access_policy_error import DeleteAccessPolicyErrorBody, delete_access_policy_error_mapper
from ..errors.get_access_policies_error import GetAccessPoliciesErrorBody, get_access_policies_error_mapper
from ..errors.get_access_policy_by_workloads_error import (
    GetAccessPolicyByWorkloadsErrorBody,
    get_access_policy_by_workloads_error_mapper,
)
from ..errors.get_access_policy_error import GetAccessPolicyErrorBody, get_access_policy_error_mapper
from ..errors.patch_access_policy_error import PatchAccessPolicyErrorBody, patch_access_policy_error_mapper
from ..errors.post_access_policy_error import PostAccessPolicyErrorBody, post_access_policy_error_mapper
from ..errors.post_access_policy_note_error import PostAccessPolicyNoteErrorBody, post_access_policy_note_error_mapper
from ..errors.put_access_policy_error import PutAccessPolicyErrorBody, put_access_policy_error_mapper
from ..models.policy_dto import PolicyDto, PolicyDtoDict
from ..models.policy_external_dto import PolicyExternalDto
from ..models.policy_list_dto import PolicyListDto
from ..models.policy_note_dto import PolicyNoteDto, PolicyNoteDtoDict
from ..models.policy_patch_dto import PolicyPatchDto, PolicyPatchDtoDict
from ..server.server import Server


class AccessPolicyDeprecated:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AccessPolicyDeprecatedWithRawResponse(client, server)

    def delete_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_access_policy(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_access_policies(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolicyListDto:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Policies

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_policies(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def get_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolicyExternalDto:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_policy(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_access_policy_by_workloads(
        self,
        client_workload_id: UUID,
        server_workload_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolicyExternalDto:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_policy_by_workloads(
                client_workload_id,
                server_workload_id,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyPatchDto | PolicyPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolicyDto:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_access_policy(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolicyDto:
        """Create an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_access_policy(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_access_policy_note(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Note added to an Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_access_policy_note(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolicyDto:
        """Update an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_access_policy(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AccessPolicyDeprecatedWithRawResponse:
        return self._with_raw_response


class AsyncAccessPolicyDeprecated:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAccessPolicyDeprecatedWithRawResponse(client, server)

    async def delete_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_access_policy(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_access_policies(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolicyListDto:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Policies

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_policies(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def get_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolicyExternalDto:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_policy(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_access_policy_by_workloads(
        self,
        client_workload_id: UUID,
        server_workload_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolicyExternalDto:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_policy_by_workloads(
                client_workload_id,
                server_workload_id,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyPatchDto | PolicyPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolicyDto:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_access_policy(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolicyDto:
        """Create an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_access_policy(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_access_policy_note(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Note added to an Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_access_policy_note(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolicyDto:
        """Update an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_access_policy(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccessPolicyDeprecatedWithRawResponse:
        return self._with_raw_response


class AccessPolicyDeprecatedWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessPolicyErrorBody]:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_access_policy_error_mapper,
            request_options=request_options,
        )

    def get_access_policies(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyListDto, GetAccessPoliciesErrorBody]:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/access-policies"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[PolicyListDto],
            error_mapper=get_access_policies_error_mapper,
            request_options=request_options,
        )

    def get_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyExternalDto, GetAccessPolicyErrorBody]:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[PolicyExternalDto],
            error_mapper=get_access_policy_error_mapper,
            request_options=request_options,
        )

    def get_access_policy_by_workloads(
        self,
        client_workload_id: UUID,
        server_workload_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyExternalDto, GetAccessPolicyByWorkloadsErrorBody]:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/access-policies/getByWorkloadIds/{clientWorkloadId}/{serverWorkloadId}"
            ),
            path_params=[
                param[UUID]("clientWorkloadId", client_workload_id),
                param[UUID]("serverWorkloadId", server_workload_id),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[PolicyExternalDto],
            error_mapper=get_access_policy_by_workloads_error_mapper,
            request_options=request_options,
        )

    def patch_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyPatchDto | PolicyPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyDto, PatchAccessPolicyErrorBody]:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyPatchDto | PolicyPatchDtoDict | None](body),
            decoder=json_decoder[PolicyDto],
            error_mapper=patch_access_policy_error_mapper,
            request_options=request_options,
        )

    def post_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyDto, PostAccessPolicyErrorBody]:
        """Create an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/access-policies"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyDto | PolicyDtoDict | None](body),
            decoder=json_decoder[PolicyDto],
            error_mapper=post_access_policy_error_mapper,
            request_options=request_options,
        )

    def post_access_policy_note(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostAccessPolicyNoteErrorBody]:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/access-policies/{id}/notes"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyNoteDto | PolicyNoteDtoDict | None](body),
            decoder=empty_response,
            error_mapper=post_access_policy_note_error_mapper,
            request_options=request_options,
        )

    def put_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyDto, PutAccessPolicyErrorBody]:
        """Update an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/access-policies"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyDto | PolicyDtoDict | None](body),
            decoder=json_decoder[PolicyDto],
            error_mapper=put_access_policy_error_mapper,
            request_options=request_options,
        )


class AsyncAccessPolicyDeprecatedWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessPolicyErrorBody]:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_access_policy_error_mapper,
            request_options=request_options,
        )

    async def get_access_policies(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyListDto, GetAccessPoliciesErrorBody]:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/access-policies"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[PolicyListDto],
            error_mapper=get_access_policies_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyExternalDto, GetAccessPolicyErrorBody]:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[PolicyExternalDto],
            error_mapper=get_access_policy_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy_by_workloads(
        self,
        client_workload_id: UUID,
        server_workload_id: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyExternalDto, GetAccessPolicyByWorkloadsErrorBody]:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/access-policies/getByWorkloadIds/{clientWorkloadId}/{serverWorkloadId}"
            ),
            path_params=[
                param[UUID]("clientWorkloadId", client_workload_id),
                param[UUID]("serverWorkloadId", server_workload_id),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[PolicyExternalDto],
            error_mapper=get_access_policy_by_workloads_error_mapper,
            request_options=request_options,
        )

    async def patch_access_policy(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyPatchDto | PolicyPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyDto, PatchAccessPolicyErrorBody]:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyPatchDto | PolicyPatchDtoDict | None](body),
            decoder=async_json_decoder[PolicyDto],
            error_mapper=patch_access_policy_error_mapper,
            request_options=request_options,
        )

    async def post_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyDto, PostAccessPolicyErrorBody]:
        """Create an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/access-policies"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyDto | PolicyDtoDict | None](body),
            decoder=async_json_decoder[PolicyDto],
            error_mapper=post_access_policy_error_mapper,
            request_options=request_options,
        )

    async def post_access_policy_note(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostAccessPolicyNoteErrorBody]:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            x_aembit_resource_set: Value sent with the request.
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/access-policies/{id}/notes"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyNoteDto | PolicyNoteDtoDict | None](body),
            decoder=async_empty_response,
            error_mapper=post_access_policy_note_error_mapper,
            request_options=request_options,
        )

    async def put_access_policy(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: PolicyDto | PolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolicyDto, PutAccessPolicyErrorBody]:
        """Update an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: PolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/access-policies"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PolicyDto | PolicyDtoDict | None](body),
            decoder=async_json_decoder[PolicyDto],
            error_mapper=put_access_policy_error_mapper,
            request_options=request_options,
        )
