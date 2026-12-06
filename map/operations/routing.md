<!-- Generated file — do not edit; regenerated with the SDK. -->

# Routing — operations

Accessor: `client.routing` · Source: `aembit/apis/routing.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routing.get_routing

- **Route**: `GET /api/v1/routings/{id}`
- **Signature**: `def get_routing(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `RoutingDto`
- **Returns (raw)**: `ApiResult[RoutingDto, GetRoutingErrorBody]`
- **Error**: `GetRoutingErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingDto` | `aembit/models/routing_dto.py` |
| `GetRoutingErrorBody` | `aembit/errors/get_routing_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.routing.get_routings

- **Route**: `GET /api/v1/routings`
- **Signature**: `def get_routings(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `RoutingDtoListDto`
- **Returns (raw)**: `ApiResult[RoutingDtoListDto, GetRoutingsErrorBody]`
- **Error**: `GetRoutingsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingDtoListDto` | `aembit/models/routing_dto_list_dto.py` |
| `GetRoutingsErrorBody` | `aembit/errors/get_routings_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.routing.patch_routing

- **Route**: `PATCH /api/v1/routings/{id}`
- **Signature**: `def patch_routing(id_: UUID, *, body: RoutingPatchDto | RoutingPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `RoutingDto`
- **Returns (raw)**: `ApiResult[RoutingDto, PatchRoutingErrorBody]`
- **Error**: `PatchRoutingErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingPatchDto` | `aembit/models/routing_patch_dto.py` |
| `RoutingPatchDtoDict` | `aembit/models/routing_patch_dto.py` |
| `RoutingDto` | `aembit/models/routing_dto.py` |
| `PatchRoutingErrorBody` | `aembit/errors/patch_routing_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.routing.post_routing

- **Route**: `POST /api/v1/routings`
- **Signature**: `def post_routing(*, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RoutingDto`
- **Returns (raw)**: `ApiResult[RoutingDto, PostRoutingErrorBody]`
- **Error**: `PostRoutingErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingDto` | `aembit/models/routing_dto.py` |
| `RoutingDtoDict` | `aembit/models/routing_dto.py` |
| `PostRoutingErrorBody` | `aembit/errors/post_routing_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.routing.put_routing

- **Route**: `PUT /api/v1/routings`
- **Signature**: `def put_routing(*, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RoutingDto`
- **Returns (raw)**: `ApiResult[RoutingDto, PutRoutingErrorBody]`
- **Error**: `PutRoutingErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingDto` | `aembit/models/routing_dto.py` |
| `RoutingDtoDict` | `aembit/models/routing_dto.py` |
| `PutRoutingErrorBody` | `aembit/errors/put_routing_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

