<!-- Generated file — do not edit; regenerated with the SDK. -->

# AgentController — operations

Accessor: `client.agent_controller` · Source: `aembit/apis/agent_controller.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agent_controller.delete_agent_controller

- **Route**: `DELETE /api/v1/agent-controllers/{id}`
- **Signature**: `def delete_agent_controller(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAgentControllerErrorBody]`
- **Error**: `DeleteAgentControllerErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentControllerErrorBody` | `aembit/errors/delete_agent_controller_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.agent_controller.get_agent_controller

- **Route**: `GET /api/v1/agent-controllers/{id}`
- **Signature**: `def get_agent_controller(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AgentControllerDto`
- **Returns (raw)**: `ApiResult[AgentControllerDto, GetAgentControllerErrorBody]`
- **Error**: `GetAgentControllerErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AgentControllerDto` | `aembit/models/agent_controller_dto.py` |
| `GetAgentControllerErrorBody` | `aembit/errors/get_agent_controller_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.agent_controller.get_agent_controllers

- **Route**: `GET /api/v1/agent-controllers`
- **Signature**: `def get_agent_controllers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", check_tls_type: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `per_page` — query `per-page` · `filter_` — query `filter` · `order` — query · `group_by` — query `group-by` · `check_tls_type` — query `check-tls-type`
- **Returns (parsed)**: `AgentControllerListDto`
- **Returns (raw)**: `ApiResult[AgentControllerListDto, GetAgentControllersErrorBody]`
- **Error**: `GetAgentControllersErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AgentControllerListDto` | `aembit/models/agent_controller_list_dto.py` |
| `GetAgentControllersErrorBody` | `aembit/errors/get_agent_controllers_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.agent_controller.patch_agent_controller

- **Route**: `PATCH /api/v1/agent-controllers/{id}`
- **Signature**: `def patch_agent_controller(id_: UUID, *, body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AgentControllerDto`
- **Returns (raw)**: `ApiResult[AgentControllerDto, PatchAgentControllerErrorBody]`
- **Error**: `PatchAgentControllerErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AgentControllerPatchDto` | `aembit/models/agent_controller_patch_dto.py` |
| `AgentControllerPatchDtoDict` | `aembit/models/agent_controller_patch_dto.py` |
| `AgentControllerDto` | `aembit/models/agent_controller_dto.py` |
| `PatchAgentControllerErrorBody` | `aembit/errors/patch_agent_controller_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.agent_controller.post_agent_controller

- **Route**: `POST /api/v1/agent-controllers`
- **Signature**: `def post_agent_controller(*, body: AgentControllerDto | AgentControllerDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AgentControllerDto`
- **Returns (raw)**: `ApiResult[AgentControllerDto, PostAgentControllerErrorBody]`
- **Error**: `PostAgentControllerErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AgentControllerDto` | `aembit/models/agent_controller_dto.py` |
| `AgentControllerDtoDict` | `aembit/models/agent_controller_dto.py` |
| `PostAgentControllerErrorBody` | `aembit/errors/post_agent_controller_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.agent_controller.post_agent_controller_device_code

- **Route**: `POST /api/v1/agent-controllers/{agentControllerExternalId}/device-code`
- **Signature**: `def post_agent_controller_device_code(agent_controller_external_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_controller_external_id`
- **Params**: `agent_controller_external_id` — path `agentControllerExternalId`
- **Returns (parsed)**: `AgentControllerDeviceCodeDto`
- **Returns (raw)**: `ApiResult[AgentControllerDeviceCodeDto, PostAgentControllerDeviceCodeErrorBody]`
- **Error**: `PostAgentControllerDeviceCodeErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AgentControllerDeviceCodeDto` | `aembit/models/agent_controller_device_code_dto.py` |
| `PostAgentControllerDeviceCodeErrorBody` | `aembit/errors/post_agent_controller_device_code_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

### client.agent_controller.put_agent_controller

- **Route**: `PUT /api/v1/agent-controllers`
- **Signature**: `def put_agent_controller(*, body: AgentControllerDto | AgentControllerDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AgentControllerDto`
- **Returns (raw)**: `ApiResult[AgentControllerDto, PutAgentControllerErrorBody]`
- **Error**: `PutAgentControllerErrorBody` — **Case A (typed)**
- **Error arms**: `GenericResponseDto` [500] · `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `AgentControllerDto` | `aembit/models/agent_controller_dto.py` |
| `AgentControllerDtoDict` | `aembit/models/agent_controller_dto.py` |
| `PutAgentControllerErrorBody` | `aembit/errors/put_agent_controller_error.py` |
| `GenericResponseDto` | `aembit/models/generic_response_dto.py` |

