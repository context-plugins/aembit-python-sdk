<!-- Generated file — do not edit; regenerated with the SDK. -->

# User — operations

Accessor: `client.user` · Source: `aembit/apis/user.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user.delete_user

- **Route**: `DELETE /api/v1/users/{id}`
- **Signature**: `def delete_user(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUserErrorBody` | `aembit/errors/delete_user_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.user.get_user

- **Route**: `GET /api/v1/users/{id}`
- **Signature**: `def get_user(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `UserDto`
- **Returns (raw)**: `ApiResult[UserDto, GetUserErrorBody]`
- **Error**: `GetUserErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `UserDto` | `aembit/models/user_dto.py` |
| `GetUserErrorBody` | `aembit/errors/get_user_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.user.get_users

- **Route**: `GET /api/v1/users`
- **Signature**: `def get_users(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `UserListDto`
- **Returns (raw)**: `ApiResult[UserListDto, GetUsersErrorBody]`
- **Error**: `GetUsersErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `UserListDto` | `aembit/models/user_list_dto.py` |
| `GetUsersErrorBody` | `aembit/errors/get_users_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.user.patch_user

- **Route**: `PATCH /api/v1/users/{id}`
- **Signature**: `def patch_user(id_: UUID, *, body: UserPatchDto | UserPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UserDto`
- **Returns (raw)**: `ApiResult[UserDto, PatchUserErrorBody]`
- **Error**: `PatchUserErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `UserPatchDto` | `aembit/models/user_patch_dto.py` |
| `UserPatchDtoDict` | `aembit/models/user_patch_dto.py` |
| `UserDto` | `aembit/models/user_dto.py` |
| `PatchUserErrorBody` | `aembit/errors/patch_user_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.user.post_user

- **Route**: `POST /api/v1/users`
- **Signature**: `def post_user(*, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UserDto`
- **Returns (raw)**: `ApiResult[UserDto, PostUserErrorBody]`
- **Error**: `PostUserErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `UserDto` | `aembit/models/user_dto.py` |
| `UserDtoDict` | `aembit/models/user_dto.py` |
| `PostUserErrorBody` | `aembit/errors/post_user_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.user.post_user_unlock

- **Route**: `POST /api/v1/users/{id}/unlock`
- **Signature**: `def post_user_unlock(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GenericResponseDto`
- **Returns (raw)**: `ApiResult[GenericResponseDto, PostUserUnlockErrorBody]`
- **Error**: `PostUserUnlockErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |
| `PostUserUnlockErrorBody` | `aembit/errors/post_user_unlock_error.py` |

### client.user.put_user

- **Route**: `PUT /api/v1/users/{id}`
- **Signature**: `def put_user(id_: str, *, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UserDto`
- **Returns (raw)**: `ApiResult[UserDto, PutUserErrorBody]`
- **Error**: `PutUserErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `UserDto` | `aembit/models/user_dto.py` |
| `UserDtoDict` | `aembit/models/user_dto.py` |
| `PutUserErrorBody` | `aembit/errors/put_user_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

