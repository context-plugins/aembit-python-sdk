<!-- Generated file — do not edit; regenerated with the SDK. -->

# AuthApi — operations

Accessor: `client.auth_api` · Source: `aembit/apis/auth_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.auth_api.edge_api_auth

- **Route**: `POST /edge/v1/auth`
- **Signature**: `def edge_api_auth(*, x_aembit_resource_set: UUID | None = None, body: AuthRequest | AuthRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aembit_resource_set` — header `X-Aembit-ResourceSet` · `body` — JSON body
- **Returns (parsed)**: `TokenDto`
- **Returns (raw)**: `ApiResult[TokenDto, EdgeApiAuthErrorBody]`
- **Error**: `EdgeApiAuthErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [400, 401, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthRequest` | `aembit/models/auth_request.py` |
| `AuthRequestDict` | `aembit/models/auth_request.py` |
| `TokenDto` | `aembit/models/token_dto.py` |
| `EdgeApiAuthErrorBody` | `aembit/errors/edge_api_auth_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

