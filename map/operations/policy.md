<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policy — operations

Accessor: `client.policy` · Source: `aembit/apis/policy.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy.get_compliance_settings2

- **Route**: `GET /api/v1/compliance-settings`
- **Signature**: `def get_compliance_settings2(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[SettingDto]`
- **Returns (raw)**: `ApiResult[list[SettingDto], GetComplianceSettings2ErrorBody]`
- **Error**: `GetComplianceSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `SettingDto` | `aembit/models/setting_dto.py` |
| `GetComplianceSettings2ErrorBody` | `aembit/errors/get_compliance_settings2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.policy.update_compliance_setting2

- **Route**: `PUT /api/v1/compliance-settings`
- **Signature**: `def update_compliance_setting2(*, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SettingDto`
- **Returns (raw)**: `ApiResult[SettingDto, UpdateComplianceSetting2ErrorBody]`
- **Error**: `UpdateComplianceSetting2ErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `SettingDto` | `aembit/models/setting_dto.py` |
| `SettingDtoDict` | `aembit/models/setting_dto.py` |
| `UpdateComplianceSetting2ErrorBody` | `aembit/errors/update_compliance_setting2_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

