<!-- Generated file — do not edit; regenerated with the SDK. -->

# Compliance — operations

Accessor: `client.compliance` · Source: `aembit/apis/compliance.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.compliance.get_compliance_settings

- **Route**: `GET /api/v1/compliance-settings`
- **Signature**: `def get_compliance_settings(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[SettingDto]`
- **Returns (raw)**: `ApiResult[list[SettingDto], GetComplianceSettingsErrorBody]`
- **Error**: `GetComplianceSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `SettingDto` | `aembit/models/setting_dto.py` |
| `GetComplianceSettingsErrorBody` | `aembit/errors/get_compliance_settings_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.compliance.update_compliance_setting

- **Route**: `PUT /api/v1/compliance-settings`
- **Signature**: `def update_compliance_setting(*, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SettingDto`
- **Returns (raw)**: `ApiResult[SettingDto, UpdateComplianceSettingErrorBody]`
- **Error**: `UpdateComplianceSettingErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `SettingDto` | `aembit/models/setting_dto.py` |
| `SettingDtoDict` | `aembit/models/setting_dto.py` |
| `UpdateComplianceSettingErrorBody` | `aembit/errors/update_compliance_setting_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

