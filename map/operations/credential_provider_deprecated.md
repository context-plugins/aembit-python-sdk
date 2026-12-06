<!-- Generated file — do not edit; regenerated with the SDK. -->

# CredentialProviderDeprecated — operations

Accessor: `client.credential_provider_deprecated` · Source: `aembit/apis/credential_provider_deprecated.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.credential_provider_deprecated.delete_credential_provider

- **Route**: `DELETE /api/v1/credential-providers/{id}`
- **Signature**: `def delete_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCredentialProviderErrorBody]`
- **Error**: `DeleteCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCredentialProviderErrorBody` | `aembit/errors/delete_credential_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_deprecated.get_credential_provider

- **Route**: `GET /api/v1/credential-providers/{id}`
- **Signature**: `def get_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `CredentialProviderUidto`
- **Returns (raw)**: `ApiResult[CredentialProviderUidto, GetCredentialProviderErrorBody]`
- **Error**: `GetCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderUidto` | `aembit/models/credential_provider_uidto.py` |
| `GetCredentialProviderErrorBody` | `aembit/errors/get_credential_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_deprecated.get_credential_provider_authorization

- **Route**: `GET /api/v1/credential-providers/{id}/authorize`
- **Signature**: `def get_credential_provider_authorization(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCredentialProviderAuthorizationErrorBody]`
- **Error**: `GetCredentialProviderAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GetCredentialProviderAuthorizationErrorBody` | `aembit/errors/get_credential_provider_authorization_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_deprecated.get_credential_provider_verification

- **Route**: `GET /api/v1/credential-providers/{id}/verification`
- **Signature**: `def get_credential_provider_verification(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `GenericResponseDto`
- **Returns (raw)**: `ApiResult[GenericResponseDto, GetCredentialProviderVerificationErrorBody]`
- **Error**: `GetCredentialProviderVerificationErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |
| `GetCredentialProviderVerificationErrorBody` | `aembit/errors/get_credential_provider_verification_error.py` |

### client.credential_provider_deprecated.get_credential_providers

- **Route**: `GET /api/v1/credential-providers`
- **Signature**: `def get_credential_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `CredentialProviderUidtoCredentialProviderListDto`
- **Returns (raw)**: `ApiResult[CredentialProviderUidtoCredentialProviderListDto, GetCredentialProvidersErrorBody]`
- **Error**: `GetCredentialProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderUidtoCredentialProviderListDto` | `aembit/models/credential_provider_uidto_credential_provider_list_dto.py` |
| `GetCredentialProvidersErrorBody` | `aembit/errors/get_credential_providers_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_deprecated.patch_credential_provider

- **Route**: `PATCH /api/v1/credential-providers/{id}`
- **Signature**: `def patch_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `CredentialProviderUidto`
- **Returns (raw)**: `ApiResult[CredentialProviderUidto, PatchCredentialProviderErrorBody]`
- **Error**: `PatchCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderPatchDto` | `aembit/models/credential_provider_patch_dto.py` |
| `CredentialProviderPatchDtoDict` | `aembit/models/credential_provider_patch_dto.py` |
| `CredentialProviderUidto` | `aembit/models/credential_provider_uidto.py` |
| `PatchCredentialProviderErrorBody` | `aembit/errors/patch_credential_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_deprecated.post_credential_provider

- **Route**: `POST /api/v1/credential-providers`
- **Signature**: `def post_credential_provider(*, x_aembit_resource_set: UUID | None = None, body: CredentialProviderDto | CredentialProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `CredentialProviderUidto`
- **Returns (raw)**: `ApiResult[CredentialProviderUidto, PostCredentialProviderErrorBody]`
- **Error**: `PostCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderDto` | `aembit/models/credential_provider_dto.py` |
| `CredentialProviderDtoDict` | `aembit/models/credential_provider_dto.py` |
| `CredentialProviderUidto` | `aembit/models/credential_provider_uidto.py` |
| `PostCredentialProviderErrorBody` | `aembit/errors/post_credential_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.credential_provider_deprecated.put_credential_provider

- **Route**: `PUT /api/v1/credential-providers`
- **Signature**: `def put_credential_provider(*, x_aembit_resource_set: UUID | None = None, body: CredentialProviderDto | CredentialProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `CredentialProviderUidto`
- **Returns (raw)**: `ApiResult[CredentialProviderUidto, PutCredentialProviderErrorBody]`
- **Error**: `PutCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialProviderDto` | `aembit/models/credential_provider_dto.py` |
| `CredentialProviderDtoDict` | `aembit/models/credential_provider_dto.py` |
| `CredentialProviderUidto` | `aembit/models/credential_provider_uidto.py` |
| `PutCredentialProviderErrorBody` | `aembit/errors/put_credential_provider_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

