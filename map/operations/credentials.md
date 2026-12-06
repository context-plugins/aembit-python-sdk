<!-- Generated file — do not edit; regenerated with the SDK. -->

# Credentials — operations

Accessor: `client.credentials` · Source: `aembit/apis/credentials.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.credentials.edge_api_get_credentials

- **Route**: `POST /edge/v1/credentials`
- **Auth**: `edge_api_auth`
- **Signature**: `def edge_api_get_credentials(*, x_aembit_resource_set: UUID | None = None, body: CredentialsRequest | CredentialsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `CredentialsResponse`
- **Returns (raw)**: `ApiResult[CredentialsResponse, EdgeApiGetCredentialsErrorBody]`
- **Error**: `EdgeApiGetCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [400, 401, 403, 429, 500] · `CredentialsResponse` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CredentialsRequest` | `aembit/models/credentials_request.py` |
| `CredentialsRequestDict` | `aembit/models/credentials_request.py` |
| `CredentialsResponse` | `aembit/models/credentials_response.py` |
| `EdgeApiGetCredentialsErrorBody` | `aembit/errors/edge_api_get_credentials_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

