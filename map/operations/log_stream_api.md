<!-- Generated file — do not edit; regenerated with the SDK. -->

# LogStreamApi — operations

Accessor: `client.log_stream_api` · Source: `aembit/apis/log_stream_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.log_stream_api.delete_log_stream

- **Route**: `DELETE /api/v1/log-streams/{id}`
- **Signature**: `def delete_log_stream(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLogStreamErrorBody]`
- **Error**: `DeleteLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLogStreamErrorBody` | `aembit/errors/delete_log_stream_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.log_stream_api.get_log_stream

- **Route**: `GET /api/v1/log-streams/{id}`
- **Signature**: `def get_log_stream(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ApiV1LogStreamsResponse`
- **Returns (raw)**: `ApiResult[ApiV1LogStreamsResponse, GetLogStreamErrorBody]`
- **Error**: `GetLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1LogStreamsResponse` | `aembit/models/unions/api_v1_log_streams_response.py` |
| `GetLogStreamErrorBody` | `aembit/errors/get_log_stream_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.log_stream_api.get_log_streams

- **Route**: `GET /api/v1/log-streams`
- **Signature**: `def get_log_streams(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query
- **Returns (parsed)**: `LogStreamListDto`
- **Returns (raw)**: `ApiResult[LogStreamListDto, GetLogStreamsErrorBody]`
- **Error**: `GetLogStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `LogStreamListDto` | `aembit/models/log_stream_list_dto.py` |
| `GetLogStreamsErrorBody` | `aembit/errors/get_log_streams_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.log_stream_api.patch_log_stream

- **Route**: `PATCH /api/v1/log-streams/{id}`
- **Signature**: `def patch_log_stream(id_: UUID, *, body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ApiV1LogStreamsResponse`
- **Returns (raw)**: `ApiResult[ApiV1LogStreamsResponse, PatchLogStreamErrorBody]`
- **Error**: `PatchLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `LogStreamPatchDto` | `aembit/models/log_stream_patch_dto.py` |
| `LogStreamPatchDtoDict` | `aembit/models/log_stream_patch_dto.py` |
| `ApiV1LogStreamsResponse` | `aembit/models/unions/api_v1_log_streams_response.py` |
| `PatchLogStreamErrorBody` | `aembit/errors/patch_log_stream_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.log_stream_api.post_log_stream

- **Route**: `POST /api/v1/log-streams`
- **Signature**: `def post_log_stream(*, body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1LogStreamsResponse`
- **Returns (raw)**: `ApiResult[ApiV1LogStreamsResponse, PostLogStreamErrorBody]`
- **Error**: `PostLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1LogStreamsRequest` | `aembit/models/unions/api_v1_log_streams_request.py` |
| `ApiV1LogStreamsRequestDict` | `aembit/models/unions/api_v1_log_streams_request.py` |
| `ApiV1LogStreamsResponse` | `aembit/models/unions/api_v1_log_streams_response.py` |
| `PostLogStreamErrorBody` | `aembit/errors/post_log_stream_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.log_stream_api.put_log_stream

- **Route**: `PUT /api/v1/log-streams`
- **Signature**: `def put_log_stream(*, body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1LogStreamsResponse`
- **Returns (raw)**: `ApiResult[ApiV1LogStreamsResponse, PutLogStreamErrorBody]`
- **Error**: `PutLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1LogStreamsRequest` | `aembit/models/unions/api_v1_log_streams_request.py` |
| `ApiV1LogStreamsRequestDict` | `aembit/models/unions/api_v1_log_streams_request.py` |
| `ApiV1LogStreamsResponse` | `aembit/models/unions/api_v1_log_streams_response.py` |
| `PutLogStreamErrorBody` | `aembit/errors/put_log_stream_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

