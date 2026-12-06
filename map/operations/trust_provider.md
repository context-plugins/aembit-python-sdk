<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrustProvider — operations

Accessor: `client.trust_provider` · Source: `aembit/apis/trust_provider.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trust_provider.delete_trust_provider

- **Route**: `DELETE /api/v1/trust-providers/{id}`
- **Signature**: `def delete_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTrustProviderErrorBody]`
- **Error**: `DeleteTrustProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTrustProviderErrorBody` | `aembit/errors/delete_trust_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider.get_trust_provider

- **Route**: `GET /api/v1/trust-providers/{id}`
- **Signature**: `def get_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `TrustProviderDto`
- **Returns (raw)**: `ApiResult[TrustProviderDto, GetTrustProviderErrorBody]`
- **Error**: `GetTrustProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderDto` | `aembit/models/trust_provider_dto.py` |
| `GetTrustProviderErrorBody` | `aembit/errors/get_trust_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider.get_trust_providers

- **Route**: `GET /api/v1/trust-providers`
- **Signature**: `def get_trust_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", active: bool | None = None, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `active` — query · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `TrustProviderListDto`
- **Returns (raw)**: `ApiResult[TrustProviderListDto, GetTrustProvidersErrorBody]`
- **Error**: `GetTrustProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderListDto` | `aembit/models/trust_provider_list_dto.py` |
| `GetTrustProvidersErrorBody` | `aembit/errors/get_trust_providers_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider.patch_trust_provider

- **Route**: `PATCH /api/v1/trust-providers/{id}`
- **Signature**: `def patch_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `TrustProviderDto`
- **Returns (raw)**: `ApiResult[TrustProviderDto, PatchTrustProviderErrorBody]`
- **Error**: `PatchTrustProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderPatchDto` | `aembit/models/trust_provider_patch_dto.py` |
| `TrustProviderPatchDtoDict` | `aembit/models/trust_provider_patch_dto.py` |
| `TrustProviderDto` | `aembit/models/trust_provider_dto.py` |
| `PatchTrustProviderErrorBody` | `aembit/errors/patch_trust_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider.post_trust_provider

- **Route**: `POST /api/v1/trust-providers`
- **Signature**: `def post_trust_provider(*, x_aembit_resource_set: UUID | None = None, body: TrustProviderDto | TrustProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `TrustProviderDto`
- **Returns (raw)**: `ApiResult[TrustProviderDto, PostTrustProviderErrorBody]`
- **Error**: `PostTrustProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderDto` | `aembit/models/trust_provider_dto.py` |
| `TrustProviderDtoDict` | `aembit/models/trust_provider_dto.py` |
| `PostTrustProviderErrorBody` | `aembit/errors/post_trust_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider.put_trust_provider

- **Route**: `PUT /api/v1/trust-providers`
- **Signature**: `def put_trust_provider(*, x_aembit_resource_set: UUID | None = None, body: TrustProviderDto | TrustProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `TrustProviderDto`
- **Returns (raw)**: `ApiResult[TrustProviderDto, PutTrustProviderErrorBody]`
- **Error**: `PutTrustProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderDto` | `aembit/models/trust_provider_dto.py` |
| `TrustProviderDtoDict` | `aembit/models/trust_provider_dto.py` |
| `PutTrustProviderErrorBody` | `aembit/errors/put_trust_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

