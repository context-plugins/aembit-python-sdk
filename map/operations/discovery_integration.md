<!-- Generated file — do not edit; regenerated with the SDK. -->

# DiscoveryIntegration — operations

Accessor: `client.discovery_integration` · Source: `aembit/apis/discovery_integration.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.discovery_integration.delete_discovery_integration

- **Route**: `DELETE /api/v1/discovery-integrations/{id}`
- **Signature**: `def delete_discovery_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDiscoveryIntegrationErrorBody]`
- **Error**: `DeleteDiscoveryIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDiscoveryIntegrationErrorBody` | `aembit/errors/delete_discovery_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.discovery_integration.get_discovery_integration

- **Route**: `GET /api/v1/discovery-integrations/{id}`
- **Signature**: `def get_discovery_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DiscoveryIntegrationDto`
- **Returns (raw)**: `ApiResult[DiscoveryIntegrationDto, GetDiscoveryIntegrationErrorBody]`
- **Error**: `GetDiscoveryIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DiscoveryIntegrationDto` | `aembit/models/discovery_integration_dto.py` |
| `GetDiscoveryIntegrationErrorBody` | `aembit/errors/get_discovery_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.discovery_integration.get_discovery_integrations

- **Route**: `GET /api/v1/discovery-integrations`
- **Signature**: `def get_discovery_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query
- **Returns (parsed)**: `DiscoveryIntegrationListDto`
- **Returns (raw)**: `ApiResult[DiscoveryIntegrationListDto, GetDiscoveryIntegrationsErrorBody]`
- **Error**: `GetDiscoveryIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DiscoveryIntegrationListDto` | `aembit/models/discovery_integration_list_dto.py` |
| `GetDiscoveryIntegrationsErrorBody` | `aembit/errors/get_discovery_integrations_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.discovery_integration.patch_discovery_integration

- **Route**: `PATCH /api/v1/discovery-integrations/{id}`
- **Signature**: `def patch_discovery_integration(id_: UUID, *, body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DiscoveryIntegrationDto`
- **Returns (raw)**: `ApiResult[DiscoveryIntegrationDto, PatchDiscoveryIntegrationErrorBody]`
- **Error**: `PatchDiscoveryIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DiscoveryIntegrationPatchDto` | `aembit/models/discovery_integration_patch_dto.py` |
| `DiscoveryIntegrationPatchDtoDict` | `aembit/models/discovery_integration_patch_dto.py` |
| `DiscoveryIntegrationDto` | `aembit/models/discovery_integration_dto.py` |
| `PatchDiscoveryIntegrationErrorBody` | `aembit/errors/patch_discovery_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.discovery_integration.post_discovery_integration

- **Route**: `POST /api/v1/discovery-integrations`
- **Signature**: `def post_discovery_integration(*, body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DiscoveryIntegrationDto`
- **Returns (raw)**: `ApiResult[DiscoveryIntegrationDto, PostDiscoveryIntegrationErrorBody]`
- **Error**: `PostDiscoveryIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DiscoveryIntegrationDto` | `aembit/models/discovery_integration_dto.py` |
| `DiscoveryIntegrationDtoDict` | `aembit/models/discovery_integration_dto.py` |
| `PostDiscoveryIntegrationErrorBody` | `aembit/errors/post_discovery_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.discovery_integration.put_discovery_integration

- **Route**: `PUT /api/v1/discovery-integrations`
- **Signature**: `def put_discovery_integration(*, body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DiscoveryIntegrationDto`
- **Returns (raw)**: `ApiResult[DiscoveryIntegrationDto, PutDiscoveryIntegrationErrorBody]`
- **Error**: `PutDiscoveryIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DiscoveryIntegrationDto` | `aembit/models/discovery_integration_dto.py` |
| `DiscoveryIntegrationDtoDict` | `aembit/models/discovery_integration_dto.py` |
| `PutDiscoveryIntegrationErrorBody` | `aembit/errors/put_discovery_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

