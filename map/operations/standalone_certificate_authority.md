<!-- Generated file — do not edit; regenerated with the SDK. -->

# StandaloneCertificateAuthority — operations

Accessor: `client.standalone_certificate_authority` · Source: `aembit/apis/standalone_certificate_authority.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.standalone_certificate_authority.delete_standalone_certificate_authority

- **Route**: `DELETE /api/v1/certificate-authorities/{id}`
- **Signature**: `def delete_standalone_certificate_authority(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStandaloneCertificateAuthorityErrorBody]`
- **Error**: `DeleteStandaloneCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStandaloneCertificateAuthorityErrorBody` | `aembit/errors/delete_standalone_certificate_authority_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.standalone_certificate_authority.get_standalone_certificate_authorities

- **Route**: `GET /api/v1/certificate-authorities`
- **Signature**: `def get_standalone_certificate_authorities(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `StandaloneCertificateResponseDtoListDto`
- **Returns (raw)**: `ApiResult[StandaloneCertificateResponseDtoListDto, GetStandaloneCertificateAuthoritiesErrorBody]`
- **Error**: `GetStandaloneCertificateAuthoritiesErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `StandaloneCertificateResponseDtoListDto` | `aembit/models/standalone_certificate_response_dto_list_dto.py` |
| `GetStandaloneCertificateAuthoritiesErrorBody` | `aembit/errors/get_standalone_certificate_authorities_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.standalone_certificate_authority.get_standalone_certificate_authority

- **Route**: `GET /api/v1/certificate-authorities/{id}`
- **Signature**: `def get_standalone_certificate_authority(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `StandaloneCertificateResponseDto`
- **Returns (raw)**: `ApiResult[StandaloneCertificateResponseDto, GetStandaloneCertificateAuthorityErrorBody]`
- **Error**: `GetStandaloneCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `StandaloneCertificateResponseDto` | `aembit/models/standalone_certificate_response_dto.py` |
| `GetStandaloneCertificateAuthorityErrorBody` | `aembit/errors/get_standalone_certificate_authority_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.standalone_certificate_authority.patch_standalone_certificate_authority

- **Route**: `PATCH /api/v1/certificate-authorities/{id}`
- **Signature**: `def patch_standalone_certificate_authority(id_: UUID, *, body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `StandaloneCertificateResponseDto`
- **Returns (raw)**: `ApiResult[StandaloneCertificateResponseDto, PatchStandaloneCertificateAuthorityErrorBody]`
- **Error**: `PatchStandaloneCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `StandaloneCertificatePatchDto` | `aembit/models/standalone_certificate_patch_dto.py` |
| `StandaloneCertificatePatchDtoDict` | `aembit/models/standalone_certificate_patch_dto.py` |
| `StandaloneCertificateResponseDto` | `aembit/models/standalone_certificate_response_dto.py` |
| `PatchStandaloneCertificateAuthorityErrorBody` | `aembit/errors/patch_standalone_certificate_authority_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.standalone_certificate_authority.post_standalone_certificate_authority

- **Route**: `POST /api/v1/certificate-authorities`
- **Signature**: `def post_standalone_certificate_authority(*, body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StandaloneCertificateResponseDto`
- **Returns (raw)**: `ApiResult[StandaloneCertificateResponseDto, PostStandaloneCertificateAuthorityErrorBody]`
- **Error**: `PostStandaloneCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `StandaloneCertificateRequestDto` | `aembit/models/standalone_certificate_request_dto.py` |
| `StandaloneCertificateRequestDtoDict` | `aembit/models/standalone_certificate_request_dto.py` |
| `StandaloneCertificateResponseDto` | `aembit/models/standalone_certificate_response_dto.py` |
| `PostStandaloneCertificateAuthorityErrorBody` | `aembit/errors/post_standalone_certificate_authority_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.standalone_certificate_authority.put_standalone_certificate_authority

- **Route**: `PUT /api/v1/certificate-authorities`
- **Signature**: `def put_standalone_certificate_authority(*, body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StandaloneCertificateResponseDto`
- **Returns (raw)**: `ApiResult[StandaloneCertificateResponseDto, PutStandaloneCertificateAuthorityErrorBody]`
- **Error**: `PutStandaloneCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `StandaloneCertificateRequestDto` | `aembit/models/standalone_certificate_request_dto.py` |
| `StandaloneCertificateRequestDtoDict` | `aembit/models/standalone_certificate_request_dto.py` |
| `StandaloneCertificateResponseDto` | `aembit/models/standalone_certificate_response_dto.py` |
| `PutStandaloneCertificateAuthorityErrorBody` | `aembit/errors/put_standalone_certificate_authority_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

