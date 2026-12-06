<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientWorkload — operations

Accessor: `client.client_workload` · Source: `aembit/apis/client_workload.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.client_workload.delete_client_workload

- **Route**: `DELETE /api/v1/client-workloads/{id}`
- **Signature**: `def delete_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteClientWorkloadErrorBody]`
- **Error**: `DeleteClientWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteClientWorkloadErrorBody` | `aembit/errors/delete_client_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.client_workload.get_client_identifiers

- **Route**: `GET /api/v1/client-workloads/identifiers`
- **Signature**: `def get_client_identifiers(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ClientIdentifierExternalDto]`
- **Returns (raw)**: `ApiResult[list[ClientIdentifierExternalDto], GetClientIdentifiersErrorBody]`
- **Error**: `GetClientIdentifiersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ClientIdentifierExternalDto` | `aembit/models/client_identifier_external_dto.py` |
| `GetClientIdentifiersErrorBody` | `aembit/errors/get_client_identifiers_error.py` |

### client.client_workload.get_client_workload

- **Route**: `GET /api/v1/client-workloads/{id}`
- **Signature**: `def get_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ClientWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ClientWorkloadExternalDto, GetClientWorkloadErrorBody]`
- **Error**: `GetClientWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ClientWorkloadExternalDto` | `aembit/models/client_workload_external_dto.py` |
| `GetClientWorkloadErrorBody` | `aembit/errors/get_client_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.client_workload.get_client_workloads

- **Route**: `GET /api/v1/client-workloads`
- **Signature**: `def get_client_workloads(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ClientWorkloadListDto`
- **Returns (raw)**: `ApiResult[ClientWorkloadListDto, GetClientWorkloadsErrorBody]`
- **Error**: `GetClientWorkloadsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ClientWorkloadListDto` | `aembit/models/client_workload_list_dto.py` |
| `GetClientWorkloadsErrorBody` | `aembit/errors/get_client_workloads_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.client_workload.patch_client_workload

- **Route**: `PATCH /api/v1/client-workloads/{id}`
- **Signature**: `def patch_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ClientWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ClientWorkloadExternalDto, PatchClientWorkloadErrorBody]`
- **Error**: `PatchClientWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ClientWorkloadPatchDto` | `aembit/models/client_workload_patch_dto.py` |
| `ClientWorkloadPatchDtoDict` | `aembit/models/client_workload_patch_dto.py` |
| `ClientWorkloadExternalDto` | `aembit/models/client_workload_external_dto.py` |
| `PatchClientWorkloadErrorBody` | `aembit/errors/patch_client_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.client_workload.post_client_workload

- **Route**: `POST /api/v1/client-workloads`
- **Signature**: `def post_client_workload(*, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ClientWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ClientWorkloadExternalDto, PostClientWorkloadErrorBody]`
- **Error**: `PostClientWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ClientWorkloadExternalDto` | `aembit/models/client_workload_external_dto.py` |
| `ClientWorkloadExternalDtoDict` | `aembit/models/client_workload_external_dto.py` |
| `PostClientWorkloadErrorBody` | `aembit/errors/post_client_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.client_workload.put_client_workload

- **Route**: `PUT /api/v1/client-workloads`
- **Signature**: `def put_client_workload(*, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ClientWorkloadExternalDto`
- **Returns (raw)**: `ApiResult[ClientWorkloadExternalDto, PutClientWorkloadErrorBody]`
- **Error**: `PutClientWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ClientWorkloadExternalDto` | `aembit/models/client_workload_external_dto.py` |
| `ClientWorkloadExternalDtoDict` | `aembit/models/client_workload_external_dto.py` |
| `PutClientWorkloadErrorBody` | `aembit/errors/put_client_workload_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

