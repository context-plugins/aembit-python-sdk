<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessAuthorizationEvent — operations

Accessor: `client.access_authorization_event` · Source: `aembit/apis/access_authorization_event.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_authorization_event.get_access_authorization_event

- **Route**: `GET /api/v1/authorization-events/{id}`
- **Signature**: `def get_access_authorization_event(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AuthorizationEventDto`
- **Returns (raw)**: `ApiResult[AuthorizationEventDto, GetAccessAuthorizationEventErrorBody]`
- **Error**: `GetAccessAuthorizationEventErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizationEventDto` | `aembit/models/authorization_event_dto.py` |
| `GetAccessAuthorizationEventErrorBody` | `aembit/errors/get_access_authorization_event_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.access_authorization_event.get_access_authorization_events

- **Route**: `GET /api/v1/authorization-events`
- **Signature**: `def get_access_authorization_events(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_hours: int | None = 24, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, severity: str | None = "", event_type: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `order` — query · `search` — query · `span_last_minutes` — query `span-last-minutes` · `span_last_hours` — query `span-last-hours` · `start_date` — query `start-date` · `end_date` — query `end-date` · `severity` — query · `event_type` — query `event-type` · `x_aembit_resource_set` — header `X-Aembit-ResourceSet`
- **Returns (parsed)**: `AuthorizationEventListDto`
- **Returns (raw)**: `ApiResult[AuthorizationEventListDto, GetAccessAuthorizationEventsErrorBody]`
- **Error**: `GetAccessAuthorizationEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizationEventListDto` | `aembit/models/authorization_event_list_dto.py` |
| `GetAccessAuthorizationEventsErrorBody` | `aembit/errors/get_access_authorization_events_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

