<!-- Generated file — do not edit; regenerated with the SDK. -->

# SignOnPolicy — operations

Accessor: `client.sign_on_policy` · Source: `aembit/apis/sign_on_policy.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sign_on_policy.get_signon_policy

- **Route**: `GET /api/v1/signin-policies`
- **Signature**: `def get_signon_policy(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetSignInPolicyDto`
- **Returns (raw)**: `ApiResult[GetSignInPolicyDto, GetSignonPolicyErrorBody]`
- **Error**: `GetSignonPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GetSignInPolicyDto` | `aembit/models/get_sign_in_policy_dto.py` |
| `GetSignonPolicyErrorBody` | `aembit/errors/get_signon_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

