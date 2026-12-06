<!-- Generated file — do not edit; regenerated with the SDK. -->

# IntegrationV2 — operations

Accessor: `client.integration_v2` · Source: `aembit/apis/integration_v2.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integration_v2.delete_integration2

- **Route**: `DELETE /api/v2/integrations/{id}`
- **Signature**: `def delete_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIntegration2ErrorBody]`
- **Error**: `DeleteIntegration2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegration2ErrorBody` | `aembit/errors/delete_integration2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_v2.get_integration2

- **Route**: `GET /api/v2/integrations/{id}`
- **Signature**: `def get_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ApiV2IntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV2IntegrationsResponse, GetIntegration2ErrorBody]`
- **Error**: `GetIntegration2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2IntegrationsResponse` | `aembit/models/unions/api_v2_integrations_response.py` |
| `GetIntegration2ErrorBody` | `aembit/errors/get_integration2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_v2.get_integrations2

- **Route**: `GET /api/v2/integrations`
- **Signature**: `def get_integrations2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `IntegrationV2DtoIntegrationListDto`
- **Returns (raw)**: `ApiResult[IntegrationV2DtoIntegrationListDto, GetIntegrations2ErrorBody]`
- **Error**: `GetIntegrations2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationV2DtoIntegrationListDto` | `aembit/models/integration_v2_dto_integration_list_dto.py` |
| `GetIntegrations2ErrorBody` | `aembit/errors/get_integrations2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_v2.patch_integration2

- **Route**: `PATCH /api/v2/integrations/{id}`
- **Signature**: `def patch_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2IntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV2IntegrationsResponse, PatchIntegration2ErrorBody]`
- **Error**: `PatchIntegration2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationPatchDto` | `aembit/models/integration_patch_dto.py` |
| `IntegrationPatchDtoDict` | `aembit/models/integration_patch_dto.py` |
| `ApiV2IntegrationsResponse` | `aembit/models/unions/api_v2_integrations_response.py` |
| `PatchIntegration2ErrorBody` | `aembit/errors/patch_integration2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_v2.post_integration2

- **Route**: `POST /api/v2/integrations`
- **Signature**: `def post_integration2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2IntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV2IntegrationsResponse, PostIntegration2ErrorBody]`
- **Error**: `PostIntegration2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2IntegrationsRequest` | `aembit/models/unions/api_v2_integrations_request.py` |
| `ApiV2IntegrationsRequestDict` | `aembit/models/unions/api_v2_integrations_request.py` |
| `ApiV2IntegrationsResponse` | `aembit/models/unions/api_v2_integrations_response.py` |
| `PostIntegration2ErrorBody` | `aembit/errors/post_integration2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.integration_v2.put_integration2

- **Route**: `PUT /api/v2/integrations`
- **Signature**: `def put_integration2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2IntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV2IntegrationsResponse, PutIntegration2ErrorBody]`
- **Error**: `PutIntegration2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2IntegrationsRequest` | `aembit/models/unions/api_v2_integrations_request.py` |
| `ApiV2IntegrationsRequestDict` | `aembit/models/unions/api_v2_integrations_request.py` |
| `ApiV2IntegrationsResponse` | `aembit/models/unions/api_v2_integrations_response.py` |
| `PutIntegration2ErrorBody` | `aembit/errors/put_integration2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

