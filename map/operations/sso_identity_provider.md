<!-- Generated file — do not edit; regenerated with the SDK. -->

# SsoIdentityProvider — operations

Accessor: `client.sso_identity_provider` · Source: `aembit/apis/sso_identity_provider.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sso_identity_provider.delete_identity_provider

- **Route**: `DELETE /api/v1/sso-idps/{id}`
- **Signature**: `def delete_identity_provider(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIdentityProviderErrorBody]`
- **Error**: `DeleteIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIdentityProviderErrorBody` | `aembit/errors/delete_identity_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.sso_identity_provider.get_identity_provider

- **Route**: `GET /api/v1/sso-idps/{id}`
- **Signature**: `def get_identity_provider(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ApiV1SsoIdpsResponse`
- **Returns (raw)**: `ApiResult[ApiV1SsoIdpsResponse, GetIdentityProviderErrorBody]`
- **Error**: `GetIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SsoIdpsResponse` | `aembit/models/unions/api_v1_sso_idps_response.py` |
| `GetIdentityProviderErrorBody` | `aembit/errors/get_identity_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.sso_identity_provider.get_identity_provider_verification

- **Route**: `GET /api/v1/sso-idps/{id}/verification`
- **Signature**: `def get_identity_provider_verification(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GenericResponseDto`
- **Returns (raw)**: `ApiResult[GenericResponseDto, GetIdentityProviderVerificationErrorBody]`
- **Error**: `GetIdentityProviderVerificationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |
| `GetIdentityProviderVerificationErrorBody` | `aembit/errors/get_identity_provider_verification_error.py` |

### client.sso_identity_provider.get_identity_providers

- **Route**: `GET /api/v1/sso-idps`
- **Signature**: `def get_identity_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `SsoIdentityProviderDtoListDto`
- **Returns (raw)**: `ApiResult[SsoIdentityProviderDtoListDto, GetIdentityProvidersErrorBody]`
- **Error**: `GetIdentityProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `SsoIdentityProviderDtoListDto` | `aembit/models/sso_identity_provider_dto_list_dto.py` |
| `GetIdentityProvidersErrorBody` | `aembit/errors/get_identity_providers_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.sso_identity_provider.patch_identity_provider

- **Route**: `PATCH /api/v1/sso-idps/{id}`
- **Signature**: `def patch_identity_provider(id_: UUID, *, body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ApiV1SsoIdpsResponse`
- **Returns (raw)**: `ApiResult[ApiV1SsoIdpsResponse, PatchIdentityProviderErrorBody]`
- **Error**: `PatchIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `SsoIdentityProviderPatchDto` | `aembit/models/sso_identity_provider_patch_dto.py` |
| `SsoIdentityProviderPatchDtoDict` | `aembit/models/sso_identity_provider_patch_dto.py` |
| `ApiV1SsoIdpsResponse` | `aembit/models/unions/api_v1_sso_idps_response.py` |
| `PatchIdentityProviderErrorBody` | `aembit/errors/patch_identity_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.sso_identity_provider.post_identity_provider

- **Route**: `POST /api/v1/sso-idps`
- **Signature**: `def post_identity_provider(*, body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1SsoIdpsResponse`
- **Returns (raw)**: `ApiResult[ApiV1SsoIdpsResponse, PostIdentityProviderErrorBody]`
- **Error**: `PostIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SsoIdpsRequest` | `aembit/models/unions/api_v1_sso_idps_request.py` |
| `ApiV1SsoIdpsRequestDict` | `aembit/models/unions/api_v1_sso_idps_request.py` |
| `ApiV1SsoIdpsResponse` | `aembit/models/unions/api_v1_sso_idps_response.py` |
| `PostIdentityProviderErrorBody` | `aembit/errors/post_identity_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.sso_identity_provider.put_identity_provider

- **Route**: `PUT /api/v1/sso-idps`
- **Signature**: `def put_identity_provider(*, body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1SsoIdpsResponse`
- **Returns (raw)**: `ApiResult[ApiV1SsoIdpsResponse, PutIdentityProviderErrorBody]`
- **Error**: `PutIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SsoIdpsRequest` | `aembit/models/unions/api_v1_sso_idps_request.py` |
| `ApiV1SsoIdpsRequestDict` | `aembit/models/unions/api_v1_sso_idps_request.py` |
| `ApiV1SsoIdpsResponse` | `aembit/models/unions/api_v1_sso_idps_response.py` |
| `PutIdentityProviderErrorBody` | `aembit/errors/put_identity_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

