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
from ..errors.delete_access_condition2_error import (
    DeleteAccessCondition2ErrorBody,
    delete_access_condition2_error_mapper,
)
from ..errors.get_access_condition2_error import GetAccessCondition2ErrorBody, get_access_condition2_error_mapper
from ..errors.get_access_conditions2_error import GetAccessConditions2ErrorBody, get_access_conditions2_error_mapper
from ..errors.patch_access_condition2_error import PatchAccessCondition2ErrorBody, patch_access_condition2_error_mapper
from ..errors.post_access_condition2_error import PostAccessCondition2ErrorBody, post_access_condition2_error_mapper
from ..errors.put_access_condition2_error import PutAccessCondition2ErrorBody, put_access_condition2_error_mapper
from ..models.access_condition_patch_dto import AccessConditionPatchDto, AccessConditionPatchDtoDict
from ..models.access_condition_v2_dto_access_condition_list_dto import AccessConditionV2DtoAccessConditionListDto
from ..models.unions.api_v2_access_conditions_request import (
    ApiV2AccessConditionsRequest,
    ApiV2AccessConditionsRequestDict,
)
from ..models.unions.api_v2_access_conditions_response import ApiV2AccessConditionsResponse
from ..server.server import Server


class AccessConditionV2:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AccessConditionV2WithRawResponse(client, server)

    def delete_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_access_condition2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Get the Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_condition2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    def get_access_conditions2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccessConditionV2DtoAccessConditionListDto:
        """Retrieve a page of Aembit Access Conditions.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Conditions

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_conditions2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    def patch_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Patch a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_access_condition2(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def post_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Create an Aembit Access Condition which can then be associated with an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully created Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_access_condition2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    def put_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Update a specific Access Condition identified by its ID.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_access_condition2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AccessConditionV2WithRawResponse:
        return self._with_raw_response


class AsyncAccessConditionV2:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAccessConditionV2WithRawResponse(client, server)

    async def delete_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Not Found Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_access_condition2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Get the Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_condition2(
                id_, x_aembit_resource_set=x_aembit_resource_set, request_options=request_options
            ),
        )

    async def get_access_conditions2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccessConditionV2DtoAccessConditionListDto:
        """Retrieve a page of Aembit Access Conditions.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of Access Conditions

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_conditions2(
                page=page,
                per_page=per_page,
                filter_=filter_,
                order=order,
                group_by=group_by,
                x_aembit_resource_set=x_aembit_resource_set,
                request_options=request_options,
            ),
        )

    async def patch_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Patch a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_access_condition2(
                id_, x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def post_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Create an Aembit Access Condition which can then be associated with an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully created Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_access_condition2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    async def put_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2AccessConditionsResponse:
        """Update a specific Access Condition identified by its ID.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated Access Condition

        Raises:
            ApiError: Bad Request Not Authenticated Internal Server Error ``error`` is ``GenericResponseDto |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_access_condition2(
                x_aembit_resource_set=x_aembit_resource_set, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccessConditionV2WithRawResponse:
        return self._with_raw_response


class AccessConditionV2WithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessCondition2ErrorBody]:
        """Delete a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v2/access-conditions/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=delete_access_condition2_error_mapper,
            request_options=request_options,
        )

    def get_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, GetAccessCondition2ErrorBody]:
        """Get the Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-conditions/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=get_access_condition2_error_mapper,
            request_options=request_options,
        )

    def get_access_conditions2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccessConditionV2DtoAccessConditionListDto, GetAccessConditions2ErrorBody]:
        """Retrieve a page of Aembit Access Conditions.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-conditions"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=json_decoder[AccessConditionV2DtoAccessConditionListDto],
            error_mapper=get_access_conditions2_error_mapper,
            request_options=request_options,
        )

    def patch_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, PatchAccessCondition2ErrorBody]:
        """Patch a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v2/access-conditions/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AccessConditionPatchDto | AccessConditionPatchDtoDict | None](body),
            decoder=json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=patch_access_condition2_error_mapper,
            request_options=request_options,
        )

    def post_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, PostAccessCondition2ErrorBody]:
        """Create an Aembit Access Condition which can then be associated with an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/access-conditions"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None](body),
            decoder=json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=post_access_condition2_error_mapper,
            request_options=request_options,
        )

    def put_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, PutAccessCondition2ErrorBody]:
        """Update a specific Access Condition identified by its ID.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/access-conditions"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None](body),
            decoder=json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=put_access_condition2_error_mapper,
            request_options=request_options,
        )


class AsyncAccessConditionV2WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessCondition2ErrorBody]:
        """Delete a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v2/access-conditions/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=delete_access_condition2_error_mapper,
            request_options=request_options,
        )

    async def get_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, GetAccessCondition2ErrorBody]:
        """Get the Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-conditions/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=get_access_condition2_error_mapper,
            request_options=request_options,
        )

    async def get_access_conditions2(
        self,
        *,
        page: int | None = 1,
        per_page: int | None = 100,
        filter_: str | None = "",
        order: str | None = "",
        group_by: str | None = "",
        x_aembit_resource_set: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccessConditionV2DtoAccessConditionListDto, GetAccessConditions2ErrorBody]:
        """Retrieve a page of Aembit Access Conditions.

        Args:
            page: Value sent with the request.
            per_page: Value sent with the request.
            filter_: Value sent with the request.
            order: Value sent with the request.
            group_by: Value sent with the request.
            x_aembit_resource_set: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v2/access-conditions"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("per-page", per_page),
                param[str | None]("filter", filter_),
                param[str | None]("order", order),
                param[str | None]("group-by", group_by),
            ],
            headers=[param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set)],
            decoder=async_json_decoder[AccessConditionV2DtoAccessConditionListDto],
            error_mapper=get_access_conditions2_error_mapper,
            request_options=request_options,
        )

    async def patch_access_condition2(
        self,
        id_: UUID,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, PatchAccessCondition2ErrorBody]:
        """Patch a specific Access Condition identified by its ID.

        Args:
            id_: ID of Access Condition
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionPatchDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v2/access-conditions/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AccessConditionPatchDto | AccessConditionPatchDtoDict | None](body),
            decoder=async_json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=patch_access_condition2_error_mapper,
            request_options=request_options,
        )

    async def post_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, PostAccessCondition2ErrorBody]:
        """Create an Aembit Access Condition which can then be associated with an Access Policy.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionV2DTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v2/access-conditions"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None](body),
            decoder=async_json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=post_access_condition2_error_mapper,
            request_options=request_options,
        )

    async def put_access_condition2(
        self,
        *,
        x_aembit_resource_set: UUID | None = None,
        body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2AccessConditionsResponse, PutAccessCondition2ErrorBody]:
        """Update a specific Access Condition identified by its ID.

        Args:
            x_aembit_resource_set: Value sent with the request.
            body: AccessConditionDTO
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v2/access-conditions"),
            headers=[
                param[UUID | None]("X-Aembit-ResourceSet", x_aembit_resource_set),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None](body),
            decoder=async_json_decoder[ApiV2AccessConditionsResponse],
            error_mapper=put_access_condition2_error_mapper,
            request_options=request_options,
        )
