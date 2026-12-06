<!-- Generated file — do not edit; regenerated with the SDK. -->

# CredentialProviderIntegration — operations

Accessor: `client.credential_provider_integration` · Source: `aembit/apis/credential_provider_integration.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.credential_provider_integration.delete_credential_provider_integration

- **Route**: `DELETE /api/v1/credential-integrations/{id}`
- **Signature**: `def delete_credential_provider_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCredentialProviderIntegrationErrorBody]`
- **Error**: `DeleteCredentialProviderIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCredentialProviderIntegrationErrorBody` | `aembit/errors/delete_credential_provider_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_integration.get_credential_provider_integration

- **Route**: `GET /api/v1/credential-integrations/{id}`
- **Signature**: `def get_credential_provider_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ApiV1CredentialIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV1CredentialIntegrationsResponse, GetCredentialProviderIntegrationErrorBody]`
- **Error**: `GetCredentialProviderIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1CredentialIntegrationsResponse` | `aembit/models/unions/api_v1_credential_integrations_response.py` |
| `GetCredentialProviderIntegrationErrorBody` | `aembit/errors/get_credential_provider_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_integration.get_credential_provider_integration_list

- **Route**: `GET /api/v1/credential-integrations/list/{type}`
- **Signature**: `def get_credential_provider_integration_list(type_: CredentialProviderIntegrationTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `type_`
- **Params**: `type_` — path `type`
- **Returns (parsed)**: `list[GuidStringKeyValuePairDto]`
- **Returns (raw)**: `ApiResult[list[GuidStringKeyValuePairDto], GetCredentialProviderIntegrationListErrorBody]`
- **Error**: `GetCredentialProviderIntegrationListErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderIntegrationTypeOrStr` | `aembit/models/enums/credential_provider_integration_type.py` |
| `GuidStringKeyValuePairDto` | `aembit/models/guid_string_key_value_pair_dto.py` |
| `GetCredentialProviderIntegrationListErrorBody` | `aembit/errors/get_credential_provider_integration_list_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_integration.get_credential_provider_integrations

- **Route**: `GET /api/v1/credential-integrations`
- **Signature**: `def get_credential_provider_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `ListCredentialProviderIntegrationDtoListDto`
- **Returns (raw)**: `ApiResult[ListCredentialProviderIntegrationDtoListDto, GetCredentialProviderIntegrationsErrorBody]`
- **Error**: `GetCredentialProviderIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ListCredentialProviderIntegrationDtoListDto` | `aembit/models/list_credential_provider_integration_dto_list_dto.py` |
| `GetCredentialProviderIntegrationsErrorBody` | `aembit/errors/get_credential_provider_integrations_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_integration.patch_credential_provider_integration

- **Route**: `PATCH /api/v1/credential-integrations/{id}`
- **Signature**: `def patch_credential_provider_integration(id_: UUID, *, body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ApiV1CredentialIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV1CredentialIntegrationsResponse, PatchCredentialProviderIntegrationErrorBody]`
- **Error**: `PatchCredentialProviderIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderIntegrationPatchDto` | `aembit/models/credential_provider_integration_patch_dto.py` |
| `CredentialProviderIntegrationPatchDtoDict` | `aembit/models/credential_provider_integration_patch_dto.py` |
| `ApiV1CredentialIntegrationsResponse` | `aembit/models/unions/api_v1_credential_integrations_response.py` |
| `PatchCredentialProviderIntegrationErrorBody` | `aembit/errors/patch_credential_provider_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_integration.post_credential_provider_integration

- **Route**: `POST /api/v1/credential-integrations`
- **Signature**: `def post_credential_provider_integration(*, body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1CredentialIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV1CredentialIntegrationsResponse, PostCredentialProviderIntegrationErrorBody]`
- **Error**: `PostCredentialProviderIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1CredentialIntegrationsRequest` | `aembit/models/unions/api_v1_credential_integrations_request.py` |
| `ApiV1CredentialIntegrationsRequestDict` | `aembit/models/unions/api_v1_credential_integrations_request.py` |
| `ApiV1CredentialIntegrationsResponse` | `aembit/models/unions/api_v1_credential_integrations_response.py` |
| `PostCredentialProviderIntegrationErrorBody` | `aembit/errors/post_credential_provider_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_integration.put_credential_provider_integration

- **Route**: `PUT /api/v1/credential-integrations`
- **Signature**: `def put_credential_provider_integration(*, body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1CredentialIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ApiV1CredentialIntegrationsResponse, PutCredentialProviderIntegrationErrorBody]`
- **Error**: `PutCredentialProviderIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1CredentialIntegrationsRequest` | `aembit/models/unions/api_v1_credential_integrations_request.py` |
| `ApiV1CredentialIntegrationsRequestDict` | `aembit/models/unions/api_v1_credential_integrations_request.py` |
| `ApiV1CredentialIntegrationsResponse` | `aembit/models/unions/api_v1_credential_integrations_response.py` |
| `PutCredentialProviderIntegrationErrorBody` | `aembit/errors/put_credential_provider_integration_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

