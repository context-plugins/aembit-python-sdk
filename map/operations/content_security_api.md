<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContentSecurityApi — operations

Accessor: `client.content_security_api` · Source: `aembit/apis/content_security_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.content_security_api.delete_content_security

- **Route**: `DELETE /api/v1/content-security/{id}`
- **Signature**: `def delete_content_security(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContentSecurityErrorBody]`
- **Error**: `DeleteContentSecurityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContentSecurityErrorBody` | `aembit/errors/delete_content_security_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.content_security_api.get_content_security

- **Route**: `GET /api/v1/content-security/{id}`
- **Signature**: `def get_content_security(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ApiV1ContentSecurityResponse`
- **Returns (raw)**: `ApiResult[ApiV1ContentSecurityResponse, GetContentSecurityErrorBody]`
- **Error**: `GetContentSecurityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1ContentSecurityResponse` | `aembit/models/unions/api_v1_content_security_response.py` |
| `GetContentSecurityErrorBody` | `aembit/errors/get_content_security_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.content_security_api.get_content_security_list

- **Route**: `GET /api/v1/content-security`
- **Signature**: `def get_content_security_list(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `ContentSecurityDtoListDto`
- **Returns (raw)**: `ApiResult[ContentSecurityDtoListDto, GetContentSecurityListErrorBody]`
- **Error**: `GetContentSecurityListErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ContentSecurityDtoListDto` | `aembit/models/content_security_dto_list_dto.py` |
| `GetContentSecurityListErrorBody` | `aembit/errors/get_content_security_list_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.content_security_api.patch_content_security

- **Route**: `PATCH /api/v1/content-security/{id}`
- **Signature**: `def patch_content_security(id_: UUID, *, body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ApiV1ContentSecurityResponse`
- **Returns (raw)**: `ApiResult[ApiV1ContentSecurityResponse, PatchContentSecurityErrorBody]`
- **Error**: `PatchContentSecurityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ContentSecurityPatchDto` | `aembit/models/content_security_patch_dto.py` |
| `ContentSecurityPatchDtoDict` | `aembit/models/content_security_patch_dto.py` |
| `ApiV1ContentSecurityResponse` | `aembit/models/unions/api_v1_content_security_response.py` |
| `PatchContentSecurityErrorBody` | `aembit/errors/patch_content_security_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.content_security_api.post_content_security

- **Route**: `POST /api/v1/content-security`
- **Signature**: `def post_content_security(*, body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1ContentSecurityResponse`
- **Returns (raw)**: `ApiResult[ApiV1ContentSecurityResponse, PostContentSecurityErrorBody]`
- **Error**: `PostContentSecurityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1ContentSecurityRequest` | `aembit/models/unions/api_v1_content_security_request.py` |
| `ApiV1ContentSecurityRequestDict` | `aembit/models/unions/api_v1_content_security_request.py` |
| `ApiV1ContentSecurityResponse` | `aembit/models/unions/api_v1_content_security_response.py` |
| `PostContentSecurityErrorBody` | `aembit/errors/post_content_security_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.content_security_api.put_content_security

- **Route**: `PUT /api/v1/content-security`
- **Signature**: `def put_content_security(*, body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1ContentSecurityResponse`
- **Returns (raw)**: `ApiResult[ApiV1ContentSecurityResponse, PutContentSecurityErrorBody]`
- **Error**: `PutContentSecurityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1ContentSecurityRequest` | `aembit/models/unions/api_v1_content_security_request.py` |
| `ApiV1ContentSecurityRequestDict` | `aembit/models/unions/api_v1_content_security_request.py` |
| `ApiV1ContentSecurityResponse` | `aembit/models/unions/api_v1_content_security_response.py` |
| `PutContentSecurityErrorBody` | `aembit/errors/put_content_security_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

