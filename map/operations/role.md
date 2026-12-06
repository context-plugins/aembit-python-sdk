<!-- Generated file — do not edit; regenerated with the SDK. -->

# Role — operations

Accessor: `client.role` · Source: `aembit/apis/role.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.role.delete_role

- **Route**: `DELETE /api/v1/roles/{id}`
- **Signature**: `def delete_role(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRoleErrorBody]`
- **Error**: `DeleteRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRoleErrorBody` | `aembit/errors/delete_role_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.role.get_role

- **Route**: `GET /api/v1/roles/{id}`
- **Signature**: `def get_role(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `RoleDto`
- **Returns (raw)**: `ApiResult[RoleDto, GetRoleErrorBody]`
- **Error**: `GetRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoleDto` | `aembit/models/role_dto.py` |
| `GetRoleErrorBody` | `aembit/errors/get_role_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.role.get_roles

- **Route**: `GET /api/v1/roles`
- **Signature**: `def get_roles(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by`
- **Returns (parsed)**: `RoleListDto`
- **Returns (raw)**: `ApiResult[RoleListDto, GetRolesErrorBody]`
- **Error**: `GetRolesErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoleListDto` | `aembit/models/role_list_dto.py` |
| `GetRolesErrorBody` | `aembit/errors/get_roles_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.role.patch_role

- **Route**: `PATCH /api/v1/roles/{id}`
- **Signature**: `def patch_role(id_: UUID, *, body: RolePatchDto | RolePatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PatchRoleErrorBody]`
- **Error**: `PatchRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RolePatchDto` | `aembit/models/role_patch_dto.py` |
| `RolePatchDtoDict` | `aembit/models/role_patch_dto.py` |
| `PatchRoleErrorBody` | `aembit/errors/patch_role_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.role.post_role

- **Route**: `POST /api/v1/roles`
- **Signature**: `def post_role(*, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RoleDto`
- **Returns (raw)**: `ApiResult[RoleDto, PostRoleErrorBody]`
- **Error**: `PostRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoleDto` | `aembit/models/role_dto.py` |
| `RoleDtoDict` | `aembit/models/role_dto.py` |
| `PostRoleErrorBody` | `aembit/errors/post_role_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.role.put_role

- **Route**: `PUT /api/v1/roles`
- **Signature**: `def put_role(*, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RoleDto`
- **Returns (raw)**: `ApiResult[RoleDto, PutRoleErrorBody]`
- **Error**: `PutRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `RoleDto` | `aembit/models/role_dto.py` |
| `RoleDtoDict` | `aembit/models/role_dto.py` |
| `PutRoleErrorBody` | `aembit/errors/put_role_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

