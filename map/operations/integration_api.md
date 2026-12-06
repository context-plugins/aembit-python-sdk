<!-- Generated file — do not edit; regenerated with the SDK. -->

# IntegrationApi — operations

Accessor: `client.integration_api` · Source: `aembit/apis/integration_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integration_api.delete_integration

- **Route**: `DELETE /api/v1/integrations/{id}`
- **Signature**: `def delete_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIntegrationErrorBody]`
- **Error**: `DeleteIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegrationErrorBody` | `aembit/errors/delete_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_api.get_integration

- **Route**: `GET /api/v1/integrations/{id}`
- **Signature**: `def get_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `IntegrationDto`
- **Returns (raw)**: `ApiResult[IntegrationDto, GetIntegrationErrorBody]`
- **Error**: `GetIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationDto` | `aembit/models/integration_dto.py` |
| `GetIntegrationErrorBody` | `aembit/errors/get_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_api.get_integrations

- **Route**: `GET /api/v1/integrations`
- **Signature**: `def get_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `IntegrationDtoIntegrationListDto`
- **Returns (raw)**: `ApiResult[IntegrationDtoIntegrationListDto, GetIntegrationsErrorBody]`
- **Error**: `GetIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationDtoIntegrationListDto` | `aembit/models/integration_dto_integration_list_dto.py` |
| `GetIntegrationsErrorBody` | `aembit/errors/get_integrations_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_api.patch_integration

- **Route**: `PATCH /api/v1/integrations/{id}`
- **Signature**: `def patch_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `IntegrationDto`
- **Returns (raw)**: `ApiResult[IntegrationDto, PatchIntegrationErrorBody]`
- **Error**: `PatchIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationPatchDto` | `aembit/models/integration_patch_dto.py` |
| `IntegrationPatchDtoDict` | `aembit/models/integration_patch_dto.py` |
| `IntegrationDto` | `aembit/models/integration_dto.py` |
| `PatchIntegrationErrorBody` | `aembit/errors/patch_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_api.post_integration

- **Route**: `POST /api/v1/integrations`
- **Signature**: `def post_integration(*, x_aembit_resource_set: UUID | None = None, body: IntegrationDto | IntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `IntegrationDto`
- **Returns (raw)**: `ApiResult[IntegrationDto, PostIntegrationErrorBody]`
- **Error**: `PostIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationDto` | `aembit/models/integration_dto.py` |
| `IntegrationDtoDict` | `aembit/models/integration_dto.py` |
| `PostIntegrationErrorBody` | `aembit/errors/post_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_api.put_integration

- **Route**: `PUT /api/v1/integrations`
- **Signature**: `def put_integration(*, x_aembit_resource_set: UUID | None = None, body: IntegrationDto | IntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `IntegrationDto`
- **Returns (raw)**: `ApiResult[IntegrationDto, PutIntegrationErrorBody]`
- **Error**: `PutIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationDto` | `aembit/models/integration_dto.py` |
| `IntegrationDtoDict` | `aembit/models/integration_dto.py` |
| `PutIntegrationErrorBody` | `aembit/errors/put_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

