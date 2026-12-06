<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrustProviderSecret — operations

Accessor: `client.trust_provider_secret` · Source: `aembit/apis/trust_provider_secret.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trust_provider_secret.delete_trust_provider_secret

- **Route**: `DELETE /api/v1/trust-providers/{tpId}/secrets/{secretId}`
- **Signature**: `def delete_trust_provider_secret(tp_id: UUID, secret_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tp_id`, `secret_id`
- **Params**: `tp_id` — path `tpId` · `secret_id` — path `secretId` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTrustProviderSecretErrorBody]`
- **Error**: `DeleteTrustProviderSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTrustProviderSecretErrorBody` | `aembit/errors/delete_trust_provider_secret_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider_secret.get_trust_provider_secret

- **Route**: `GET /api/v1/trust-providers/{tpId}/secrets/{secretId}`
- **Signature**: `def get_trust_provider_secret(tp_id: UUID, secret_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tp_id`, `secret_id`
- **Params**: `tp_id` — path `tpId` · `secret_id` — path `secretId` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `TrustProviderDto`
- **Returns (raw)**: `ApiResult[TrustProviderDto, GetTrustProviderSecretErrorBody]`
- **Error**: `GetTrustProviderSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderDto` | `aembit/models/trust_provider_dto.py` |
| `GetTrustProviderSecretErrorBody` | `aembit/errors/get_trust_provider_secret_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider_secret.get_trust_providers_secrets

- **Route**: `GET /api/v1/trust-providers/{tpId}/secrets`
- **Signature**: `def get_trust_providers_secrets(tp_id: UUID, *, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tp_id`
- **Params**: `tp_id` — path `tpId` · `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `TrustProviderSecretDtoListDto`
- **Returns (raw)**: `ApiResult[TrustProviderSecretDtoListDto, GetTrustProvidersSecretsErrorBody]`
- **Error**: `GetTrustProvidersSecretsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderSecretDtoListDto` | `aembit/models/trust_provider_secret_dto_list_dto.py` |
| `GetTrustProvidersSecretsErrorBody` | `aembit/errors/get_trust_providers_secrets_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.trust_provider_secret.post_trust_provider_secret

- **Route**: `POST /api/v1/trust-providers/{tpId}/secrets`
- **Signature**: `def post_trust_provider_secret(tp_id: UUID, *, x_aembit_resource_set: UUID | None = None, body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tp_id`
- **Params**: `tp_id` — path `tpId` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `TrustProviderSecretDto`
- **Returns (raw)**: `ApiResult[TrustProviderSecretDto, PostTrustProviderSecretErrorBody]`
- **Error**: `PostTrustProviderSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `TrustProviderSecretSlimDto` | `aembit/models/trust_provider_secret_slim_dto.py` |
| `TrustProviderSecretSlimDtoDict` | `aembit/models/trust_provider_secret_slim_dto.py` |
| `TrustProviderSecretDto` | `aembit/models/trust_provider_secret_dto.py` |
| `PostTrustProviderSecretErrorBody` | `aembit/errors/post_trust_provider_secret_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

