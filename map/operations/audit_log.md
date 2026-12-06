<!-- Generated file — do not edit; regenerated with the SDK. -->

# AuditLog — operations

Accessor: `client.audit_log` · Source: `aembit/apis/audit_log.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.audit_log.get_audit_log

- **Route**: `GET /api/v1/audit-logs/{id}`
- **Signature**: `def get_audit_log(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AuditLogDto`
- **Returns (raw)**: `ApiResult[AuditLogDto, GetAuditLogErrorBody]`
- **Error**: `GetAuditLogErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AuditLogDto` | `aembit/models/audit_log_dto.py` |
| `GetAuditLogErrorBody` | `aembit/errors/get_audit_log_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.audit_log.get_audit_logs

- **Route**: `GET /api/v1/audit-logs`
- **Signature**: `def get_audit_logs(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_days: int | None = 30, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, category: str | None = "", severity: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `order` — query · `search` — query · `span_last_minutes` — query `span-last-minutes` · `span_last_days` — query `span-last-days` · `start_date` — query `start-date` · `end_date` — query `end-date` · `category` — query · `severity` — query · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AuditLogListDto`
- **Returns (raw)**: `ApiResult[AuditLogListDto, GetAuditLogsErrorBody]`
- **Error**: `GetAuditLogsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AuditLogListDto` | `aembit/models/audit_log_list_dto.py` |
| `GetAuditLogsErrorBody` | `aembit/errors/get_audit_logs_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

