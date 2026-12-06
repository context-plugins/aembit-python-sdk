<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessConditionApi — operations

Accessor: `client.access_condition_api` · Source: `aembit/apis/access_condition_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_condition_api.delete_access_condition

- **Route**: `DELETE /api/v1/access-conditions/{id}`
- **Signature**: `def delete_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessConditionErrorBody]`
- **Error**: `DeleteAccessConditionErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessConditionErrorBody` | `aembit/errors/delete_access_condition_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_api.get_access_condition

- **Route**: `GET /api/v1/access-conditions/{id}`
- **Signature**: `def get_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AccessConditionDto`
- **Returns (raw)**: `ApiResult[AccessConditionDto, GetAccessConditionErrorBody]`
- **Error**: `GetAccessConditionErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionDto` | `aembit/models/access_condition_dto.py` |
| `GetAccessConditionErrorBody` | `aembit/errors/get_access_condition_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_api.get_access_conditions

- **Route**: `GET /api/v1/access-conditions`
- **Signature**: `def get_access_conditions(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AccessConditionDtoAccessConditionListDto`
- **Returns (raw)**: `ApiResult[AccessConditionDtoAccessConditionListDto, GetAccessConditionsErrorBody]`
- **Error**: `GetAccessConditionsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionDtoAccessConditionListDto` | `aembit/models/access_condition_dto_access_condition_list_dto.py` |
| `GetAccessConditionsErrorBody` | `aembit/errors/get_access_conditions_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_api.patch_access_condition

- **Route**: `PATCH /api/v1/access-conditions/{id}`
- **Signature**: `def patch_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `AccessConditionDto`
- **Returns (raw)**: `ApiResult[AccessConditionDto, PatchAccessConditionErrorBody]`
- **Error**: `PatchAccessConditionErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionPatchDto` | `aembit/models/access_condition_patch_dto.py` |
| `AccessConditionPatchDtoDict` | `aembit/models/access_condition_patch_dto.py` |
| `AccessConditionDto` | `aembit/models/access_condition_dto.py` |
| `PatchAccessConditionErrorBody` | `aembit/errors/patch_access_condition_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_api.post_access_condition

- **Route**: `POST /api/v1/access-conditions`
- **Signature**: `def post_access_condition(*, x_aembit_resource_set: UUID | None = None, body: AccessConditionDto | AccessConditionDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `AccessConditionDto`
- **Returns (raw)**: `ApiResult[AccessConditionDto, PostAccessConditionErrorBody]`
- **Error**: `PostAccessConditionErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionDto` | `aembit/models/access_condition_dto.py` |
| `AccessConditionDtoDict` | `aembit/models/access_condition_dto.py` |
| `PostAccessConditionErrorBody` | `aembit/errors/post_access_condition_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_condition_api.put_access_condition

- **Route**: `PUT /api/v1/access-conditions`
- **Signature**: `def put_access_condition(*, x_aembit_resource_set: UUID | None = None, body: AccessConditionDto | AccessConditionDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `AccessConditionDto`
- **Returns (raw)**: `ApiResult[AccessConditionDto, PutAccessConditionErrorBody]`
- **Error**: `PutAccessConditionErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AccessConditionDto` | `aembit/models/access_condition_dto.py` |
| `AccessConditionDtoDict` | `aembit/models/access_condition_dto.py` |
| `PutAccessConditionErrorBody` | `aembit/errors/put_access_condition_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

