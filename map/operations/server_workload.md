<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServerWorkload — operations

Accessor: `client.server_workload` · Source: `aembit/apis/server_workload.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.server_workload.delete_server_workload

- **Route**: `DELETE /api/v1/server-workloads/{id}`
- **Signature**: `def delete_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServerWorkloadErrorBody]`
- **Error**: `DeleteServerWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteServerWorkloadErrorBody` | `aembit/errors/delete_server_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.server_workload.get_server_workload

- **Route**: `GET /api/v1/server-workloads/{id}`
- **Signature**: `def get_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ServerWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ServerWorkloadExternalDto, GetServerWorkloadErrorBody]`
- **Error**: `GetServerWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ServerWorkloadExternalDto` | `aembit/models/server_workload_external_dto.py` |
| `GetServerWorkloadErrorBody` | `aembit/errors/get_server_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.server_workload.get_server_workloads

- **Route**: `GET /api/v1/server-workloads`
- **Signature**: `def get_server_workloads(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ServerWorkloadListDto`
- **Returns (raw)**: `ApiResult[ServerWorkloadListDto, GetServerWorkloadsErrorBody]`
- **Error**: `GetServerWorkloadsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ServerWorkloadListDto` | `aembit/models/server_workload_list_dto.py` |
| `GetServerWorkloadsErrorBody` | `aembit/errors/get_server_workloads_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.server_workload.patch_server_workload

- **Route**: `PATCH /api/v1/server-workloads/{id}`
- **Signature**: `def patch_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: EntityPatchDto | EntityPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ServerWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ServerWorkloadExternalDto, PatchServerWorkloadErrorBody]`
- **Error**: `PatchServerWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `EntityPatchDto` | `aembit/models/entity_patch_dto.py` |
| `EntityPatchDtoDict` | `aembit/models/entity_patch_dto.py` |
| `ServerWorkloadExternalDto` | `aembit/models/server_workload_external_dto.py` |
| `PatchServerWorkloadErrorBody` | `aembit/errors/patch_server_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.server_workload.post_server_workload

- **Route**: `POST /api/v1/server-workloads`
- **Signature**: `def post_server_workload(*, x_aembit_resource_set: UUID | None = None, body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ServerWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ServerWorkloadExternalDto, PostServerWorkloadErrorBody]`
- **Error**: `PostServerWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ServerWorkloadExternalDto` | `aembit/models/server_workload_external_dto.py` |
| `ServerWorkloadExternalDtoDict` | `aembit/models/server_workload_external_dto.py` |
| `PostServerWorkloadErrorBody` | `aembit/errors/post_server_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.server_workload.put_server_workload

- **Route**: `PUT /api/v1/server-workloads`
- **Signature**: `def put_server_workload(*, x_aembit_resource_set: UUID | None = None, body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ServerWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ServerWorkloadExternalDto, PutServerWorkloadErrorBody]`
- **Error**: `PutServerWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ServerWorkloadExternalDto` | `aembit/models/server_workload_external_dto.py` |
| `ServerWorkloadExternalDtoDict` | `aembit/models/server_workload_external_dto.py` |
| `PutServerWorkloadErrorBody` | `aembit/errors/put_server_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

