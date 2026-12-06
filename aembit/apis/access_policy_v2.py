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
from ..errors.delete_access_policy_v2_error import DeleteAccessPolicyV2ErrorBody, delete_access_policy_v2_error_mapper
from ..errors.get_access_policies_v2_error import GetAccessPoliciesV2ErrorBody, get_access_policies_v2_error_mapper
from ..errors.get_access_policy_by_workloads_v2_error import (
    GetAccessPolicyByWorkloadsV2ErrorBody,
    get_access_policy_by_workloads_v2_error_mapper,
)
from ..errors.get_access_policy_credential_mappings_v2_error import (
    GetAccessPolicyCredentialMappingsV2ErrorBody,
    get_access_policy_credential_mappings_v2_error_mapper,
)
from ..errors.get_access_policy_notes_v2_error import (
    GetAccessPolicyNotesV2ErrorBody,
    get_access_policy_notes_v2_error_mapper,
)
from ..errors.get_access_policy_v2_error import GetAccessPolicyV2ErrorBody, get_access_policy_v2_error_mapper
from ..errors.patch_access_policy_v2_error import PatchAccessPolicyV2ErrorBody, patch_access_policy_v2_error_mapper
from ..errors.post_access_policy_note_v2_error import (
    PostAccessPolicyNoteV2ErrorBody,
    post_access_policy_note_v2_error_mapper,
)
from ..errors.post_access_policy_v2_error import PostAccessPolicyV2ErrorBody, post_access_policy_v2_error_mapper
from ..errors.put_access_policy_v2_error import PutAccessPolicyV2ErrorBody, put_access_policy_v2_error_mapper
from ..models.create_policy_dto import CreatePolicyDto, CreatePolicyDtoDict
from ..models.get_policy_dto import GetPolicyDto
from ..models.get_policy_dto_list_dto import GetPolicyDtoListDto
from ..models.patch_policy_v2_dto import PatchPolicyV2Dto, PatchPolicyV2DtoDict
from ..models.policy_note_dto import PolicyNoteDto, PolicyNoteDtoDict
from ..models.policy_note_dto_list_dto import PolicyNoteDtoListDto
from ..server.server import Server


class AccessPolicyV2:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AccessPolicyV2WithRawResponse(client, server)

    def delete_access_policy_v2(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.delete_access_policy_v2(id_, request_options=request_options))

    def get_access_policies_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "ModifiedAt desc",
        group_by: str | None = "",
        query: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPolicyDtoListDto:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            query: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Policies

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_policies_v2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                query=query,
                request_options=request_options,
            ),
        )

    def get_access_policy_by_workloads_v2(
        self, client_workload_id: UUID, server_workload_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyDto:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_policy_by_workloads_v2(
                client_workload_id, server_workload_id, request_options=request_options
            ),
        )

    def get_access_policy_credential_mappings_v2(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> PolicyNoteDtoListDto:
        """Retrieves credential mappings of Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Credential Mappings

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_policy_credential_mappings_v2(id_, request_options=request_options)
        )

    def get_access_policy_notes_v2(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> PolicyNoteDtoListDto:
        """Retrieves note information for an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Policy Notes

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_access_policy_notes_v2(id_, request_options=request_options))

    def get_access_policy_v2(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> GetPolicyDto:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.get_access_policy_v2(id_, request_options=request_options))

    def patch_access_policy_v2(
        self,
        id_: UUID,
        *,
        body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyDto:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PatchPolicyV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.patch_access_policy_v2(id_, body=body, request_options=request_options))

    def post_access_policy_note_v2(
        self,
        id_: UUID,
        *,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Note added to an Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_access_policy_note_v2(id_, body=body, request_options=request_options)
        )

    def post_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyDto:
        """Create an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.post_access_policy_v2(body=body, request_options=request_options))

    def put_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyDto:
        """Update an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(self._with_raw_response.put_access_policy_v2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccessPolicyV2WithRawResponse:
        return self._with_raw_response


class AsyncAccessPolicyV2:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAccessPolicyV2WithRawResponse(client, server)

    async def delete_access_policy_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_access_policy_v2(id_, request_options=request_options))

    async def get_access_policies_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "ModifiedAt desc",
        group_by: str | None = "",
        query: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPolicyDtoListDto:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            query: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Policies

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_policies_v2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                query=query,
                request_options=request_options,
            ),
        )

    async def get_access_policy_by_workloads_v2(
        self,
        client_workload_id: UUID,
        server_workload_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPolicyDto:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_policy_by_workloads_v2(
                client_workload_id, server_workload_id, request_options=request_options
            ),
        )

    async def get_access_policy_credential_mappings_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PolicyNoteDtoListDto:
        """Retrieves credential mappings of Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Credential Mappings

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_policy_credential_mappings_v2(id_, request_options=request_options)
        )

    async def get_access_policy_notes_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PolicyNoteDtoListDto:
        """Retrieves note information for an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Policy Notes

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_access_policy_notes_v2(id_, request_options=request_options))

    async def get_access_policy_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyDto:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.get_access_policy_v2(id_, request_options=request_options))

    async def patch_access_policy_v2(
        self,
        id_: UUID,
        *,
        body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyDto:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PatchPolicyV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Patched Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_access_policy_v2(id_, body=body, request_options=request_options)
        )

    async def post_access_policy_note_v2(
        self,
        id_: UUID,
        *,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Note added to an Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_access_policy_note_v2(id_, body=body, request_options=request_options)
        )

    async def post_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyDto:
        """Create an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.post_access_policy_v2(body=body, request_options=request_options))

    async def put_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyDto:
        """Update an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated Access Policy

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(await self._with_raw_response.put_access_policy_v2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccessPolicyV2WithRawResponse:
        return self._with_raw_response


class AccessPolicyV2WithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_access_policy_v2(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccessPolicyV2ErrorBody]:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v2/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    def get_access_policies_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "ModifiedAt desc",
        group_by: str | None = "",
        query: str | None = "",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPolicyDtoListDto, GetAccessPoliciesV2ErrorBody]:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            query: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
                param[str | None]("query", query),
            ],
            decoder=json_decoder[GetPolicyDtoListDto],
            error_mapper=get_access_policies_v2_error_mapper,
            request_options=request_options,
        )

    def get_access_policy_by_workloads_v2(
        self, client_workload_id: UUID, server_workload_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyDto, GetAccessPolicyByWorkloadsV2ErrorBody]:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v2/access-policies/getByWorkloadIds/{clientWorkloadId}/{serverWorkloadId}"
            ),
            path_params=[
                param[UUID]("clientWorkloadId", client_workload_id),
                param[UUID]("serverWorkloadId", server_workload_id),
            ],
            decoder=json_decoder[GetPolicyDto],
            error_mapper=get_access_policy_by_workloads_v2_error_mapper,
            request_options=request_options,
        )

    def get_access_policy_credential_mappings_v2(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PolicyNoteDtoListDto, GetAccessPolicyCredentialMappingsV2ErrorBody]:
        """Retrieves credential mappings of Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies/{id}/credential-mappings"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[PolicyNoteDtoListDto],
            error_mapper=get_access_policy_credential_mappings_v2_error_mapper,
            request_options=request_options,
        )

    def get_access_policy_notes_v2(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PolicyNoteDtoListDto, GetAccessPolicyNotesV2ErrorBody]:
        """Retrieves note information for an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies/{id}/notes"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[PolicyNoteDtoListDto],
            error_mapper=get_access_policy_notes_v2_error_mapper,
            request_options=request_options,
        )

    def get_access_policy_v2(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyDto, GetAccessPolicyV2ErrorBody]:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=json_decoder[GetPolicyDto],
            error_mapper=get_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    def patch_access_policy_v2(
        self,
        id_: UUID,
        *,
        body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyDto, PatchAccessPolicyV2ErrorBody]:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PatchPolicyV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v2/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PatchPolicyV2Dto | PatchPolicyV2DtoDict | None](body),
            decoder=json_decoder[CreatePolicyDto],
            error_mapper=patch_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    def post_access_policy_note_v2(
        self,
        id_: UUID,
        *,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostAccessPolicyNoteV2ErrorBody]:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/access-policies/{id}/notes"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyNoteDto | PolicyNoteDtoDict | None](body),
            decoder=empty_response,
            error_mapper=post_access_policy_note_v2_error_mapper,
            request_options=request_options,
        )

    def post_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyDto, PostAccessPolicyV2ErrorBody]:
        """Create an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/access-policies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePolicyDto | CreatePolicyDtoDict | None](body),
            decoder=json_decoder[CreatePolicyDto],
            error_mapper=post_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    def put_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyDto, PutAccessPolicyV2ErrorBody]:
        """Update an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/access-policies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePolicyDto | CreatePolicyDtoDict | None](body),
            decoder=json_decoder[CreatePolicyDto],
            error_mapper=put_access_policy_v2_error_mapper,
            request_options=request_options,
        )


class AsyncAccessPolicyV2WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_access_policy_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccessPolicyV2ErrorBody]:
        """Delete an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v2/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def get_access_policies_v2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "ModifiedAt desc",
        group_by: str | None = "",
        query: str | None = "",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPolicyDtoListDto, GetAccessPoliciesV2ErrorBody]:
        """Retrieve a page of Access Policies.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Filter returned access policies using either a string or a key:value combination
            order: Value sent with the request.
            group_by: Value sent with the request.
            query: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
                param[str | None]("query", query),
            ],
            decoder=async_json_decoder[GetPolicyDtoListDto],
            error_mapper=get_access_policies_v2_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy_by_workloads_v2(
        self,
        client_workload_id: UUID,
        server_workload_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPolicyDto, GetAccessPolicyByWorkloadsV2ErrorBody]:
        """Get the Access Policy identified by a Client and Server Workload.

        Args:
            client_workload_id: ID of Client Workload
            server_workload_id: ID of Server Workload
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v2/access-policies/getByWorkloadIds/{clientWorkloadId}/{serverWorkloadId}"
            ),
            path_params=[
                param[UUID]("clientWorkloadId", client_workload_id),
                param[UUID]("serverWorkloadId", server_workload_id),
            ],
            decoder=async_json_decoder[GetPolicyDto],
            error_mapper=get_access_policy_by_workloads_v2_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy_credential_mappings_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PolicyNoteDtoListDto, GetAccessPolicyCredentialMappingsV2ErrorBody]:
        """Retrieves credential mappings of Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies/{id}/credential-mappings"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[PolicyNoteDtoListDto],
            error_mapper=get_access_policy_credential_mappings_v2_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy_notes_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PolicyNoteDtoListDto, GetAccessPolicyNotesV2ErrorBody]:
        """Retrieves note information for an Access Policy.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies/{id}/notes"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[PolicyNoteDtoListDto],
            error_mapper=get_access_policy_notes_v2_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy_v2(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyDto, GetAccessPolicyV2ErrorBody]:
        """Get the Access Policy identified by its ID.

        Args:
            id_: ID of Access Policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            decoder=async_json_decoder[GetPolicyDto],
            error_mapper=get_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def patch_access_policy_v2(
        self,
        id_: UUID,
        *,
        body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyDto, PatchAccessPolicyV2ErrorBody]:
        """Patch an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PatchPolicyV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v2/access-policies/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PatchPolicyV2Dto | PatchPolicyV2DtoDict | None](body),
            decoder=async_json_decoder[CreatePolicyDto],
            error_mapper=patch_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def post_access_policy_note_v2(
        self,
        id_: UUID,
        *,
        body: PolicyNoteDto | PolicyNoteDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostAccessPolicyNoteV2ErrorBody]:
        """Add a note to an Access Policy.

        Args:
            id_: ID of Access Policy
            body: PolicyNoteDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/access-policies/{id}/notes"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyNoteDto | PolicyNoteDtoDict | None](body),
            decoder=async_empty_response,
            error_mapper=post_access_policy_note_v2_error_mapper,
            request_options=request_options,
        )

    async def post_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyDto, PostAccessPolicyV2ErrorBody]:
        """Create an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/access-policies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePolicyDto | CreatePolicyDtoDict | None](body),
            decoder=async_json_decoder[CreatePolicyDto],
            error_mapper=post_access_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def put_access_policy_v2(
        self,
        *,
        body: CreatePolicyDto | CreatePolicyDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyDto, PutAccessPolicyV2ErrorBody]:
        """Update an Access Policy.

        Args:
            body: CreatePolicyDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/access-policies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePolicyDto | CreatePolicyDtoDict | None](body),
            decoder=async_json_decoder[CreatePolicyDto],
            error_mapper=put_access_policy_v2_error_mapper,
            request_options=request_options,
        )
