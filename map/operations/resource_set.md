<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourceSet — operations

Accessor: `client.resource_set` · Source: `aembit/apis/resource_set.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_set.delete_resource_set_integration

- **Route**: `DELETE /api/v1/resource-sets/{id}`
- **Signature**: `def delete_resource_set_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourceSetIntegrationErrorBody]`
- **Error**: `DeleteResourceSetIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourceSetIntegrationErrorBody` | `aembit/errors/delete_resource_set_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.resource_set.get_resource_set

- **Route**: `GET /api/v1/resource-sets/{id}`
- **Signature**: `def get_resource_set(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ResourceSetDto`
- **Returns (raw)**: `ApiResult[ResourceSetDto, GetResourceSetErrorBody]`
- **Error**: `GetResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceSetDto` | `aembit/models/resource_set_dto.py` |
| `GetResourceSetErrorBody` | `aembit/errors/get_resource_set_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.resource_set.get_resource_sets

- **Route**: `GET /api/v1/resource-sets`
- **Signature**: `def get_resource_sets(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `ResourceSetDtoListDto`
- **Returns (raw)**: `ApiResult[ResourceSetDtoListDto, GetResourceSetsErrorBody]`
- **Error**: `GetResourceSetsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceSetDtoListDto` | `aembit/models/resource_set_dto_list_dto.py` |
| `GetResourceSetsErrorBody` | `aembit/errors/get_resource_sets_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.resource_set.patch_resource_set

- **Route**: `PATCH /api/v1/resource-sets/{id}`
- **Signature**: `def patch_resource_set(id_: UUID, *, body: ResourceSetPatchDto | ResourceSetPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ResourceSetDto`
- **Returns (raw)**: `ApiResult[ResourceSetDto, PatchResourceSetErrorBody]`
- **Error**: `PatchResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceSetPatchDto` | `aembit/models/resource_set_patch_dto.py` |
| `ResourceSetPatchDtoDict` | `aembit/models/resource_set_patch_dto.py` |
| `ResourceSetDto` | `aembit/models/resource_set_dto.py` |
| `PatchResourceSetErrorBody` | `aembit/errors/patch_resource_set_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.resource_set.post_resource_set

- **Route**: `POST /api/v1/resource-sets`
- **Signature**: `def post_resource_set(*, body: ResourceSetDto | ResourceSetDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResourceSetDto`
- **Returns (raw)**: `ApiResult[ResourceSetDto, PostResourceSetErrorBody]`
- **Error**: `PostResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceSetDto` | `aembit/models/resource_set_dto.py` |
| `ResourceSetDtoDict` | `aembit/models/resource_set_dto.py` |
| `PostResourceSetErrorBody` | `aembit/errors/post_resource_set_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.resource_set.put_resource_set

- **Route**: `PUT /api/v1/resource-sets`
- **Signature**: `def put_resource_set(*, body: ResourceSetDto | ResourceSetDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResourceSetDto`
- **Returns (raw)**: `ApiResult[ResourceSetDto, PutResourceSetErrorBody]`
- **Error**: `PutResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceSetDto` | `aembit/models/resource_set_dto.py` |
| `ResourceSetDtoDict` | `aembit/models/resource_set_dto.py` |
| `PutResourceSetErrorBody` | `aembit/errors/put_resource_set_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

