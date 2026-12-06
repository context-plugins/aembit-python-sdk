<!-- Generated file — do not edit; regenerated with the SDK. -->

# SsoSignOnPolicy — operations

Accessor: `client.sso_sign_on_policy` · Source: `aembit/apis/sso_sign_on_policy.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sso_sign_on_policy.put_sso_signon_policy

- **Route**: `PUT /api/v1/signin-policies/sso`
- **Signature**: `def put_sso_signon_policy(*, body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SsoSignInPolicyDto`
- **Returns (raw)**: `ApiResult[SsoSignInPolicyDto, PutSsoSignonPolicyErrorBody]`
- **Error**: `PutSsoSignonPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `SsoSignInPolicyDto` | `aembit/models/sso_sign_in_policy_dto.py` |
| `SsoSignInPolicyDtoDict` | `aembit/models/sso_sign_in_policy_dto.py` |
| `PutSsoSignonPolicyErrorBody` | `aembit/errors/put_sso_signon_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

