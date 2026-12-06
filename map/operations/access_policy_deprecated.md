<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessPolicyDeprecated — operations

Accessor: `client.access_policy_deprecated` · Source: `aembit/apis/access_policy_deprecated.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_policy_deprecated.delete_access_policy

- **Route**: `DELETE /api/v1/access-policies/{id}`
- **Signature**: `def delete_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessPolicyErrorBody]`
- **Error**: `DeleteAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessPolicyErrorBody` | `aembit/errors/delete_access_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.get_access_policies

- **Route**: `GET /api/v1/access-policies`
- **Signature**: `def get_access_policies(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `PolicyListDto`
- **Returns (raw)**: `ApiResult[PolicyListDto, GetAccessPoliciesErrorBody]`
- **Error**: `GetAccessPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyListDto` | `aembit/models/policy_list_dto.py` |
| `GetAccessPoliciesErrorBody` | `aembit/errors/get_access_policies_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.get_access_policy

- **Route**: `GET /api/v1/access-policies/{id}`
- **Signature**: `def get_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `PolicyExternalDto`
- **Returns (raw)**: `ApiResult[PolicyExternalDto, GetAccessPolicyErrorBody]`
- **Error**: `GetAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyExternalDto` | `aembit/models/policy_external_dto.py` |
| `GetAccessPolicyErrorBody` | `aembit/errors/get_access_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.get_access_policy_by_workloads

- **Route**: `GET /api/v1/access-policies/getByWorkloadIds/{clientWorkloadId}/{serverWorkloadId}`
- **Signature**: `def get_access_policy_by_workloads(client_workload_id: UUID, server_workload_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_workload_id`, `server_workload_id`
- **Params**: `client_workload_id` — path `clientWorkloadId` · `server_workload_id` — path `serverWorkloadId` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `PolicyExternalDto`
- **Returns (raw)**: `ApiResult[PolicyExternalDto, GetAccessPolicyByWorkloadsErrorBody]`
- **Error**: `GetAccessPolicyByWorkloadsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyExternalDto` | `aembit/models/policy_external_dto.py` |
| `GetAccessPolicyByWorkloadsErrorBody` | `aembit/errors/get_access_policy_by_workloads_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.patch_access_policy

- **Route**: `PATCH /api/v1/access-policies/{id}`
- **Signature**: `def patch_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: PolicyPatchDto | PolicyPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `PolicyDto`
- **Returns (raw)**: `ApiResult[PolicyDto, PatchAccessPolicyErrorBody]`
- **Error**: `PatchAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyPatchDto` | `aembit/models/policy_patch_dto.py` |
| `PolicyPatchDtoDict` | `aembit/models/policy_patch_dto.py` |
| `PolicyDto` | `aembit/models/policy_dto.py` |
| `PatchAccessPolicyErrorBody` | `aembit/errors/patch_access_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.post_access_policy

- **Route**: `POST /api/v1/access-policies`
- **Signature**: `def post_access_policy(*, x_aembit_resource_set: UUID | None = None, body: PolicyDto | PolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `PolicyDto`
- **Returns (raw)**: `ApiResult[PolicyDto, PostAccessPolicyErrorBody]`
- **Error**: `PostAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyDto` | `aembit/models/policy_dto.py` |
| `PolicyDtoDict` | `aembit/models/policy_dto.py` |
| `PostAccessPolicyErrorBody` | `aembit/errors/post_access_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.post_access_policy_note

- **Route**: `POST /api/v1/access-policies/{id}/notes`
- **Signature**: `def post_access_policy_note(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: PolicyNoteDto | PolicyNoteDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostAccessPolicyNoteErrorBody]`
- **Error**: `PostAccessPolicyNoteErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyNoteDto` | `aembit/models/policy_note_dto.py` |
| `PolicyNoteDtoDict` | `aembit/models/policy_note_dto.py` |
| `PostAccessPolicyNoteErrorBody` | `aembit/errors/post_access_policy_note_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_deprecated.put_access_policy

- **Route**: `PUT /api/v1/access-policies`
- **Signature**: `def put_access_policy(*, x_aembit_resource_set: UUID | None = None, body: PolicyDto | PolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `PolicyDto`
- **Returns (raw)**: `ApiResult[PolicyDto, PutAccessPolicyErrorBody]`
- **Error**: `PutAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyDto` | `aembit/models/policy_dto.py` |
| `PolicyDtoDict` | `aembit/models/policy_dto.py` |
| `PutAccessPolicyErrorBody` | `aembit/errors/put_access_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

