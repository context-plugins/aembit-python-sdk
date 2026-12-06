<!-- Generated file — do not edit; regenerated with the SDK. -->

# MfaSignOnPolicy — operations

Accessor: `client.mfa_sign_on_policy` · Source: `aembit/apis/mfa_sign_on_policy.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mfa_sign_on_policy.put_mfa_signon_policy

- **Route**: `PUT /api/v1/signin-policies/mfa`
- **Signature**: `def put_mfa_signon_policy(*, body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `MfaSignInPolicyDto`
- **Returns (raw)**: `ApiResult[MfaSignInPolicyDto, PutMfaSignonPolicyErrorBody]`
- **Error**: `PutMfaSignonPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [403, 500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `MfaSignInPolicyDto` | `aembit/models/mfa_sign_in_policy_dto.py` |
| `MfaSignInPolicyDtoDict` | `aembit/models/mfa_sign_in_policy_dto.py` |
| `PutMfaSignonPolicyErrorBody` | `aembit/errors/put_mfa_signon_policy_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

