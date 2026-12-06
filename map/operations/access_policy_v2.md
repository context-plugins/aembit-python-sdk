<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessPolicyV2 — operations

Accessor: `client.access_policy_v2` · Source: `aembit/apis/access_policy_v2.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_policy_v2.delete_access_policy_v2

- **Route**: `DELETE /api/v2/access-policies/{id}`
- **Signature**: `def delete_access_policy_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessPolicyV2ErrorBody]`
- **Error**: `DeleteAccessPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessPolicyV2ErrorBody` | `aembit/errors/delete_access_policy_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.get_access_policies_v2

- **Route**: `GET /api/v2/access-policies`
- **Signature**: `def get_access_policies_v2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "ModifiedAt desc", group_by: str | None = "", query: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `query` — query
- **Returns (parsed)**: `GetPolicyDtoListDto`
- **Returns (raw)**: `ApiResult[GetPolicyDtoListDto, GetAccessPoliciesV2ErrorBody]`
- **Error**: `GetAccessPoliciesV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyDtoListDto` | `aembit/models/get_policy_dto_list_dto.py` |
| `GetAccessPoliciesV2ErrorBody` | `aembit/errors/get_access_policies_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.get_access_policy_by_workloads_v2

- **Route**: `GET /api/v2/access-policies/getByWorkloadIds/{clientWorkloadId}/{serverWorkloadId}`
- **Signature**: `def get_access_policy_by_workloads_v2(client_workload_id: UUID, server_workload_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_workload_id`, `server_workload_id`
- **Params**: `client_workload_id` — path `clientWorkloadId` · `server_workload_id` — path `serverWorkloadId`
- **Returns (parsed)**: `GetPolicyDto`
- **Returns (raw)**: `ApiResult[GetPolicyDto, GetAccessPolicyByWorkloadsV2ErrorBody]`
- **Error**: `GetAccessPolicyByWorkloadsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyDto` | `aembit/models/get_policy_dto.py` |
| `GetAccessPolicyByWorkloadsV2ErrorBody` | `aembit/errors/get_access_policy_by_workloads_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.get_access_policy_credential_mappings_v2

- **Route**: `GET /api/v2/access-policies/{id}/credential-mappings`
- **Signature**: `def get_access_policy_credential_mappings_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `PolicyNoteDtoListDto`
- **Returns (raw)**: `ApiResult[PolicyNoteDtoListDto, GetAccessPolicyCredentialMappingsV2ErrorBody]`
- **Error**: `GetAccessPolicyCredentialMappingsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyNoteDtoListDto` | `aembit/models/policy_note_dto_list_dto.py` |
| `GetAccessPolicyCredentialMappingsV2ErrorBody` | `aembit/errors/get_access_policy_credential_mappings_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.get_access_policy_notes_v2

- **Route**: `GET /api/v2/access-policies/{id}/notes`
- **Signature**: `def get_access_policy_notes_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `PolicyNoteDtoListDto`
- **Returns (raw)**: `ApiResult[PolicyNoteDtoListDto, GetAccessPolicyNotesV2ErrorBody]`
- **Error**: `GetAccessPolicyNotesV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyNoteDtoListDto` | `aembit/models/policy_note_dto_list_dto.py` |
| `GetAccessPolicyNotesV2ErrorBody` | `aembit/errors/get_access_policy_notes_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.get_access_policy_v2

- **Route**: `GET /api/v2/access-policies/{id}`
- **Signature**: `def get_access_policy_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetPolicyDto`
- **Returns (raw)**: `ApiResult[GetPolicyDto, GetAccessPolicyV2ErrorBody]`
- **Error**: `GetAccessPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyDto` | `aembit/models/get_policy_dto.py` |
| `GetAccessPolicyV2ErrorBody` | `aembit/errors/get_access_policy_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.patch_access_policy_v2

- **Route**: `PATCH /api/v2/access-policies/{id}`
- **Signature**: `def patch_access_policy_v2(id_: UUID, *, body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyDto`
- **Returns (raw)**: `ApiResult[CreatePolicyDto, PatchAccessPolicyV2ErrorBody]`
- **Error**: `PatchAccessPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PatchPolicyV2Dto` | `aembit/models/patch_policy_v2_dto.py` |
| `PatchPolicyV2DtoDict` | `aembit/models/patch_policy_v2_dto.py` |
| `CreatePolicyDto` | `aembit/models/create_policy_dto.py` |
| `PatchAccessPolicyV2ErrorBody` | `aembit/errors/patch_access_policy_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.post_access_policy_note_v2

- **Route**: `POST /api/v2/access-policies/{id}/notes`
- **Signature**: `def post_access_policy_note_v2(id_: UUID, *, body: PolicyNoteDto | PolicyNoteDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostAccessPolicyNoteV2ErrorBody]`
- **Error**: `PostAccessPolicyNoteV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyNoteDto` | `aembit/models/policy_note_dto.py` |
| `PolicyNoteDtoDict` | `aembit/models/policy_note_dto.py` |
| `PostAccessPolicyNoteV2ErrorBody` | `aembit/errors/post_access_policy_note_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.post_access_policy_v2

- **Route**: `POST /api/v2/access-policies`
- **Signature**: `def post_access_policy_v2(*, body: CreatePolicyDto | CreatePolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePolicyDto`
- **Returns (raw)**: `ApiResult[CreatePolicyDto, PostAccessPolicyV2ErrorBody]`
- **Error**: `PostAccessPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePolicyDto` | `aembit/models/create_policy_dto.py` |
| `CreatePolicyDtoDict` | `aembit/models/create_policy_dto.py` |
| `PostAccessPolicyV2ErrorBody` | `aembit/errors/post_access_policy_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_policy_v2.put_access_policy_v2

- **Route**: `PUT /api/v2/access-policies`
- **Signature**: `def put_access_policy_v2(*, body: CreatePolicyDto | CreatePolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePolicyDto`
- **Returns (raw)**: `ApiResult[CreatePolicyDto, PutAccessPolicyV2ErrorBody]`
- **Error**: `PutAccessPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePolicyDto` | `aembit/models/create_policy_dto.py` |
| `CreatePolicyDtoDict` | `aembit/models/create_policy_dto.py` |
| `PutAccessPolicyV2ErrorBody` | `aembit/errors/put_access_policy_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

