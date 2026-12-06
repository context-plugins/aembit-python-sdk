<!-- Generated file — do not edit; regenerated with the SDK. -->

# CredentialProviderV2 — operations

Accessor: `client.credential_provider_v2` · Source: `aembit/apis/credential_provider_v2.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.credential_provider_v2.delete_credential_provider2

- **Route**: `DELETE /api/v2/credential-providers/{id}`
- **Signature**: `def delete_credential_provider2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCredentialProvider2ErrorBody]`
- **Error**: `DeleteCredentialProvider2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCredentialProvider2ErrorBody` | `aembit/errors/delete_credential_provider2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_v2.get_credential_provider_authorization_v2

- **Route**: `GET /api/v2/credential-providers/{id}/authorize`
- **Signature**: `def get_credential_provider_authorization_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCredentialProviderAuthorizationV2ErrorBody]`
- **Error**: `GetCredentialProviderAuthorizationV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GetCredentialProviderAuthorizationV2ErrorBody` | `aembit/errors/get_credential_provider_authorization_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_v2.get_credential_provider_verification_v2

- **Route**: `GET /api/v2/credential-providers/{id}/verification`
- **Signature**: `def get_credential_provider_verification_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `GenericResponseDto`
- **Returns (raw)**: `ApiResult[GenericResponseDto, GetCredentialProviderVerificationV2ErrorBody]`
- **Error**: `GetCredentialProviderVerificationV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |
| `GetCredentialProviderVerificationV2ErrorBody` | `aembit/errors/get_credential_provider_verification_v2_error.py` |

### client.credential_provider_v2.get_credential_provider2

- **Route**: `GET /api/v2/credential-providers/{id}`
- **Signature**: `def get_credential_provider2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `ApiV2CredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ApiV2CredentialProvidersResponse, GetCredentialProvider2ErrorBody]`
- **Error**: `GetCredentialProvider2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2CredentialProvidersResponse` | `aembit/models/unions/api_v2_credential_providers_response.py` |
| `GetCredentialProvider2ErrorBody` | `aembit/errors/get_credential_provider2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_v2.get_credential_providers_v2

- **Route**: `GET /api/v2/credential-providers`
- **Signature**: `def get_credential_providers_v2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `CredentialProviderV2DtoCredentialProviderListDto`
- **Returns (raw)**: `ApiResult[CredentialProviderV2DtoCredentialProviderListDto, GetCredentialProvidersV2ErrorBody]`
- **Error**: `GetCredentialProvidersV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderV2DtoCredentialProviderListDto` | `aembit/models/credential_provider_v2_dto_credential_provider_list_dto.py` |
| `GetCredentialProvidersV2ErrorBody` | `aembit/errors/get_credential_providers_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_v2.patch_credential_provider_v2

- **Route**: `PATCH /api/v2/credential-providers/{id}`
- **Signature**: `def patch_credential_provider_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2CredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ApiV2CredentialProvidersResponse, PatchCredentialProviderV2ErrorBody]`
- **Error**: `PatchCredentialProviderV2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderPatchDto` | `aembit/models/credential_provider_patch_dto.py` |
| `CredentialProviderPatchDtoDict` | `aembit/models/credential_provider_patch_dto.py` |
| `ApiV2CredentialProvidersResponse` | `aembit/models/unions/api_v2_credential_providers_response.py` |
| `PatchCredentialProviderV2ErrorBody` | `aembit/errors/patch_credential_provider_v2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_v2.post_credential_provider2

- **Route**: `POST /api/v2/credential-providers`
- **Signature**: `def post_credential_provider2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2CredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ApiV2CredentialProvidersResponse, PostCredentialProvider2ErrorBody]`
- **Error**: `PostCredentialProvider2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2CredentialProvidersRequest` | `aembit/models/unions/api_v2_credential_providers_request.py` |
| `ApiV2CredentialProvidersRequestDict` | `aembit/models/unions/api_v2_credential_providers_request.py` |
| `ApiV2CredentialProvidersResponse` | `aembit/models/unions/api_v2_credential_providers_response.py` |
| `PostCredentialProvider2ErrorBody` | `aembit/errors/post_credential_provider2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_v2.put_credential_provider2

- **Route**: `PUT /api/v2/credential-providers`
- **Signature**: `def put_credential_provider2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `ApiV2CredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ApiV2CredentialProvidersResponse, PutCredentialProvider2ErrorBody]`
- **Error**: `PutCredentialProvider2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV2CredentialProvidersRequest` | `aembit/models/unions/api_v2_credential_providers_request.py` |
| `ApiV2CredentialProvidersRequestDict` | `aembit/models/unions/api_v2_credential_providers_request.py` |
| `ApiV2CredentialProvidersResponse` | `aembit/models/unions/api_v2_credential_providers_response.py` |
| `PutCredentialProvider2ErrorBody` | `aembit/errors/put_credential_provider2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

