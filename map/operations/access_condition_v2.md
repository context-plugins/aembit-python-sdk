<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessConditionV2 — operations

Accessor: `client.access_condition_v2` · Source: `aembit/apis/access_condition_v2.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_condition_v2.delete_access_condition2

- **Route**: `DELETE /api/v2/access-conditions/{id}`
- **Signature**: `def delete_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessCondition2ErrorBody]`
- **Error**: `DeleteAccessCondition2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessCondition2ErrorBody` | `aembit/errors/delete_access_condition2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_v2.get_access_condition2

- **Route**: `GET /api/v2/access-conditions/{id}`
- **Signature**: `def get_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ApiV2AccessConditionsResponse`
- **Returns (raw)**: `ApiResult[ApiV2AccessConditionsResponse, GetAccessCondition2ErrorBody]`
- **Error**: `GetAccessCondition2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2AccessConditionsResponse` | `aembit/models/unions/api_v2_access_conditions_response.py` |
| `GetAccessCondition2ErrorBody` | `aembit/errors/get_access_condition2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_v2.get_access_conditions2

- **Route**: `GET /api/v2/access-conditions`
- **Signature**: `def get_access_conditions2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AccessConditionV2DtoAccessConditionListDto`
- **Returns (raw)**: `ApiResult[AccessConditionV2DtoAccessConditionListDto, GetAccessConditions2ErrorBody]`
- **Error**: `GetAccessConditions2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionV2DtoAccessConditionListDto` | `aembit/models/access_condition_v2_dto_access_condition_list_dto.py` |
| `GetAccessConditions2ErrorBody` | `aembit/errors/get_access_conditions2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_v2.patch_access_condition2

- **Route**: `PATCH /api/v2/access-conditions/{id}`
- **Signature**: `def patch_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2AccessConditionsResponse`
- **Returns (raw)**: `ApiResult[ApiV2AccessConditionsResponse, PatchAccessCondition2ErrorBody]`
- **Error**: `PatchAccessCondition2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionPatchDto` | `aembit/models/access_condition_patch_dto.py` |
| `AccessConditionPatchDtoDict` | `aembit/models/access_condition_patch_dto.py` |
| `ApiV2AccessConditionsResponse` | `aembit/models/unions/api_v2_access_conditions_response.py` |
| `PatchAccessCondition2ErrorBody` | `aembit/errors/patch_access_condition2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_v2.post_access_condition2

- **Route**: `POST /api/v2/access-conditions`
- **Signature**: `def post_access_condition2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2AccessConditionsResponse`
- **Returns (raw)**: `ApiResult[ApiV2AccessConditionsResponse, PostAccessCondition2ErrorBody]`
- **Error**: `PostAccessCondition2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2AccessConditionsRequest` | `aembit/models/unions/api_v2_access_conditions_request.py` |
| `ApiV2AccessConditionsRequestDict` | `aembit/models/unions/api_v2_access_conditions_request.py` |
| `ApiV2AccessConditionsResponse` | `aembit/models/unions/api_v2_access_conditions_response.py` |
| `PostAccessCondition2ErrorBody` | `aembit/errors/post_access_condition2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_v2.put_access_condition2

- **Route**: `PUT /api/v2/access-conditions`
- **Signature**: `def put_access_condition2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2AccessConditionsResponse`
- **Returns (raw)**: `ApiResult[ApiV2AccessConditionsResponse, PutAccessCondition2ErrorBody]`
- **Error**: `PutAccessCondition2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2AccessConditionsRequest` | `aembit/models/unions/api_v2_access_conditions_request.py` |
| `ApiV2AccessConditionsRequestDict` | `aembit/models/unions/api_v2_access_conditions_request.py` |
| `ApiV2AccessConditionsResponse` | `aembit/models/unions/api_v2_access_conditions_response.py` |
| `PutAccessCondition2ErrorBody` | `aembit/errors/put_access_condition2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

