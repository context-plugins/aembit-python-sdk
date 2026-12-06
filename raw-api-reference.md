# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AembitClient](aembit/client.py)

## AccessAuthorizationEvent

> Source: [AccessAuthorizationEvent](aembit/apis/access_authorization_event.py)

<details>
<summary><code>def get_access_authorization_event(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorizationEventDto, GetAccessAuthorizationEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an Access Authorization Event identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_authorization_event.with_raw_response.get_access_authorization_event(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizationEventDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessAuthorizationEventErrorBody
```

**Async**

```python
result = await async_client.access_authorization_event.with_raw_response.get_access_authorization_event(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizationEventDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessAuthorizationEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Authorization Event |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AuthorizationEventDto](aembit/models/authorization_event_dto.py), [GetAccessAuthorizationEventErrorBody](aembit/errors/get_access_authorization_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorizationEventDto](aembit/models/authorization_event_dto.py)</code> -- Access Authorization Event

**On `Failure`**: `error` is <code>[GetAccessAuthorizationEventErrorBody](aembit/errors/get_access_authorization_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_authorization_events(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_hours: int | None = 24, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, severity: str | None = "", event_type: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorizationEventListDto, GetAccessAuthorizationEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Access Authorization Events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_authorization_event.with_raw_response.get_access_authorization_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizationEventListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessAuthorizationEventsErrorBody
```

**Async**

```python
result = await async_client.access_authorization_event.with_raw_response.get_access_authorization_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizationEventListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessAuthorizationEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>span_last_minutes</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>span_last_hours</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>24</code> |
| <code>start_date</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>severity</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>event_type</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AuthorizationEventListDto](aembit/models/authorization_event_list_dto.py), [GetAccessAuthorizationEventsErrorBody](aembit/errors/get_access_authorization_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorizationEventListDto](aembit/models/authorization_event_list_dto.py)</code> -- Page of Access Authorization Events

**On `Failure`**: `error` is <code>[GetAccessAuthorizationEventsErrorBody](aembit/errors/get_access_authorization_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AccessConditionApi

> Source: [AccessConditionApi](aembit/apis/access_condition_api.py)

<details>
<summary><code>def delete_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessConditionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a specific Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_api.with_raw_response.delete_access_condition(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessConditionErrorBody
```

**Async**

```python
result = await async_client.access_condition_api.with_raw_response.delete_access_condition(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessConditionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Condition |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteAccessConditionErrorBody](aembit/errors/delete_access_condition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessConditionErrorBody](aembit/errors/delete_access_condition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessConditionDto, GetAccessConditionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_api.with_raw_response.get_access_condition(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessConditionErrorBody
```

**Async**

```python
result = await async_client.access_condition_api.with_raw_response.get_access_condition(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessConditionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Condition |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AccessConditionDto](aembit/models/access_condition_dto.py), [GetAccessConditionErrorBody](aembit/errors/get_access_condition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Access Condition

**On `Failure`**: `error` is <code>[GetAccessConditionErrorBody](aembit/errors/get_access_condition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_conditions(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessConditionDtoAccessConditionListDto, GetAccessConditionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a page of Aembit Access Conditions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_api.with_raw_response.get_access_conditions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDtoAccessConditionListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessConditionsErrorBody
```

**Async**

```python
result = await async_client.access_condition_api.with_raw_response.get_access_conditions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDtoAccessConditionListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessConditionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AccessConditionDtoAccessConditionListDto](aembit/models/access_condition_dto_access_condition_list_dto.py), [GetAccessConditionsErrorBody](aembit/errors/get_access_conditions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessConditionDtoAccessConditionListDto](aembit/models/access_condition_dto_access_condition_list_dto.py)</code> -- Page of Access Conditions

**On `Failure`**: `error` is <code>[GetAccessConditionsErrorBody](aembit/errors/get_access_conditions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessConditionDto, PatchAccessConditionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a specific Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_api.with_raw_response.patch_access_condition(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessConditionErrorBody
```

**Async**

```python
result = await async_client.access_condition_api.with_raw_response.patch_access_condition(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessConditionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Condition |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AccessConditionPatchDto](aembit/models/access_condition_patch_dto.py) \| [AccessConditionPatchDtoDict](aembit/models/access_condition_patch_dto.py) \| None</code> | AccessConditionPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AccessConditionDto](aembit/models/access_condition_dto.py), [PatchAccessConditionErrorBody](aembit/errors/patch_access_condition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Successfully updated Access Condition

**On `Failure`**: `error` is <code>[PatchAccessConditionErrorBody](aembit/errors/patch_access_condition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_access_condition(*, x_aembit_resource_set: UUID | None = None, body: AccessConditionDto | AccessConditionDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessConditionDto, PostAccessConditionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Aembit Access Condition which can then be associated with an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_api.with_raw_response.post_access_condition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessConditionErrorBody
```

**Async**

```python
result = await async_client.access_condition_api.with_raw_response.post_access_condition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessConditionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AccessConditionDto](aembit/models/access_condition_dto.py) \| [AccessConditionDtoDict](aembit/models/access_condition_dto.py) \| None</code> | AccessConditionDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AccessConditionDto](aembit/models/access_condition_dto.py), [PostAccessConditionErrorBody](aembit/errors/post_access_condition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Successfully created Access Condition

**On `Failure`**: `error` is <code>[PostAccessConditionErrorBody](aembit/errors/post_access_condition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_access_condition(*, x_aembit_resource_set: UUID | None = None, body: AccessConditionDto | AccessConditionDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessConditionDto, PutAccessConditionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a specific Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_api.with_raw_response.put_access_condition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessConditionErrorBody
```

**Async**

```python
result = await async_client.access_condition_api.with_raw_response.put_access_condition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessConditionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AccessConditionDto](aembit/models/access_condition_dto.py) \| [AccessConditionDtoDict](aembit/models/access_condition_dto.py) \| None</code> | AccessConditionDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AccessConditionDto](aembit/models/access_condition_dto.py), [PutAccessConditionErrorBody](aembit/errors/put_access_condition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Successfully updated Access Condition

**On `Failure`**: `error` is <code>[PutAccessConditionErrorBody](aembit/errors/put_access_condition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AccessConditionV2

> Source: [AccessConditionV2](aembit/apis/access_condition_v2.py)

<details>
<summary><code>def delete_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessCondition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a specific Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_v2.with_raw_response.delete_access_condition2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessCondition2ErrorBody
```

**Async**

```python
result = await async_client.access_condition_v2.with_raw_response.delete_access_condition2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessCondition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Condition |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteAccessCondition2ErrorBody](aembit/errors/delete_access_condition2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessCondition2ErrorBody](aembit/errors/delete_access_condition2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2AccessConditionsResponse, GetAccessCondition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_v2.with_raw_response.get_access_condition2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessCondition2ErrorBody
```

**Async**

```python
result = await async_client.access_condition_v2.with_raw_response.get_access_condition2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessCondition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Condition |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py), [GetAccessCondition2ErrorBody](aembit/errors/get_access_condition2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Access Condition

**On `Failure`**: `error` is <code>[GetAccessCondition2ErrorBody](aembit/errors/get_access_condition2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_conditions2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessConditionV2DtoAccessConditionListDto, GetAccessConditions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a page of Aembit Access Conditions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_v2.with_raw_response.get_access_conditions2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionV2DtoAccessConditionListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessConditions2ErrorBody
```

**Async**

```python
result = await async_client.access_condition_v2.with_raw_response.get_access_conditions2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessConditionV2DtoAccessConditionListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessConditions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AccessConditionV2DtoAccessConditionListDto](aembit/models/access_condition_v2_dto_access_condition_list_dto.py), [GetAccessConditions2ErrorBody](aembit/errors/get_access_conditions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessConditionV2DtoAccessConditionListDto](aembit/models/access_condition_v2_dto_access_condition_list_dto.py)</code> -- Page of Access Conditions

**On `Failure`**: `error` is <code>[GetAccessConditions2ErrorBody](aembit/errors/get_access_conditions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2AccessConditionsResponse, PatchAccessCondition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a specific Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_v2.with_raw_response.patch_access_condition2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessCondition2ErrorBody
```

**Async**

```python
result = await async_client.access_condition_v2.with_raw_response.patch_access_condition2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessCondition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Condition |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AccessConditionPatchDto](aembit/models/access_condition_patch_dto.py) \| [AccessConditionPatchDtoDict](aembit/models/access_condition_patch_dto.py) \| None</code> | AccessConditionPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py), [PatchAccessCondition2ErrorBody](aembit/errors/patch_access_condition2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Successfully updated Access Condition

**On `Failure`**: `error` is <code>[PatchAccessCondition2ErrorBody](aembit/errors/patch_access_condition2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_access_condition2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2AccessConditionsResponse, PostAccessCondition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Aembit Access Condition which can then be associated with an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_v2.with_raw_response.post_access_condition2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessCondition2ErrorBody
```

**Async**

```python
result = await async_client.access_condition_v2.with_raw_response.post_access_condition2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessCondition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ApiV2AccessConditionsRequest](aembit/models/unions/api_v2_access_conditions_request.py) \| [ApiV2AccessConditionsRequestDict](aembit/models/unions/api_v2_access_conditions_request.py) \| None</code> | AccessConditionV2DTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py), [PostAccessCondition2ErrorBody](aembit/errors/post_access_condition2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Successfully created Access Condition

**On `Failure`**: `error` is <code>[PostAccessCondition2ErrorBody](aembit/errors/post_access_condition2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_access_condition2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2AccessConditionsResponse, PutAccessCondition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a specific Access Condition identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_condition_v2.with_raw_response.put_access_condition2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessCondition2ErrorBody
```

**Async**

```python
result = await async_client.access_condition_v2.with_raw_response.put_access_condition2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2AccessConditionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessCondition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ApiV2AccessConditionsRequest](aembit/models/unions/api_v2_access_conditions_request.py) \| [ApiV2AccessConditionsRequestDict](aembit/models/unions/api_v2_access_conditions_request.py) \| None</code> | AccessConditionDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py), [PutAccessCondition2ErrorBody](aembit/errors/put_access_condition2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Successfully updated Access Condition

**On `Failure`**: `error` is <code>[PutAccessCondition2ErrorBody](aembit/errors/put_access_condition2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AccessPolicyDeprecated

> Source: [AccessPolicyDeprecated](aembit/apis/access_policy_deprecated.py)

<details>
<summary><code>def delete_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.delete_access_policy(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.delete_access_policy(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteAccessPolicyErrorBody](aembit/errors/delete_access_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessPolicyErrorBody](aembit/errors/delete_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policies(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyListDto, GetAccessPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a page of Access Policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.get_access_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPoliciesErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.get_access_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Filter returned access policies using either a string or a key:value combination<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyListDto](aembit/models/policy_list_dto.py), [GetAccessPoliciesErrorBody](aembit/errors/get_access_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyListDto](aembit/models/policy_list_dto.py)</code> -- Page of Access Policies

**On `Failure`**: `error` is <code>[GetAccessPoliciesErrorBody](aembit/errors/get_access_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyExternalDto, GetAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the Access Policy identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.get_access_policy(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.get_access_policy(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyExternalDto](aembit/models/policy_external_dto.py), [GetAccessPolicyErrorBody](aembit/errors/get_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyExternalDto](aembit/models/policy_external_dto.py)</code> -- Access Policy

**On `Failure`**: `error` is <code>[GetAccessPolicyErrorBody](aembit/errors/get_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy_by_workloads(client_workload_id: UUID, server_workload_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyExternalDto, GetAccessPolicyByWorkloadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the Access Policy identified by a Client and Server Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.get_access_policy_by_workloads(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyByWorkloadsErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.get_access_policy_by_workloads(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyByWorkloadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>client_workload_id</code> | <code>UUID</code> | ID of Client Workload |
| <code>server_workload_id</code> | <code>UUID</code> | ID of Server Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyExternalDto](aembit/models/policy_external_dto.py), [GetAccessPolicyByWorkloadsErrorBody](aembit/errors/get_access_policy_by_workloads_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyExternalDto](aembit/models/policy_external_dto.py)</code> -- Access Policy

**On `Failure`**: `error` is <code>[GetAccessPolicyByWorkloadsErrorBody](aembit/errors/get_access_policy_by_workloads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: PolicyPatchDto | PolicyPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyDto, PatchAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.patch_access_policy(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.patch_access_policy(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PolicyPatchDto](aembit/models/policy_patch_dto.py) \| [PolicyPatchDtoDict](aembit/models/policy_patch_dto.py) \| None</code> | PolicyPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyDto](aembit/models/policy_dto.py), [PatchAccessPolicyErrorBody](aembit/errors/patch_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyDto](aembit/models/policy_dto.py)</code> -- Patched Access Policy

**On `Failure`**: `error` is <code>[PatchAccessPolicyErrorBody](aembit/errors/patch_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_access_policy(*, x_aembit_resource_set: UUID | None = None, body: PolicyDto | PolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyDto, PostAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.post_access_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.post_access_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PolicyDto](aembit/models/policy_dto.py) \| [PolicyDtoDict](aembit/models/policy_dto.py) \| None</code> | PolicyDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyDto](aembit/models/policy_dto.py), [PostAccessPolicyErrorBody](aembit/errors/post_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyDto](aembit/models/policy_dto.py)</code> -- Created Access Policy

**On `Failure`**: `error` is <code>[PostAccessPolicyErrorBody](aembit/errors/post_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_access_policy_note(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: PolicyNoteDto | PolicyNoteDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PostAccessPolicyNoteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a note to an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.post_access_policy_note(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyNoteErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.post_access_policy_note(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyNoteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PolicyNoteDto](aembit/models/policy_note_dto.py) \| [PolicyNoteDtoDict](aembit/models/policy_note_dto.py) \| None</code> | PolicyNoteDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [PostAccessPolicyNoteErrorBody](aembit/errors/post_access_policy_note_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PostAccessPolicyNoteErrorBody](aembit/errors/post_access_policy_note_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_access_policy(*, x_aembit_resource_set: UUID | None = None, body: PolicyDto | PolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyDto, PutAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_deprecated.with_raw_response.put_access_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy_deprecated.with_raw_response.put_access_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PolicyDto](aembit/models/policy_dto.py) \| [PolicyDtoDict](aembit/models/policy_dto.py) \| None</code> | PolicyDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyDto](aembit/models/policy_dto.py), [PutAccessPolicyErrorBody](aembit/errors/put_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyDto](aembit/models/policy_dto.py)</code> -- Updated Access Policy

**On `Failure`**: `error` is <code>[PutAccessPolicyErrorBody](aembit/errors/put_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AccessPolicyV2

> Source: [AccessPolicyV2](aembit/apis/access_policy_v2.py)

<details>
<summary><code>def delete_access_policy_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.delete_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.delete_access_policy_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteAccessPolicyV2ErrorBody](aembit/errors/delete_access_policy_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessPolicyV2ErrorBody](aembit/errors/delete_access_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policies_v2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "ModifiedAt desc", group_by: str | None = "", query: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPolicyDtoListDto, GetAccessPoliciesV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a page of Access Policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.get_access_policies_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPoliciesV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.get_access_policies_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPoliciesV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Filter returned access policies using either a string or a key:value combination<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>"ModifiedAt desc"</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>query</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GetPolicyDtoListDto](aembit/models/get_policy_dto_list_dto.py), [GetAccessPoliciesV2ErrorBody](aembit/errors/get_access_policies_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPolicyDtoListDto](aembit/models/get_policy_dto_list_dto.py)</code> -- Page of Access Policies

**On `Failure`**: `error` is <code>[GetAccessPoliciesV2ErrorBody](aembit/errors/get_access_policies_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy_by_workloads_v2(client_workload_id: UUID, server_workload_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPolicyDto, GetAccessPolicyByWorkloadsV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the Access Policy identified by a Client and Server Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.get_access_policy_by_workloads_v2(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyByWorkloadsV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.get_access_policy_by_workloads_v2(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyByWorkloadsV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>client_workload_id</code> | <code>UUID</code> | ID of Client Workload |
| <code>server_workload_id</code> | <code>UUID</code> | ID of Server Workload |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GetPolicyDto](aembit/models/get_policy_dto.py), [GetAccessPolicyByWorkloadsV2ErrorBody](aembit/errors/get_access_policy_by_workloads_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPolicyDto](aembit/models/get_policy_dto.py)</code> -- Access Policy

**On `Failure`**: `error` is <code>[GetAccessPolicyByWorkloadsV2ErrorBody](aembit/errors/get_access_policy_by_workloads_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy_credential_mappings_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyNoteDtoListDto, GetAccessPolicyCredentialMappingsV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves credential mappings of Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.get_access_policy_credential_mappings_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyNoteDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyCredentialMappingsV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.get_access_policy_credential_mappings_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyNoteDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyCredentialMappingsV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyNoteDtoListDto](aembit/models/policy_note_dto_list_dto.py), [GetAccessPolicyCredentialMappingsV2ErrorBody](aembit/errors/get_access_policy_credential_mappings_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyNoteDtoListDto](aembit/models/policy_note_dto_list_dto.py)</code> -- Page of Credential Mappings

**On `Failure`**: `error` is <code>[GetAccessPolicyCredentialMappingsV2ErrorBody](aembit/errors/get_access_policy_credential_mappings_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy_notes_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolicyNoteDtoListDto, GetAccessPolicyNotesV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves note information for an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.get_access_policy_notes_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyNoteDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyNotesV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.get_access_policy_notes_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolicyNoteDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyNotesV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[PolicyNoteDtoListDto](aembit/models/policy_note_dto_list_dto.py), [GetAccessPolicyNotesV2ErrorBody](aembit/errors/get_access_policy_notes_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolicyNoteDtoListDto](aembit/models/policy_note_dto_list_dto.py)</code> -- Page of Access Policy Notes

**On `Failure`**: `error` is <code>[GetAccessPolicyNotesV2ErrorBody](aembit/errors/get_access_policy_notes_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPolicyDto, GetAccessPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the Access Policy identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.get_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.get_access_policy_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GetPolicyDto](aembit/models/get_policy_dto.py), [GetAccessPolicyV2ErrorBody](aembit/errors/get_access_policy_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPolicyDto](aembit/models/get_policy_dto.py)</code> -- Access Policy

**On `Failure`**: `error` is <code>[GetAccessPolicyV2ErrorBody](aembit/errors/get_access_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_access_policy_v2(id_: UUID, *, body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePolicyDto, PatchAccessPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.patch_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.patch_access_policy_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAccessPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>body</code> | <code>[PatchPolicyV2Dto](aembit/models/patch_policy_v2_dto.py) \| [PatchPolicyV2DtoDict](aembit/models/patch_policy_v2_dto.py) \| None</code> | PatchPolicyV2DTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CreatePolicyDto](aembit/models/create_policy_dto.py), [PatchAccessPolicyV2ErrorBody](aembit/errors/patch_access_policy_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePolicyDto](aembit/models/create_policy_dto.py)</code> -- Patched Access Policy

**On `Failure`**: `error` is <code>[PatchAccessPolicyV2ErrorBody](aembit/errors/patch_access_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_access_policy_note_v2(id_: UUID, *, body: PolicyNoteDto | PolicyNoteDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PostAccessPolicyNoteV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a note to an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.post_access_policy_note_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyNoteV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.post_access_policy_note_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyNoteV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Access Policy |
| <code>body</code> | <code>[PolicyNoteDto](aembit/models/policy_note_dto.py) \| [PolicyNoteDtoDict](aembit/models/policy_note_dto.py) \| None</code> | PolicyNoteDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [PostAccessPolicyNoteV2ErrorBody](aembit/errors/post_access_policy_note_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PostAccessPolicyNoteV2ErrorBody](aembit/errors/post_access_policy_note_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_access_policy_v2(*, body: CreatePolicyDto | CreatePolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePolicyDto, PostAccessPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.post_access_policy_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.post_access_policy_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAccessPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreatePolicyDto](aembit/models/create_policy_dto.py) \| [CreatePolicyDtoDict](aembit/models/create_policy_dto.py) \| None</code> | CreatePolicyDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CreatePolicyDto](aembit/models/create_policy_dto.py), [PostAccessPolicyV2ErrorBody](aembit/errors/post_access_policy_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePolicyDto](aembit/models/create_policy_dto.py)</code> -- Created Access Policy

**On `Failure`**: `error` is <code>[PostAccessPolicyV2ErrorBody](aembit/errors/post_access_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_access_policy_v2(*, body: CreatePolicyDto | CreatePolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePolicyDto, PutAccessPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an Access Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy_v2.with_raw_response.put_access_policy_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.access_policy_v2.with_raw_response.put_access_policy_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccessPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreatePolicyDto](aembit/models/create_policy_dto.py) \| [CreatePolicyDtoDict](aembit/models/create_policy_dto.py) \| None</code> | CreatePolicyDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CreatePolicyDto](aembit/models/create_policy_dto.py), [PutAccessPolicyV2ErrorBody](aembit/errors/put_access_policy_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePolicyDto](aembit/models/create_policy_dto.py)</code> -- Updated Access Policy

**On `Failure`**: `error` is <code>[PutAccessPolicyV2ErrorBody](aembit/errors/put_access_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AgentController

> Source: [AgentController](aembit/apis/agent_controller.py)

<details>
<summary><code>def delete_agent_controller(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAgentControllerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an Agent Controller identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.delete_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAgentControllerErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.delete_agent_controller(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAgentControllerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Agent Controller |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteAgentControllerErrorBody](aembit/errors/delete_agent_controller_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAgentControllerErrorBody](aembit/errors/delete_agent_controller_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_agent_controller(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentControllerDto, GetAgentControllerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an Agent Controller identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.get_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAgentControllerErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.get_agent_controller(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAgentControllerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Agent Controller |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AgentControllerDto](aembit/models/agent_controller_dto.py), [GetAgentControllerErrorBody](aembit/errors/get_agent_controller_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Agent Controller

**On `Failure`**: `error` is <code>[GetAgentControllerErrorBody](aembit/errors/get_agent_controller_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_agent_controllers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", check_tls_type: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentControllerListDto, GetAgentControllersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Agent Controllers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.get_agent_controllers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAgentControllersErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.get_agent_controllers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAgentControllersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>check_tls_type</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AgentControllerListDto](aembit/models/agent_controller_list_dto.py), [GetAgentControllersErrorBody](aembit/errors/get_agent_controllers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentControllerListDto](aembit/models/agent_controller_list_dto.py)</code> -- Page of Agent Controllers

**On `Failure`**: `error` is <code>[GetAgentControllersErrorBody](aembit/errors/get_agent_controllers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_agent_controller(id_: UUID, *, body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentControllerDto, PatchAgentControllerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch an Agent Controller identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.patch_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAgentControllerErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.patch_agent_controller(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchAgentControllerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Agent Controller |
| <code>body</code> | <code>[AgentControllerPatchDto](aembit/models/agent_controller_patch_dto.py) \| [AgentControllerPatchDtoDict](aembit/models/agent_controller_patch_dto.py) \| None</code> | AgentControllerPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AgentControllerDto](aembit/models/agent_controller_dto.py), [PatchAgentControllerErrorBody](aembit/errors/patch_agent_controller_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Patched Agent Controller

**On `Failure`**: `error` is <code>[PatchAgentControllerErrorBody](aembit/errors/patch_agent_controller_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_agent_controller(*, body: AgentControllerDto | AgentControllerDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentControllerDto, PostAgentControllerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Agent Controller.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.post_agent_controller()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAgentControllerErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.post_agent_controller()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAgentControllerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentControllerDto](aembit/models/agent_controller_dto.py) \| [AgentControllerDtoDict](aembit/models/agent_controller_dto.py) \| None</code> | AgentControllerDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AgentControllerDto](aembit/models/agent_controller_dto.py), [PostAgentControllerErrorBody](aembit/errors/post_agent_controller_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Created Agent Controller

**On `Failure`**: `error` is <code>[PostAgentControllerErrorBody](aembit/errors/post_agent_controller_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_agent_controller_device_code(agent_controller_external_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentControllerDeviceCodeDto, PostAgentControllerDeviceCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generate a Device Code for an Agent Controller.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.post_agent_controller_device_code(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDeviceCodeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAgentControllerDeviceCodeErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.post_agent_controller_device_code(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDeviceCodeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAgentControllerDeviceCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>agent_controller_external_id</code> | <code>UUID</code> | ID of Agent Controller |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AgentControllerDeviceCodeDto](aembit/models/agent_controller_device_code_dto.py), [PostAgentControllerDeviceCodeErrorBody](aembit/errors/post_agent_controller_device_code_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentControllerDeviceCodeDto](aembit/models/agent_controller_device_code_dto.py)</code> -- Agent Controller Device Code

**On `Failure`**: `error` is <code>[PostAgentControllerDeviceCodeErrorBody](aembit/errors/post_agent_controller_device_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_agent_controller(*, body: AgentControllerDto | AgentControllerDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentControllerDto, PutAgentControllerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an Agent Controller.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_controller.with_raw_response.put_agent_controller()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAgentControllerErrorBody
```

**Async**

```python
result = await async_client.agent_controller.with_raw_response.put_agent_controller()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentControllerDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAgentControllerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentControllerDto](aembit/models/agent_controller_dto.py) \| [AgentControllerDtoDict](aembit/models/agent_controller_dto.py) \| None</code> | AgentControllerDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AgentControllerDto](aembit/models/agent_controller_dto.py), [PutAgentControllerErrorBody](aembit/errors/put_agent_controller_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Updated Agent Controller

**On `Failure`**: `error` is <code>[PutAgentControllerErrorBody](aembit/errors/put_agent_controller_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AuditLog

> Source: [AuditLog](aembit/apis/audit_log.py)

<details>
<summary><code>def get_audit_log(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuditLogDto, GetAuditLogErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an Audit Log event identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit_log.with_raw_response.get_audit_log(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuditLogDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuditLogErrorBody
```

**Async**

```python
result = await async_client.audit_log.with_raw_response.get_audit_log(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuditLogDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuditLogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Audit Log |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AuditLogDto](aembit/models/audit_log_dto.py), [GetAuditLogErrorBody](aembit/errors/get_audit_log_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuditLogDto](aembit/models/audit_log_dto.py)</code> -- Audit Log

**On `Failure`**: `error` is <code>[GetAuditLogErrorBody](aembit/errors/get_audit_log_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_audit_logs(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_days: int | None = 30, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, category: str | None = "", severity: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuditLogListDto, GetAuditLogsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Audit Log events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit_log.with_raw_response.get_audit_logs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuditLogListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuditLogsErrorBody
```

**Async**

```python
result = await async_client.audit_log.with_raw_response.get_audit_logs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuditLogListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuditLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>span_last_minutes</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>span_last_days</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>30</code> |
| <code>start_date</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>severity</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[AuditLogListDto](aembit/models/audit_log_list_dto.py), [GetAuditLogsErrorBody](aembit/errors/get_audit_logs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuditLogListDto](aembit/models/audit_log_list_dto.py)</code> -- Page of Audit Logs

**On `Failure`**: `error` is <code>[GetAuditLogsErrorBody](aembit/errors/get_audit_logs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AuthApi

> Source: [AuthApi](aembit/apis/auth_api.py)

<details>
<summary><code>def edge_api_auth(*, x_aembit_resource_set: UUID | None = None, body: AuthRequest | AuthRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TokenDto, EdgeApiAuthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Bootstraps a session with the Aembit Edge API. This endpoint authenticates a Client Workload by
verifying its identity against a specific Aembit Trust Provider. The Trust Provider must be configured in the
Aembit Console to match the environment where the workload is running. Supported Trust Provider types include
AWS Metadata Service, AWS Role, GCP Identity Token, GitHub Action ID Token, GitLab Job ID Token, Kubernetes Service Account,
OIDC ID Token, and Terraform Cloud Identity Token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.auth_api.with_raw_response.edge_api_auth()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EdgeApiAuthErrorBody
```

**Async**

```python
result = await async_client.auth_api.with_raw_response.edge_api_auth()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EdgeApiAuthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | The Resource Set ID corresponding to the Trust Provider you want to authenticate with. If not specified, the default Resource Set will be used.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AuthRequest](aembit/models/auth_request.py) \| [AuthRequestDict](aembit/models/auth_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TokenDto](aembit/models/token_dto.py), [EdgeApiAuthErrorBody](aembit/errors/edge_api_auth_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TokenDto](aembit/models/token_dto.py)</code> -- Successfully retrieved access token

**On `Failure`**: `error` is <code>[EdgeApiAuthErrorBody](aembit/errors/edge_api_auth_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClientWorkload

> Source: [ClientWorkload](aembit/apis/client_workload.py)

<details>
<summary><code>def delete_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteClientWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Client Workload identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.delete_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClientWorkloadErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.delete_client_workload(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClientWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Client Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteClientWorkloadErrorBody](aembit/errors/delete_client_workload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteClientWorkloadErrorBody](aembit/errors/delete_client_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_client_identifiers(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[ClientIdentifierExternalDto], GetClientIdentifiersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get list of client identifier objects

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.get_client_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[ClientIdentifierExternalDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientIdentifiersErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.get_client_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[ClientIdentifierExternalDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientIdentifiersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;list&#91;[ClientIdentifierExternalDto](aembit/models/client_identifier_external_dto.py)&#93;, [GetClientIdentifiersErrorBody](aembit/errors/get_client_identifiers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[ClientIdentifierExternalDto](aembit/models/client_identifier_external_dto.py)&#93;</code> -- Client Identifiers

**On `Failure`**: `error` is <code>[GetClientIdentifiersErrorBody](aembit/errors/get_client_identifiers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientWorkloadExternalDto, GetClientWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Client Workload identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.get_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientWorkloadErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.get_client_workload(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Client Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py), [GetClientWorkloadErrorBody](aembit/errors/get_client_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Client Workload

**On `Failure`**: `error` is <code>[GetClientWorkloadErrorBody](aembit/errors/get_client_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_client_workloads(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientWorkloadListDto, GetClientWorkloadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Client Workloads.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.get_client_workloads()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientWorkloadsErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.get_client_workloads()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientWorkloadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ClientWorkloadListDto](aembit/models/client_workload_list_dto.py), [GetClientWorkloadsErrorBody](aembit/errors/get_client_workloads_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientWorkloadListDto](aembit/models/client_workload_list_dto.py)</code> -- Page of Client Workloads

**On `Failure`**: `error` is <code>[GetClientWorkloadsErrorBody](aembit/errors/get_client_workloads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientWorkloadExternalDto, PatchClientWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Client Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.patch_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchClientWorkloadErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.patch_client_workload(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchClientWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Client Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ClientWorkloadPatchDto](aembit/models/client_workload_patch_dto.py) \| [ClientWorkloadPatchDtoDict](aembit/models/client_workload_patch_dto.py) \| None</code> | ClientWorkloadPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py), [PatchClientWorkloadErrorBody](aembit/errors/patch_client_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Patched Client Workload

**On `Failure`**: `error` is <code>[PatchClientWorkloadErrorBody](aembit/errors/patch_client_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_client_workload(*, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientWorkloadExternalDto, PostClientWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Client Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.post_client_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostClientWorkloadErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.post_client_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostClientWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py) \| [ClientWorkloadExternalDtoDict](aembit/models/client_workload_external_dto.py) \| None</code> | ClientWorkloadExternalDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py), [PostClientWorkloadErrorBody](aembit/errors/post_client_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Created Client Workload

**On `Failure`**: `error` is <code>[PostClientWorkloadErrorBody](aembit/errors/post_client_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_client_workload(*, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientWorkloadExternalDto, PutClientWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Client Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.client_workload.with_raw_response.put_client_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutClientWorkloadErrorBody
```

**Async**

```python
result = await async_client.client_workload.with_raw_response.put_client_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutClientWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py) \| [ClientWorkloadExternalDtoDict](aembit/models/client_workload_external_dto.py) \| None</code> | ClientWorkloadExternalDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py), [PutClientWorkloadErrorBody](aembit/errors/put_client_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Updated Client Workload

**On `Failure`**: `error` is <code>[PutClientWorkloadErrorBody](aembit/errors/put_client_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Compliance

> Source: [Compliance](aembit/apis/compliance.py)

<details>
<summary><code>def get_compliance_settings(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[SettingDto], GetComplianceSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets global compliance settings which control the rules for creating access policy and other entities

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.get_compliance_settings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SettingDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceSettingsErrorBody
```

**Async**

```python
result = await async_client.compliance.with_raw_response.get_compliance_settings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SettingDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;list&#91;[SettingDto](aembit/models/setting_dto.py)&#93;, [GetComplianceSettingsErrorBody](aembit/errors/get_compliance_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[SettingDto](aembit/models/setting_dto.py)&#93;</code> -- A list of compliance settings

**On `Failure`**: `error` is <code>[GetComplianceSettingsErrorBody](aembit/errors/get_compliance_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_compliance_setting(*, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SettingDto, UpdateComplianceSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.update_compliance_setting()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SettingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComplianceSettingErrorBody
```

**Async**

```python
result = await async_client.compliance.with_raw_response.update_compliance_setting()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SettingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComplianceSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SettingDto](aembit/models/setting_dto.py) \| [SettingDtoDict](aembit/models/setting_dto.py) \| None</code> | SettingDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[SettingDto](aembit/models/setting_dto.py), [UpdateComplianceSettingErrorBody](aembit/errors/update_compliance_setting_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SettingDto](aembit/models/setting_dto.py)</code> -- Successfully updated a compliance setting

**On `Failure`**: `error` is <code>[UpdateComplianceSettingErrorBody](aembit/errors/update_compliance_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContentSecurityApi

> Source: [ContentSecurityApi](aembit/apis/content_security_api.py)

<details>
<summary><code>def delete_content_security(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContentSecurityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Content Security identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content_security_api.with_raw_response.delete_content_security(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContentSecurityErrorBody
```

**Async**

```python
result = await async_client.content_security_api.with_raw_response.delete_content_security(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContentSecurityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Content Security |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteContentSecurityErrorBody](aembit/errors/delete_content_security_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContentSecurityErrorBody](aembit/errors/delete_content_security_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_content_security(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ContentSecurityResponse, GetContentSecurityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Content Security identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content_security_api.with_raw_response.get_content_security(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContentSecurityErrorBody
```

**Async**

```python
result = await async_client.content_security_api.with_raw_response.get_content_security(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContentSecurityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Content Security |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py), [GetContentSecurityErrorBody](aembit/errors/get_content_security_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Content Security

**On `Failure`**: `error` is <code>[GetContentSecurityErrorBody](aembit/errors/get_content_security_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_content_security_list(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[ContentSecurityDtoListDto, GetContentSecurityListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Content Security.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content_security_api.with_raw_response.get_content_security_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContentSecurityDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContentSecurityListErrorBody
```

**Async**

```python
result = await async_client.content_security_api.with_raw_response.get_content_security_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContentSecurityDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContentSecurityListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ContentSecurityDtoListDto](aembit/models/content_security_dto_list_dto.py), [GetContentSecurityListErrorBody](aembit/errors/get_content_security_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ContentSecurityDtoListDto](aembit/models/content_security_dto_list_dto.py)</code> -- Page of Content Security

**On `Failure`**: `error` is <code>[GetContentSecurityListErrorBody](aembit/errors/get_content_security_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_content_security(id_: UUID, *, body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ContentSecurityResponse, PatchContentSecurityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Content Security identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content_security_api.with_raw_response.patch_content_security(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchContentSecurityErrorBody
```

**Async**

```python
result = await async_client.content_security_api.with_raw_response.patch_content_security(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchContentSecurityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Content Security |
| <code>body</code> | <code>[ContentSecurityPatchDto](aembit/models/content_security_patch_dto.py) \| [ContentSecurityPatchDtoDict](aembit/models/content_security_patch_dto.py) \| None</code> | ContentSecurityPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py), [PatchContentSecurityErrorBody](aembit/errors/patch_content_security_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Patched Content Security

**On `Failure`**: `error` is <code>[PatchContentSecurityErrorBody](aembit/errors/patch_content_security_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_content_security(*, body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ContentSecurityResponse, PostContentSecurityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Content Security.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content_security_api.with_raw_response.post_content_security()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostContentSecurityErrorBody
```

**Async**

```python
result = await async_client.content_security_api.with_raw_response.post_content_security()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostContentSecurityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1ContentSecurityRequest](aembit/models/unions/api_v1_content_security_request.py) \| [ApiV1ContentSecurityRequestDict](aembit/models/unions/api_v1_content_security_request.py) \| None</code> | ContentSecurityDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py), [PostContentSecurityErrorBody](aembit/errors/post_content_security_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Created Content Security

**On `Failure`**: `error` is <code>[PostContentSecurityErrorBody](aembit/errors/post_content_security_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_content_security(*, body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ContentSecurityResponse, PutContentSecurityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Content Security.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content_security_api.with_raw_response.put_content_security()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutContentSecurityErrorBody
```

**Async**

```python
result = await async_client.content_security_api.with_raw_response.put_content_security()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSecurityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutContentSecurityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1ContentSecurityRequest](aembit/models/unions/api_v1_content_security_request.py) \| [ApiV1ContentSecurityRequestDict](aembit/models/unions/api_v1_content_security_request.py) \| None</code> | ContentSecurityDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py), [PutContentSecurityErrorBody](aembit/errors/put_content_security_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Updated Content Security

**On `Failure`**: `error` is <code>[PutContentSecurityErrorBody](aembit/errors/put_content_security_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CredentialProviderDeprecated

> Source: [CredentialProviderDeprecated](aembit/apis/credential_provider_deprecated.py)

<details>
<summary><code>def delete_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCredentialProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Credential Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.delete_credential_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCredentialProviderErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.delete_credential_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCredentialProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteCredentialProviderErrorBody](aembit/errors/delete_credential_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCredentialProviderErrorBody](aembit/errors/delete_credential_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialProviderUidto, GetCredentialProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Credential Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.get_credential_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.get_credential_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialProviderUidto](aembit/models/credential_provider_uidto.py), [GetCredentialProviderErrorBody](aembit/errors/get_credential_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Credential Provider

**On `Failure`**: `error` is <code>[GetCredentialProviderErrorBody](aembit/errors/get_credential_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_authorization(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCredentialProviderAuthorizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Credential Provider Authorization URL identified by the Credential Provider ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.get_credential_provider_authorization(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderAuthorizationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.get_credential_provider_authorization(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [GetCredentialProviderAuthorizationErrorBody](aembit/errors/get_credential_provider_authorization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCredentialProviderAuthorizationErrorBody](aembit/errors/get_credential_provider_authorization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_verification(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenericResponseDto, GetCredentialProviderVerificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify the Credential Provider will successfully return a credential.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.get_credential_provider_verification(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderVerificationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.get_credential_provider_verification(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderVerificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GenericResponseDto](aembit/models/generic_response_dto.py), [GetCredentialProviderVerificationErrorBody](aembit/errors/get_credential_provider_verification_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- Details on the verification of a Credential Provider

**On `Failure`**: `error` is <code>[GetCredentialProviderVerificationErrorBody](aembit/errors/get_credential_provider_verification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialProviderUidtoCredentialProviderListDto, GetCredentialProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Credential Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.get_credential_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidtoCredentialProviderListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProvidersErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.get_credential_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidtoCredentialProviderListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialProviderUidtoCredentialProviderListDto](aembit/models/credential_provider_uidto_credential_provider_list_dto.py), [GetCredentialProvidersErrorBody](aembit/errors/get_credential_providers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialProviderUidtoCredentialProviderListDto](aembit/models/credential_provider_uidto_credential_provider_list_dto.py)</code> -- Page of Credential Providers

**On `Failure`**: `error` is <code>[GetCredentialProvidersErrorBody](aembit/errors/get_credential_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialProviderUidto, PatchCredentialProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Credential Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.patch_credential_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchCredentialProviderErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.patch_credential_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchCredentialProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CredentialProviderPatchDto](aembit/models/credential_provider_patch_dto.py) \| [CredentialProviderPatchDtoDict](aembit/models/credential_provider_patch_dto.py) \| None</code> | CredentialProviderPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialProviderUidto](aembit/models/credential_provider_uidto.py), [PatchCredentialProviderErrorBody](aembit/errors/patch_credential_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Patched Credential Provider

**On `Failure`**: `error` is <code>[PatchCredentialProviderErrorBody](aembit/errors/patch_credential_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_credential_provider(*, x_aembit_resource_set: UUID | None = None, body: CredentialProviderDto | CredentialProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialProviderUidto, PostCredentialProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Credential Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.post_credential_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostCredentialProviderErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.post_credential_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostCredentialProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CredentialProviderDto](aembit/models/credential_provider_dto.py) \| [CredentialProviderDtoDict](aembit/models/credential_provider_dto.py) \| None</code> | CredentialProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialProviderUidto](aembit/models/credential_provider_uidto.py), [PostCredentialProviderErrorBody](aembit/errors/post_credential_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Created Credential Provider

**On `Failure`**: `error` is <code>[PostCredentialProviderErrorBody](aembit/errors/post_credential_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_credential_provider(*, x_aembit_resource_set: UUID | None = None, body: CredentialProviderDto | CredentialProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialProviderUidto, PutCredentialProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Credential Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_deprecated.with_raw_response.put_credential_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCredentialProviderErrorBody
```

**Async**

```python
result = await async_client.credential_provider_deprecated.with_raw_response.put_credential_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderUidto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCredentialProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CredentialProviderDto](aembit/models/credential_provider_dto.py) \| [CredentialProviderDtoDict](aembit/models/credential_provider_dto.py) \| None</code> | CredentialProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialProviderUidto](aembit/models/credential_provider_uidto.py), [PutCredentialProviderErrorBody](aembit/errors/put_credential_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Updated Credential Provider

**On `Failure`**: `error` is <code>[PutCredentialProviderErrorBody](aembit/errors/put_credential_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CredentialProviderIntegration

> Source: [CredentialProviderIntegration](aembit/apis/credential_provider_integration.py)

<details>
<summary><code>def delete_credential_provider_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCredentialProviderIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Credential Provider Integration identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.delete_credential_provider_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCredentialProviderIntegrationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.delete_credential_provider_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCredentialProviderIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider Integration |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteCredentialProviderIntegrationErrorBody](aembit/errors/delete_credential_provider_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCredentialProviderIntegrationErrorBody](aembit/errors/delete_credential_provider_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1CredentialIntegrationsResponse, GetCredentialProviderIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Credential Provider Integration identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.get_credential_provider_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderIntegrationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.get_credential_provider_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider Integration |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py), [GetCredentialProviderIntegrationErrorBody](aembit/errors/get_credential_provider_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Credential Provider Integration

**On `Failure`**: `error` is <code>[GetCredentialProviderIntegrationErrorBody](aembit/errors/get_credential_provider_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_integration_list(type_: CredentialProviderIntegrationTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[GuidStringKeyValuePairDto], GetCredentialProviderIntegrationListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of Credential Provider Integrations by type. The most common usage is to populate a dropdown or selection list in the UI.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.get_credential_provider_integration_list(
    CredentialProviderIntegrationType.GIT_LAB
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[GuidStringKeyValuePairDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderIntegrationListErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.get_credential_provider_integration_list(
    CredentialProviderIntegrationType.GIT_LAB
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[GuidStringKeyValuePairDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderIntegrationListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>[CredentialProviderIntegrationTypeOrStr](aembit/models/enums/credential_provider_integration_type.py)</code> | Type of Credential Provider Integration |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;list&#91;[GuidStringKeyValuePairDto](aembit/models/guid_string_key_value_pair_dto.py)&#93;, [GetCredentialProviderIntegrationListErrorBody](aembit/errors/get_credential_provider_integration_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[GuidStringKeyValuePairDto](aembit/models/guid_string_key_value_pair_dto.py)&#93;</code> -- List of Credential Provider Integrations

**On `Failure`**: `error` is <code>[GetCredentialProviderIntegrationListErrorBody](aembit/errors/get_credential_provider_integration_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCredentialProviderIntegrationDtoListDto, GetCredentialProviderIntegrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Credential Provider Integrations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.get_credential_provider_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCredentialProviderIntegrationDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderIntegrationsErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.get_credential_provider_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCredentialProviderIntegrationDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderIntegrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ListCredentialProviderIntegrationDtoListDto](aembit/models/list_credential_provider_integration_dto_list_dto.py), [GetCredentialProviderIntegrationsErrorBody](aembit/errors/get_credential_provider_integrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCredentialProviderIntegrationDtoListDto](aembit/models/list_credential_provider_integration_dto_list_dto.py)</code> -- Page of Credential Provider Integrations

**On `Failure`**: `error` is <code>[GetCredentialProviderIntegrationsErrorBody](aembit/errors/get_credential_provider_integrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_credential_provider_integration(id_: UUID, *, body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1CredentialIntegrationsResponse, PatchCredentialProviderIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Credential Provider Integration identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.patch_credential_provider_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchCredentialProviderIntegrationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.patch_credential_provider_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchCredentialProviderIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider Integration |
| <code>body</code> | <code>[CredentialProviderIntegrationPatchDto](aembit/models/credential_provider_integration_patch_dto.py) \| [CredentialProviderIntegrationPatchDtoDict](aembit/models/credential_provider_integration_patch_dto.py) \| None</code> | CredentialProviderIntegrationPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py), [PatchCredentialProviderIntegrationErrorBody](aembit/errors/patch_credential_provider_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Patched Credential Provider Integration

**On `Failure`**: `error` is <code>[PatchCredentialProviderIntegrationErrorBody](aembit/errors/patch_credential_provider_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_credential_provider_integration(*, body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1CredentialIntegrationsResponse, PostCredentialProviderIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Credential Provider Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.post_credential_provider_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostCredentialProviderIntegrationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.post_credential_provider_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostCredentialProviderIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1CredentialIntegrationsRequest](aembit/models/unions/api_v1_credential_integrations_request.py) \| [ApiV1CredentialIntegrationsRequestDict](aembit/models/unions/api_v1_credential_integrations_request.py) \| None</code> | CredentialProviderIntegrationDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py), [PostCredentialProviderIntegrationErrorBody](aembit/errors/post_credential_provider_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Created Credential Provider Integration

**On `Failure`**: `error` is <code>[PostCredentialProviderIntegrationErrorBody](aembit/errors/post_credential_provider_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_credential_provider_integration(*, body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1CredentialIntegrationsResponse, PutCredentialProviderIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Credential Provider Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_integration.with_raw_response.put_credential_provider_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCredentialProviderIntegrationErrorBody
```

**Async**

```python
result = await async_client.credential_provider_integration.with_raw_response.put_credential_provider_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CredentialIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCredentialProviderIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1CredentialIntegrationsRequest](aembit/models/unions/api_v1_credential_integrations_request.py) \| [ApiV1CredentialIntegrationsRequestDict](aembit/models/unions/api_v1_credential_integrations_request.py) \| None</code> | CredentialProviderIntegrationDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py), [PutCredentialProviderIntegrationErrorBody](aembit/errors/put_credential_provider_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Updated Credential Provider Integration

**On `Failure`**: `error` is <code>[PutCredentialProviderIntegrationErrorBody](aembit/errors/put_credential_provider_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CredentialProviderV2

> Source: [CredentialProviderV2](aembit/apis/credential_provider_v2.py)

<details>
<summary><code>def delete_credential_provider2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCredentialProvider2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Credential Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.delete_credential_provider2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCredentialProvider2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.delete_credential_provider2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCredentialProvider2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteCredentialProvider2ErrorBody](aembit/errors/delete_credential_provider2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCredentialProvider2ErrorBody](aembit/errors/delete_credential_provider2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_authorization_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCredentialProviderAuthorizationV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Credential Provider Authorization URL identified by the Credential Provider ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.get_credential_provider_authorization_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderAuthorizationV2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.get_credential_provider_authorization_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderAuthorizationV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [GetCredentialProviderAuthorizationV2ErrorBody](aembit/errors/get_credential_provider_authorization_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCredentialProviderAuthorizationV2ErrorBody](aembit/errors/get_credential_provider_authorization_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider_verification_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenericResponseDto, GetCredentialProviderVerificationV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify the Credential Provider will successfully return a credential.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.get_credential_provider_verification_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderVerificationV2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.get_credential_provider_verification_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProviderVerificationV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GenericResponseDto](aembit/models/generic_response_dto.py), [GetCredentialProviderVerificationV2ErrorBody](aembit/errors/get_credential_provider_verification_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- Details on the verification of a Credential Provider

**On `Failure`**: `error` is <code>[GetCredentialProviderVerificationV2ErrorBody](aembit/errors/get_credential_provider_verification_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_provider2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2CredentialProvidersResponse, GetCredentialProvider2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Credential Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.get_credential_provider2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProvider2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.get_credential_provider2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProvider2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py), [GetCredentialProvider2ErrorBody](aembit/errors/get_credential_provider2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Credential Provider

**On `Failure`**: `error` is <code>[GetCredentialProvider2ErrorBody](aembit/errors/get_credential_provider2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_providers_v2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialProviderV2DtoCredentialProviderListDto, GetCredentialProvidersV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Credential Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.get_credential_providers_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderV2DtoCredentialProviderListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProvidersV2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.get_credential_providers_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialProviderV2DtoCredentialProviderListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialProvidersV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialProviderV2DtoCredentialProviderListDto](aembit/models/credential_provider_v2_dto_credential_provider_list_dto.py), [GetCredentialProvidersV2ErrorBody](aembit/errors/get_credential_providers_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialProviderV2DtoCredentialProviderListDto](aembit/models/credential_provider_v2_dto_credential_provider_list_dto.py)</code> -- Page of Credential Providers

**On `Failure`**: `error` is <code>[GetCredentialProvidersV2ErrorBody](aembit/errors/get_credential_providers_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_credential_provider_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2CredentialProvidersResponse, PatchCredentialProviderV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Credential Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.patch_credential_provider_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchCredentialProviderV2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.patch_credential_provider_v2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchCredentialProviderV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Credential Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CredentialProviderPatchDto](aembit/models/credential_provider_patch_dto.py) \| [CredentialProviderPatchDtoDict](aembit/models/credential_provider_patch_dto.py) \| None</code> | CredentialProviderPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py), [PatchCredentialProviderV2ErrorBody](aembit/errors/patch_credential_provider_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Patched Credential Provider

**On `Failure`**: `error` is <code>[PatchCredentialProviderV2ErrorBody](aembit/errors/patch_credential_provider_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_credential_provider2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2CredentialProvidersResponse, PostCredentialProvider2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Credential Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.post_credential_provider2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostCredentialProvider2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.post_credential_provider2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostCredentialProvider2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ApiV2CredentialProvidersRequest](aembit/models/unions/api_v2_credential_providers_request.py) \| [ApiV2CredentialProvidersRequestDict](aembit/models/unions/api_v2_credential_providers_request.py) \| None</code> | CredentialProviderV2DTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py), [PostCredentialProvider2ErrorBody](aembit/errors/post_credential_provider2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Created Credential Provider

**On `Failure`**: `error` is <code>[PostCredentialProvider2ErrorBody](aembit/errors/post_credential_provider2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_credential_provider2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2CredentialProvidersResponse, PutCredentialProvider2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Credential Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credential_provider_v2.with_raw_response.put_credential_provider2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCredentialProvider2ErrorBody
```

**Async**

```python
result = await async_client.credential_provider_v2.with_raw_response.put_credential_provider2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2CredentialProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCredentialProvider2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ApiV2CredentialProvidersRequest](aembit/models/unions/api_v2_credential_providers_request.py) \| [ApiV2CredentialProvidersRequestDict](aembit/models/unions/api_v2_credential_providers_request.py) \| None</code> | CredentialProviderV2DTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py), [PutCredentialProvider2ErrorBody](aembit/errors/put_credential_provider2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Updated Credential Provider

**On `Failure`**: `error` is <code>[PutCredentialProvider2ErrorBody](aembit/errors/put_credential_provider2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Credentials

> Source: [Credentials](aembit/apis/credentials.py)

<details>
<summary><code>def edge_api_get_credentials(*, x_aembit_resource_set: UUID | None = None, body: CredentialsRequest | CredentialsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CredentialsResponse, EdgeApiGetCredentialsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves credentials for a Client Workload based on configured Access Policies

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.credentials.with_raw_response.edge_api_get_credentials()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EdgeApiGetCredentialsErrorBody
```

**Async**

```python
result = await async_client.credentials.with_raw_response.edge_api_get_credentials()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CredentialsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EdgeApiGetCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | The Resource Set ID of the Access Policy to be used for this credential request. If not specified, the default Resource Set will be used.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CredentialsRequest](aembit/models/credentials_request.py) \| [CredentialsRequestDict](aembit/models/credentials_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[CredentialsResponse](aembit/models/credentials_response.py), [EdgeApiGetCredentialsErrorBody](aembit/errors/edge_api_get_credentials_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CredentialsResponse](aembit/models/credentials_response.py)</code> -- Credentials returned for specified Client Workload

**On `Failure`**: `error` is <code>[EdgeApiGetCredentialsErrorBody](aembit/errors/edge_api_get_credentials_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| 404 | <code>[CredentialsResponse](aembit/models/credentials_response.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DiscoveryIntegration

> Source: [DiscoveryIntegration](aembit/apis/discovery_integration.py)

<details>
<summary><code>def delete_discovery_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDiscoveryIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an Integration as identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_integration.with_raw_response.delete_discovery_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDiscoveryIntegrationErrorBody
```

**Async**

```python
result = await async_client.discovery_integration.with_raw_response.delete_discovery_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDiscoveryIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteDiscoveryIntegrationErrorBody](aembit/errors/delete_discovery_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDiscoveryIntegrationErrorBody](aembit/errors/delete_discovery_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_discovery_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DiscoveryIntegrationDto, GetDiscoveryIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_integration.with_raw_response.get_discovery_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiscoveryIntegrationErrorBody
```

**Async**

```python
result = await async_client.discovery_integration.with_raw_response.get_discovery_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiscoveryIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py), [GetDiscoveryIntegrationErrorBody](aembit/errors/get_discovery_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Integration

**On `Failure`**: `error` is <code>[GetDiscoveryIntegrationErrorBody](aembit/errors/get_discovery_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_discovery_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[DiscoveryIntegrationListDto, GetDiscoveryIntegrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Integrations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_integration.with_raw_response.get_discovery_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiscoveryIntegrationsErrorBody
```

**Async**

```python
result = await async_client.discovery_integration.with_raw_response.get_discovery_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiscoveryIntegrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[DiscoveryIntegrationListDto](aembit/models/discovery_integration_list_dto.py), [GetDiscoveryIntegrationsErrorBody](aembit/errors/get_discovery_integrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DiscoveryIntegrationListDto](aembit/models/discovery_integration_list_dto.py)</code> -- Page of Integrations

**On `Failure`**: `error` is <code>[GetDiscoveryIntegrationsErrorBody](aembit/errors/get_discovery_integrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_discovery_integration(id_: UUID, *, body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DiscoveryIntegrationDto, PatchDiscoveryIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch an Integration as identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_integration.with_raw_response.patch_discovery_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchDiscoveryIntegrationErrorBody
```

**Async**

```python
result = await async_client.discovery_integration.with_raw_response.patch_discovery_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchDiscoveryIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>body</code> | <code>[DiscoveryIntegrationPatchDto](aembit/models/discovery_integration_patch_dto.py) \| [DiscoveryIntegrationPatchDtoDict](aembit/models/discovery_integration_patch_dto.py) \| None</code> | DiscoveryIntegrationPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py), [PatchDiscoveryIntegrationErrorBody](aembit/errors/patch_discovery_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Patched Integration

**On `Failure`**: `error` is <code>[PatchDiscoveryIntegrationErrorBody](aembit/errors/patch_discovery_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_discovery_integration(*, body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DiscoveryIntegrationDto, PostDiscoveryIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_integration.with_raw_response.post_discovery_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostDiscoveryIntegrationErrorBody
```

**Async**

```python
result = await async_client.discovery_integration.with_raw_response.post_discovery_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostDiscoveryIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py) \| [DiscoveryIntegrationDtoDict](aembit/models/discovery_integration_dto.py) \| None</code> | DiscoveryIntegrationDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py), [PostDiscoveryIntegrationErrorBody](aembit/errors/post_discovery_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Created Integration

**On `Failure`**: `error` is <code>[PostDiscoveryIntegrationErrorBody](aembit/errors/post_discovery_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_discovery_integration(*, body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DiscoveryIntegrationDto, PutDiscoveryIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_integration.with_raw_response.put_discovery_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDiscoveryIntegrationErrorBody
```

**Async**

```python
result = await async_client.discovery_integration.with_raw_response.put_discovery_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryIntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDiscoveryIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py) \| [DiscoveryIntegrationDtoDict](aembit/models/discovery_integration_dto.py) \| None</code> | DiscoveryIntegrationDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py), [PutDiscoveryIntegrationErrorBody](aembit/errors/put_discovery_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Updated Integration

**On `Failure`**: `error` is <code>[PutDiscoveryIntegrationErrorBody](aembit/errors/put_discovery_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DiscoveryServerWorkloadDraft

> Source: [DiscoveryServerWorkloadDraft](aembit/apis/discovery_server_workload_draft.py)

<details>
<summary><code>def get_api_alpha_server_workload_drafts_by_id(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery_server_workload_draft.with_raw_response.get_api_alpha_server_workload_drafts_by_id(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.discovery_server_workload_draft.with_raw_response.get_api_alpha_server_workload_drafts_by_id(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [RawError](aembit/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](aembit/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Health

> Source: [Health](aembit/apis/health.py)

<details>
<summary><code>def get_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the health of the Aembit Cloud API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health.with_raw_response.get_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health.with_raw_response.get_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[HealthDto](aembit/models/health_dto.py), [RawError](aembit/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[HealthDto](aembit/models/health_dto.py)</code> -- API Health

**On `Failure`**: `error` is <code>[RawError](aembit/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## IntegrationApi

> Source: [IntegrationApi](aembit/apis/integration_api.py)

<details>
<summary><code>def delete_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an Integration as identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_api.with_raw_response.delete_integration(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration_api.with_raw_response.delete_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteIntegrationErrorBody](aembit/errors/delete_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIntegrationErrorBody](aembit/errors/delete_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationDto, GetIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_api.with_raw_response.get_integration(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration_api.with_raw_response.get_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[IntegrationDto](aembit/models/integration_dto.py), [GetIntegrationErrorBody](aembit/errors/get_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Integration

**On `Failure`**: `error` is <code>[GetIntegrationErrorBody](aembit/errors/get_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationDtoIntegrationListDto, GetIntegrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Integrations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_api.with_raw_response.get_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDtoIntegrationListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationsErrorBody
```

**Async**

```python
result = await async_client.integration_api.with_raw_response.get_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDtoIntegrationListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[IntegrationDtoIntegrationListDto](aembit/models/integration_dto_integration_list_dto.py), [GetIntegrationsErrorBody](aembit/errors/get_integrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationDtoIntegrationListDto](aembit/models/integration_dto_integration_list_dto.py)</code> -- Page of Integrations

**On `Failure`**: `error` is <code>[GetIntegrationsErrorBody](aembit/errors/get_integrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationDto, PatchIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch an Integration as identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_api.with_raw_response.patch_integration(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration_api.with_raw_response.patch_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[IntegrationPatchDto](aembit/models/integration_patch_dto.py) \| [IntegrationPatchDtoDict](aembit/models/integration_patch_dto.py) \| None</code> | IntegrationPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[IntegrationDto](aembit/models/integration_dto.py), [PatchIntegrationErrorBody](aembit/errors/patch_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Patched Integration

**On `Failure`**: `error` is <code>[PatchIntegrationErrorBody](aembit/errors/patch_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_integration(*, x_aembit_resource_set: UUID | None = None, body: IntegrationDto | IntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationDto, PostIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_api.with_raw_response.post_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration_api.with_raw_response.post_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[IntegrationDto](aembit/models/integration_dto.py) \| [IntegrationDtoDict](aembit/models/integration_dto.py) \| None</code> | IntegrationDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[IntegrationDto](aembit/models/integration_dto.py), [PostIntegrationErrorBody](aembit/errors/post_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Created Integration

**On `Failure`**: `error` is <code>[PostIntegrationErrorBody](aembit/errors/post_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_integration(*, x_aembit_resource_set: UUID | None = None, body: IntegrationDto | IntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationDto, PutIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_api.with_raw_response.put_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration_api.with_raw_response.put_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[IntegrationDto](aembit/models/integration_dto.py) \| [IntegrationDtoDict](aembit/models/integration_dto.py) \| None</code> | IntegrationDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[IntegrationDto](aembit/models/integration_dto.py), [PutIntegrationErrorBody](aembit/errors/put_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Updated Integration

**On `Failure`**: `error` is <code>[PutIntegrationErrorBody](aembit/errors/put_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IntegrationV2

> Source: [IntegrationV2](aembit/apis/integration_v2.py)

<details>
<summary><code>def delete_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIntegration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an Integration as identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_v2.with_raw_response.delete_integration2(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegration2ErrorBody
```

**Async**

```python
result = await async_client.integration_v2.with_raw_response.delete_integration2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteIntegration2ErrorBody](aembit/errors/delete_integration2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIntegration2ErrorBody](aembit/errors/delete_integration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2IntegrationsResponse, GetIntegration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_v2.with_raw_response.get_integration2(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegration2ErrorBody
```

**Async**

```python
result = await async_client.integration_v2.with_raw_response.get_integration2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py), [GetIntegration2ErrorBody](aembit/errors/get_integration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Integration

**On `Failure`**: `error` is <code>[GetIntegration2ErrorBody](aembit/errors/get_integration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integrations2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationV2DtoIntegrationListDto, GetIntegrations2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Integrations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_v2.with_raw_response.get_integrations2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationV2DtoIntegrationListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrations2ErrorBody
```

**Async**

```python
result = await async_client.integration_v2.with_raw_response.get_integrations2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationV2DtoIntegrationListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrations2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[IntegrationV2DtoIntegrationListDto](aembit/models/integration_v2_dto_integration_list_dto.py), [GetIntegrations2ErrorBody](aembit/errors/get_integrations2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationV2DtoIntegrationListDto](aembit/models/integration_v2_dto_integration_list_dto.py)</code> -- Page of Integrations

**On `Failure`**: `error` is <code>[GetIntegrations2ErrorBody](aembit/errors/get_integrations2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2IntegrationsResponse, PatchIntegration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch an Integration as identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_v2.with_raw_response.patch_integration2(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchIntegration2ErrorBody
```

**Async**

```python
result = await async_client.integration_v2.with_raw_response.patch_integration2(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchIntegration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Integration |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[IntegrationPatchDto](aembit/models/integration_patch_dto.py) \| [IntegrationPatchDtoDict](aembit/models/integration_patch_dto.py) \| None</code> | IntegrationPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py), [PatchIntegration2ErrorBody](aembit/errors/patch_integration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Patched Integration

**On `Failure`**: `error` is <code>[PatchIntegration2ErrorBody](aembit/errors/patch_integration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_integration2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2IntegrationsResponse, PostIntegration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_v2.with_raw_response.post_integration2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostIntegration2ErrorBody
```

**Async**

```python
result = await async_client.integration_v2.with_raw_response.post_integration2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostIntegration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ApiV2IntegrationsRequest](aembit/models/unions/api_v2_integrations_request.py) \| [ApiV2IntegrationsRequestDict](aembit/models/unions/api_v2_integrations_request.py) \| None</code> | IntegrationV2DTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py), [PostIntegration2ErrorBody](aembit/errors/post_integration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Created Integration

**On `Failure`**: `error` is <code>[PostIntegration2ErrorBody](aembit/errors/post_integration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_integration2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV2IntegrationsResponse, PutIntegration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration_v2.with_raw_response.put_integration2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegration2ErrorBody
```

**Async**

```python
result = await async_client.integration_v2.with_raw_response.put_integration2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV2IntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ApiV2IntegrationsRequest](aembit/models/unions/api_v2_integrations_request.py) \| [ApiV2IntegrationsRequestDict](aembit/models/unions/api_v2_integrations_request.py) \| None</code> | IntegrationV2DTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py), [PutIntegration2ErrorBody](aembit/errors/put_integration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Updated Integration

**On `Failure`**: `error` is <code>[PutIntegration2ErrorBody](aembit/errors/put_integration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LogStreamApi

> Source: [LogStreamApi](aembit/apis/log_stream_api.py)

<details>
<summary><code>def delete_log_stream(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Log Stream identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.delete_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.delete_log_stream(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Log Stream |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteLogStreamErrorBody](aembit/errors/delete_log_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLogStreamErrorBody](aembit/errors/delete_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_stream(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LogStreamsResponse, GetLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Log Stream identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.get_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.get_log_stream(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Log Stream |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py), [GetLogStreamErrorBody](aembit/errors/get_log_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Log Stream

**On `Failure`**: `error` is <code>[GetLogStreamErrorBody](aembit/errors/get_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_streams(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[LogStreamListDto, GetLogStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Log Streams.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.get_log_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LogStreamListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogStreamsErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.get_log_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LogStreamListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[LogStreamListDto](aembit/models/log_stream_list_dto.py), [GetLogStreamsErrorBody](aembit/errors/get_log_streams_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LogStreamListDto](aembit/models/log_stream_list_dto.py)</code> -- Page of Log Streams

**On `Failure`**: `error` is <code>[GetLogStreamsErrorBody](aembit/errors/get_log_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_log_stream(id_: UUID, *, body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LogStreamsResponse, PatchLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Log Stream identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.patch_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.patch_log_stream(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Log Stream |
| <code>body</code> | <code>[LogStreamPatchDto](aembit/models/log_stream_patch_dto.py) \| [LogStreamPatchDtoDict](aembit/models/log_stream_patch_dto.py) \| None</code> | LogStreamPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py), [PatchLogStreamErrorBody](aembit/errors/patch_log_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Patched Log Stream

**On `Failure`**: `error` is <code>[PatchLogStreamErrorBody](aembit/errors/patch_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_log_stream(*, body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LogStreamsResponse, PostLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Log Stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.post_log_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.post_log_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1LogStreamsRequest](aembit/models/unions/api_v1_log_streams_request.py) \| [ApiV1LogStreamsRequestDict](aembit/models/unions/api_v1_log_streams_request.py) \| None</code> | LogStreamDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py), [PostLogStreamErrorBody](aembit/errors/post_log_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Created Log Stream

**On `Failure`**: `error` is <code>[PostLogStreamErrorBody](aembit/errors/post_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_log_stream(*, body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LogStreamsResponse, PutLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Log Stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.put_log_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.put_log_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LogStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1LogStreamsRequest](aembit/models/unions/api_v1_log_streams_request.py) \| [ApiV1LogStreamsRequestDict](aembit/models/unions/api_v1_log_streams_request.py) \| None</code> | LogStreamDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py), [PutLogStreamErrorBody](aembit/errors/put_log_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Updated Log Stream

**On `Failure`**: `error` is <code>[PutLogStreamErrorBody](aembit/errors/put_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MfaSignOnPolicy

> Source: [MfaSignOnPolicy](aembit/apis/mfa_sign_on_policy.py)

<details>
<summary><code>def put_mfa_signon_policy(*, body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MfaSignInPolicyDto, PutMfaSignonPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a MFA SignOn Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mfa_sign_on_policy.with_raw_response.put_mfa_signon_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MfaSignInPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMfaSignonPolicyErrorBody
```

**Async**

```python
result = await async_client.mfa_sign_on_policy.with_raw_response.put_mfa_signon_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MfaSignInPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMfaSignonPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MfaSignInPolicyDto](aembit/models/mfa_sign_in_policy_dto.py) \| [MfaSignInPolicyDtoDict](aembit/models/mfa_sign_in_policy_dto.py) \| None</code> | MFASignInPolicyDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[MfaSignInPolicyDto](aembit/models/mfa_sign_in_policy_dto.py), [PutMfaSignonPolicyErrorBody](aembit/errors/put_mfa_signon_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MfaSignInPolicyDto](aembit/models/mfa_sign_in_policy_dto.py)</code> -- Updated MFA SignOn Policy

**On `Failure`**: `error` is <code>[PutMfaSignonPolicyErrorBody](aembit/errors/put_mfa_signon_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 403, 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policy

> Source: [Policy](aembit/apis/policy.py)

<details>
<summary><code>def get_compliance_settings2(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[SettingDto], GetComplianceSettings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets global compliance settings which control the rules for creating access policy and other entities

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.get_compliance_settings2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SettingDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceSettings2ErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.get_compliance_settings2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SettingDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceSettings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;list&#91;[SettingDto](aembit/models/setting_dto.py)&#93;, [GetComplianceSettings2ErrorBody](aembit/errors/get_compliance_settings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[SettingDto](aembit/models/setting_dto.py)&#93;</code> -- A list of compliance settings

**On `Failure`**: `error` is <code>[GetComplianceSettings2ErrorBody](aembit/errors/get_compliance_settings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_compliance_setting2(*, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SettingDto, UpdateComplianceSetting2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.update_compliance_setting2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SettingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComplianceSetting2ErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.update_compliance_setting2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SettingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComplianceSetting2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SettingDto](aembit/models/setting_dto.py) \| [SettingDtoDict](aembit/models/setting_dto.py) \| None</code> | SettingDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[SettingDto](aembit/models/setting_dto.py), [UpdateComplianceSetting2ErrorBody](aembit/errors/update_compliance_setting2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SettingDto](aembit/models/setting_dto.py)</code> -- Successfully updated a compliance setting

**On `Failure`**: `error` is <code>[UpdateComplianceSetting2ErrorBody](aembit/errors/update_compliance_setting2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourceSet

> Source: [ResourceSet](aembit/apis/resource_set.py)

<details>
<summary><code>def delete_resource_set_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourceSetIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Resource Set identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_set.with_raw_response.delete_resource_set_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceSetIntegrationErrorBody
```

**Async**

```python
result = await async_client.resource_set.with_raw_response.delete_resource_set_integration(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceSetIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Resource Set |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteResourceSetIntegrationErrorBody](aembit/errors/delete_resource_set_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourceSetIntegrationErrorBody](aembit/errors/delete_resource_set_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_set(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResourceSetDto, GetResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Resource Set identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_set.with_raw_response.get_resource_set(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceSetErrorBody
```

**Async**

```python
result = await async_client.resource_set.with_raw_response.get_resource_set(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Resource Set |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ResourceSetDto](aembit/models/resource_set_dto.py), [GetResourceSetErrorBody](aembit/errors/get_resource_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Resource Set

**On `Failure`**: `error` is <code>[GetResourceSetErrorBody](aembit/errors/get_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_sets(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResourceSetDtoListDto, GetResourceSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Resource Sets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_set.with_raw_response.get_resource_sets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceSetsErrorBody
```

**Async**

```python
result = await async_client.resource_set.with_raw_response.get_resource_sets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ResourceSetDtoListDto](aembit/models/resource_set_dto_list_dto.py), [GetResourceSetsErrorBody](aembit/errors/get_resource_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResourceSetDtoListDto](aembit/models/resource_set_dto_list_dto.py)</code> -- Page of Resource Sets

**On `Failure`**: `error` is <code>[GetResourceSetsErrorBody](aembit/errors/get_resource_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_resource_set(id_: UUID, *, body: ResourceSetPatchDto | ResourceSetPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResourceSetDto, PatchResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Resource Set identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_set.with_raw_response.patch_resource_set(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchResourceSetErrorBody
```

**Async**

```python
result = await async_client.resource_set.with_raw_response.patch_resource_set(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Resource Set |
| <code>body</code> | <code>[ResourceSetPatchDto](aembit/models/resource_set_patch_dto.py) \| [ResourceSetPatchDtoDict](aembit/models/resource_set_patch_dto.py) \| None</code> | ResourceSetPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ResourceSetDto](aembit/models/resource_set_dto.py), [PatchResourceSetErrorBody](aembit/errors/patch_resource_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Patched Resource Set

**On `Failure`**: `error` is <code>[PatchResourceSetErrorBody](aembit/errors/patch_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_resource_set(*, body: ResourceSetDto | ResourceSetDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResourceSetDto, PostResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Resource Set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_set.with_raw_response.post_resource_set()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostResourceSetErrorBody
```

**Async**

```python
result = await async_client.resource_set.with_raw_response.post_resource_set()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResourceSetDto](aembit/models/resource_set_dto.py) \| [ResourceSetDtoDict](aembit/models/resource_set_dto.py) \| None</code> | ResourceSetDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ResourceSetDto](aembit/models/resource_set_dto.py), [PostResourceSetErrorBody](aembit/errors/post_resource_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Created Resource Set

**On `Failure`**: `error` is <code>[PostResourceSetErrorBody](aembit/errors/post_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_set(*, body: ResourceSetDto | ResourceSetDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResourceSetDto, PutResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Resource Set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_set.with_raw_response.put_resource_set()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourceSetErrorBody
```

**Async**

```python
result = await async_client.resource_set.with_raw_response.put_resource_set()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceSetDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResourceSetDto](aembit/models/resource_set_dto.py) \| [ResourceSetDtoDict](aembit/models/resource_set_dto.py) \| None</code> | ResourceSetDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ResourceSetDto](aembit/models/resource_set_dto.py), [PutResourceSetErrorBody](aembit/errors/put_resource_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Updated Resource Set

**On `Failure`**: `error` is <code>[PutResourceSetErrorBody](aembit/errors/put_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Role

> Source: [Role](aembit/apis/role.py)

<details>
<summary><code>def delete_role(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Role identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.delete_role(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoleErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.delete_role(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Role |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteRoleErrorBody](aembit/errors/delete_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRoleErrorBody](aembit/errors/delete_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_role(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoleDto, GetRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Role identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.get_role(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoleErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.get_role(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Role |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoleDto](aembit/models/role_dto.py), [GetRoleErrorBody](aembit/errors/get_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoleDto](aembit/models/role_dto.py)</code> -- Role

**On `Failure`**: `error` is <code>[GetRoleErrorBody](aembit/errors/get_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_roles(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoleListDto, GetRolesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Roles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.get_roles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRolesErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.get_roles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRolesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoleListDto](aembit/models/role_list_dto.py), [GetRolesErrorBody](aembit/errors/get_roles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoleListDto](aembit/models/role_list_dto.py)</code> -- Page of Roles

**On `Failure`**: `error` is <code>[GetRolesErrorBody](aembit/errors/get_roles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_role(id_: UUID, *, body: RolePatchDto | RolePatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PatchRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Role identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.patch_role(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRoleErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.patch_role(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Role |
| <code>body</code> | <code>[RolePatchDto](aembit/models/role_patch_dto.py) \| [RolePatchDtoDict](aembit/models/role_patch_dto.py) \| None</code> | RolePatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [PatchRoleErrorBody](aembit/errors/patch_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PatchRoleErrorBody](aembit/errors/patch_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_role(*, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoleDto, PostRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new Role.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.post_role()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostRoleErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.post_role()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoleDto](aembit/models/role_dto.py) \| [RoleDtoDict](aembit/models/role_dto.py) \| None</code> | RoleDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoleDto](aembit/models/role_dto.py), [PostRoleErrorBody](aembit/errors/post_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoleDto](aembit/models/role_dto.py)</code> -- Created Role

**On `Failure`**: `error` is <code>[PostRoleErrorBody](aembit/errors/post_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_role(*, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoleDto, PutRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Role.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.put_role()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRoleErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.put_role()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoleDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoleDto](aembit/models/role_dto.py) \| [RoleDtoDict](aembit/models/role_dto.py) \| None</code> | RoleDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoleDto](aembit/models/role_dto.py), [PutRoleErrorBody](aembit/errors/put_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoleDto](aembit/models/role_dto.py)</code> -- Updated Role

**On `Failure`**: `error` is <code>[PutRoleErrorBody](aembit/errors/put_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Routing

> Source: [Routing](aembit/apis/routing.py)

<details>
<summary><code>def get_routing(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoutingDto, GetRoutingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Routing identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routing.with_raw_response.get_routing(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutingErrorBody
```

**Async**

```python
result = await async_client.routing.with_raw_response.get_routing(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Routing |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoutingDto](aembit/models/routing_dto.py), [GetRoutingErrorBody](aembit/errors/get_routing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Routing

**On `Failure`**: `error` is <code>[GetRoutingErrorBody](aembit/errors/get_routing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_routings(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoutingDtoListDto, GetRoutingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Routings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routing.with_raw_response.get_routings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutingsErrorBody
```

**Async**

```python
result = await async_client.routing.with_raw_response.get_routings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoutingDtoListDto](aembit/models/routing_dto_list_dto.py), [GetRoutingsErrorBody](aembit/errors/get_routings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoutingDtoListDto](aembit/models/routing_dto_list_dto.py)</code> -- Page of Routings

**On `Failure`**: `error` is <code>[GetRoutingsErrorBody](aembit/errors/get_routings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_routing(id_: UUID, *, body: RoutingPatchDto | RoutingPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoutingDto, PatchRoutingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Routing identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routing.with_raw_response.patch_routing(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRoutingErrorBody
```

**Async**

```python
result = await async_client.routing.with_raw_response.patch_routing(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRoutingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Routing |
| <code>body</code> | <code>[RoutingPatchDto](aembit/models/routing_patch_dto.py) \| [RoutingPatchDtoDict](aembit/models/routing_patch_dto.py) \| None</code> | RoutingPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoutingDto](aembit/models/routing_dto.py), [PatchRoutingErrorBody](aembit/errors/patch_routing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Patched Routing

**On `Failure`**: `error` is <code>[PatchRoutingErrorBody](aembit/errors/patch_routing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_routing(*, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoutingDto, PostRoutingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Routing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routing.with_raw_response.post_routing()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostRoutingErrorBody
```

**Async**

```python
result = await async_client.routing.with_raw_response.post_routing()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostRoutingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoutingDto](aembit/models/routing_dto.py) \| [RoutingDtoDict](aembit/models/routing_dto.py) \| None</code> | RoutingDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoutingDto](aembit/models/routing_dto.py), [PostRoutingErrorBody](aembit/errors/post_routing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Created Routing

**On `Failure`**: `error` is <code>[PostRoutingErrorBody](aembit/errors/post_routing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_routing(*, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RoutingDto, PutRoutingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Routing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routing.with_raw_response.put_routing()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRoutingErrorBody
```

**Async**

```python
result = await async_client.routing.with_raw_response.put_routing()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RoutingDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRoutingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoutingDto](aembit/models/routing_dto.py) \| [RoutingDtoDict](aembit/models/routing_dto.py) \| None</code> | RoutingDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[RoutingDto](aembit/models/routing_dto.py), [PutRoutingErrorBody](aembit/errors/put_routing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Updated Routing

**On `Failure`**: `error` is <code>[PutRoutingErrorBody](aembit/errors/put_routing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SsoIdentityProvider

> Source: [SsoIdentityProvider](aembit/apis/sso_identity_provider.py)

<details>
<summary><code>def delete_identity_provider(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a SSO Identity Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.delete_identity_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.delete_identity_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of SSO Identity Provider |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteIdentityProviderErrorBody](aembit/errors/delete_identity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIdentityProviderErrorBody](aembit/errors/delete_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_identity_provider(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1SsoIdpsResponse, GetIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a SSO Identity Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.get_identity_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.get_identity_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of SSO Identity Provider |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py), [GetIdentityProviderErrorBody](aembit/errors/get_identity_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- SSO Identity Provider

**On `Failure`**: `error` is <code>[GetIdentityProviderErrorBody](aembit/errors/get_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_identity_provider_verification(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenericResponseDto, GetIdentityProviderVerificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify the SSO Identity Provider has all necessary configuration data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.get_identity_provider_verification(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProviderVerificationErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.get_identity_provider_verification(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProviderVerificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of SSO Identity Provider |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GenericResponseDto](aembit/models/generic_response_dto.py), [GetIdentityProviderVerificationErrorBody](aembit/errors/get_identity_provider_verification_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- SSO Identity Provider verification

**On `Failure`**: `error` is <code>[GetIdentityProviderVerificationErrorBody](aembit/errors/get_identity_provider_verification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_identity_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[SsoIdentityProviderDtoListDto, GetIdentityProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of SSO Identity Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.get_identity_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SsoIdentityProviderDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProvidersErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.get_identity_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SsoIdentityProviderDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[SsoIdentityProviderDtoListDto](aembit/models/sso_identity_provider_dto_list_dto.py), [GetIdentityProvidersErrorBody](aembit/errors/get_identity_providers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SsoIdentityProviderDtoListDto](aembit/models/sso_identity_provider_dto_list_dto.py)</code> -- Page of SSO Identity Providers

**On `Failure`**: `error` is <code>[GetIdentityProvidersErrorBody](aembit/errors/get_identity_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_identity_provider(id_: UUID, *, body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1SsoIdpsResponse, PatchIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a SSO Identity Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.patch_identity_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.patch_identity_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of SSO Identity Provider |
| <code>body</code> | <code>[SsoIdentityProviderPatchDto](aembit/models/sso_identity_provider_patch_dto.py) \| [SsoIdentityProviderPatchDtoDict](aembit/models/sso_identity_provider_patch_dto.py) \| None</code> | SSOIdentityProviderPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py), [PatchIdentityProviderErrorBody](aembit/errors/patch_identity_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- Patched SSO Identity Provider

**On `Failure`**: `error` is <code>[PatchIdentityProviderErrorBody](aembit/errors/patch_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_identity_provider(*, body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1SsoIdpsResponse, PostIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a SSO Identity Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.post_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.post_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1SsoIdpsRequest](aembit/models/unions/api_v1_sso_idps_request.py) \| [ApiV1SsoIdpsRequestDict](aembit/models/unions/api_v1_sso_idps_request.py) \| None</code> | SSOIdentityProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py), [PostIdentityProviderErrorBody](aembit/errors/post_identity_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- Created SSO Identity Provider

**On `Failure`**: `error` is <code>[PostIdentityProviderErrorBody](aembit/errors/post_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_identity_provider(*, body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1SsoIdpsResponse, PutIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a SSO Identity Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_identity_provider.with_raw_response.put_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.sso_identity_provider.with_raw_response.put_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SsoIdpsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1SsoIdpsRequest](aembit/models/unions/api_v1_sso_idps_request.py) \| [ApiV1SsoIdpsRequestDict](aembit/models/unions/api_v1_sso_idps_request.py) \| None</code> | SSOIdentityProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py), [PutIdentityProviderErrorBody](aembit/errors/put_identity_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- Updated SSO Identity Provider

**On `Failure`**: `error` is <code>[PutIdentityProviderErrorBody](aembit/errors/put_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SsoSignOnPolicy

> Source: [SsoSignOnPolicy](aembit/apis/sso_sign_on_policy.py)

<details>
<summary><code>def put_sso_signon_policy(*, body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SsoSignInPolicyDto, PutSsoSignonPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a SSO SignOn Policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sso_sign_on_policy.with_raw_response.put_sso_signon_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SsoSignInPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSsoSignonPolicyErrorBody
```

**Async**

```python
result = await async_client.sso_sign_on_policy.with_raw_response.put_sso_signon_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SsoSignInPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSsoSignonPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SsoSignInPolicyDto](aembit/models/sso_sign_in_policy_dto.py) \| [SsoSignInPolicyDtoDict](aembit/models/sso_sign_in_policy_dto.py) \| None</code> | SSOSignInPolicyDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[SsoSignInPolicyDto](aembit/models/sso_sign_in_policy_dto.py), [PutSsoSignonPolicyErrorBody](aembit/errors/put_sso_signon_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SsoSignInPolicyDto](aembit/models/sso_sign_in_policy_dto.py)</code> -- Updated SSO SignOn Policy

**On `Failure`**: `error` is <code>[PutSsoSignonPolicyErrorBody](aembit/errors/put_sso_signon_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServerWorkload

> Source: [ServerWorkload](aembit/apis/server_workload.py)

<details>
<summary><code>def delete_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServerWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Server Workload identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_workload.with_raw_response.delete_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerWorkloadErrorBody
```

**Async**

```python
result = await async_client.server_workload.with_raw_response.delete_server_workload(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Server Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteServerWorkloadErrorBody](aembit/errors/delete_server_workload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServerWorkloadErrorBody](aembit/errors/delete_server_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ServerWorkloadExternalDto, GetServerWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Server Workload identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_workload.with_raw_response.get_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServerWorkloadErrorBody
```

**Async**

```python
result = await async_client.server_workload.with_raw_response.get_server_workload(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServerWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Server Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py), [GetServerWorkloadErrorBody](aembit/errors/get_server_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Server Workload

**On `Failure`**: `error` is <code>[GetServerWorkloadErrorBody](aembit/errors/get_server_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_server_workloads(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ServerWorkloadListDto, GetServerWorkloadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Server Workloads.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_workload.with_raw_response.get_server_workloads()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServerWorkloadsErrorBody
```

**Async**

```python
result = await async_client.server_workload.with_raw_response.get_server_workloads()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServerWorkloadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ServerWorkloadListDto](aembit/models/server_workload_list_dto.py), [GetServerWorkloadsErrorBody](aembit/errors/get_server_workloads_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ServerWorkloadListDto](aembit/models/server_workload_list_dto.py)</code> -- Page of Server Workloads

**On `Failure`**: `error` is <code>[GetServerWorkloadsErrorBody](aembit/errors/get_server_workloads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: EntityPatchDto | EntityPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ServerWorkloadExternalDto, PatchServerWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Server Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_workload.with_raw_response.patch_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchServerWorkloadErrorBody
```

**Async**

```python
result = await async_client.server_workload.with_raw_response.patch_server_workload(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchServerWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Server Workload |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[EntityPatchDto](aembit/models/entity_patch_dto.py) \| [EntityPatchDtoDict](aembit/models/entity_patch_dto.py) \| None</code> | EntityPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py), [PatchServerWorkloadErrorBody](aembit/errors/patch_server_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Patched Server Workload

**On `Failure`**: `error` is <code>[PatchServerWorkloadErrorBody](aembit/errors/patch_server_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_server_workload(*, x_aembit_resource_set: UUID | None = None, body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ServerWorkloadExternalDto, PostServerWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Server Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_workload.with_raw_response.post_server_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostServerWorkloadErrorBody
```

**Async**

```python
result = await async_client.server_workload.with_raw_response.post_server_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostServerWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py) \| [ServerWorkloadExternalDtoDict](aembit/models/server_workload_external_dto.py) \| None</code> | ServerWorkloadExternalDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py), [PostServerWorkloadErrorBody](aembit/errors/post_server_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Created Server Workload

**On `Failure`**: `error` is <code>[PostServerWorkloadErrorBody](aembit/errors/post_server_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_server_workload(*, x_aembit_resource_set: UUID | None = None, body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ServerWorkloadExternalDto, PutServerWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Server Workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_workload.with_raw_response.put_server_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutServerWorkloadErrorBody
```

**Async**

```python
result = await async_client.server_workload.with_raw_response.put_server_workload()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ServerWorkloadExternalDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutServerWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py) \| [ServerWorkloadExternalDtoDict](aembit/models/server_workload_external_dto.py) \| None</code> | ServerWorkloadExternalDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py), [PutServerWorkloadErrorBody](aembit/errors/put_server_workload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Updated Server Workload

**On `Failure`**: `error` is <code>[PutServerWorkloadErrorBody](aembit/errors/put_server_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SignOnPolicy

> Source: [SignOnPolicy](aembit/apis/sign_on_policy.py)

<details>
<summary><code>def get_signon_policy(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSignInPolicyDto, GetSignonPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a SignOn Policy by its name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sign_on_policy.with_raw_response.get_signon_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSignInPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSignonPolicyErrorBody
```

**Async**

```python
result = await async_client.sign_on_policy.with_raw_response.get_signon_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSignInPolicyDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSignonPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GetSignInPolicyDto](aembit/models/get_sign_in_policy_dto.py), [GetSignonPolicyErrorBody](aembit/errors/get_signon_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSignInPolicyDto](aembit/models/get_sign_in_policy_dto.py)</code> -- SignOn Policy

**On `Failure`**: `error` is <code>[GetSignonPolicyErrorBody](aembit/errors/get_signon_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StandaloneCertificateAuthority

> Source: [StandaloneCertificateAuthority](aembit/apis/standalone_certificate_authority.py)

<details>
<summary><code>def delete_standalone_certificate_authority(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteStandaloneCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Standalone Certificate Authority identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_certificate_authority.with_raw_response.delete_standalone_certificate_authority(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.standalone_certificate_authority.with_raw_response.delete_standalone_certificate_authority(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStandaloneCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Standalone Certificate Authority |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteStandaloneCertificateAuthorityErrorBody](aembit/errors/delete_standalone_certificate_authority_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteStandaloneCertificateAuthorityErrorBody](aembit/errors/delete_standalone_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_standalone_certificate_authorities(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[StandaloneCertificateResponseDtoListDto, GetStandaloneCertificateAuthoritiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Standalone Certificate Authorities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_certificate_authority.with_raw_response.get_standalone_certificate_authorities()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStandaloneCertificateAuthoritiesErrorBody
```

**Async**

```python
result = await async_client.standalone_certificate_authority.with_raw_response.get_standalone_certificate_authorities()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStandaloneCertificateAuthoritiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[StandaloneCertificateResponseDtoListDto](aembit/models/standalone_certificate_response_dto_list_dto.py), [GetStandaloneCertificateAuthoritiesErrorBody](aembit/errors/get_standalone_certificate_authorities_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StandaloneCertificateResponseDtoListDto](aembit/models/standalone_certificate_response_dto_list_dto.py)</code> -- Page of Standalone Certificate Authorities

**On `Failure`**: `error` is <code>[GetStandaloneCertificateAuthoritiesErrorBody](aembit/errors/get_standalone_certificate_authorities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_standalone_certificate_authority(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StandaloneCertificateResponseDto, GetStandaloneCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Standalone Certificate Authority identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_certificate_authority.with_raw_response.get_standalone_certificate_authority(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.standalone_certificate_authority.with_raw_response.get_standalone_certificate_authority(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStandaloneCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Standalone Certificate Authority |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py), [GetStandaloneCertificateAuthorityErrorBody](aembit/errors/get_standalone_certificate_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Standalone Certificate Authority

**On `Failure`**: `error` is <code>[GetStandaloneCertificateAuthorityErrorBody](aembit/errors/get_standalone_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_standalone_certificate_authority(id_: UUID, *, body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StandaloneCertificateResponseDto, PatchStandaloneCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Standalone Certificate Authority identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_certificate_authority.with_raw_response.patch_standalone_certificate_authority(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.standalone_certificate_authority.with_raw_response.patch_standalone_certificate_authority(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchStandaloneCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Standalone Certificate Authority |
| <code>body</code> | <code>[StandaloneCertificatePatchDto](aembit/models/standalone_certificate_patch_dto.py) \| [StandaloneCertificatePatchDtoDict](aembit/models/standalone_certificate_patch_dto.py) \| None</code> | StandaloneCertificatePatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py), [PatchStandaloneCertificateAuthorityErrorBody](aembit/errors/patch_standalone_certificate_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Patched Standalone Certificate Authority

**On `Failure`**: `error` is <code>[PatchStandaloneCertificateAuthorityErrorBody](aembit/errors/patch_standalone_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_standalone_certificate_authority(*, body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StandaloneCertificateResponseDto, PostStandaloneCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Standalone Certificate Authority.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_certificate_authority.with_raw_response.post_standalone_certificate_authority()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.standalone_certificate_authority.with_raw_response.post_standalone_certificate_authority()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostStandaloneCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StandaloneCertificateRequestDto](aembit/models/standalone_certificate_request_dto.py) \| [StandaloneCertificateRequestDtoDict](aembit/models/standalone_certificate_request_dto.py) \| None</code> | StandaloneCertificateDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py), [PostStandaloneCertificateAuthorityErrorBody](aembit/errors/post_standalone_certificate_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Created Standalone Certificate Authority

**On `Failure`**: `error` is <code>[PostStandaloneCertificateAuthorityErrorBody](aembit/errors/post_standalone_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_standalone_certificate_authority(*, body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StandaloneCertificateResponseDto, PutStandaloneCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Standalone Certificate Authority.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_certificate_authority.with_raw_response.put_standalone_certificate_authority()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.standalone_certificate_authority.with_raw_response.put_standalone_certificate_authority()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StandaloneCertificateResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutStandaloneCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StandaloneCertificateRequestDto](aembit/models/standalone_certificate_request_dto.py) \| [StandaloneCertificateRequestDtoDict](aembit/models/standalone_certificate_request_dto.py) \| None</code> | StandaloneCertificateDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py), [PutStandaloneCertificateAuthorityErrorBody](aembit/errors/put_standalone_certificate_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Updated Standalone Certificate Authority

**On `Failure`**: `error` is <code>[PutStandaloneCertificateAuthorityErrorBody](aembit/errors/put_standalone_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StandaloneTlsDecrypt

> Source: [StandaloneTlsDecrypt](aembit/apis/standalone_tls_decrypt.py)

<details>
<summary><code>def standalone_root_ca(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download the Standalone Root CA Certificate. This CA Certificate can be used for TLS verification when utilizing the Aembit TLS Decrypt feature.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.standalone_tls_decrypt.with_raw_response.standalone_root_ca(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.standalone_tls_decrypt.with_raw_response.standalone_root_ca(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Standalone Certificate Authority |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [RawError](aembit/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](aembit/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TlsDecrypt

> Source: [TlsDecrypt](aembit/apis/tls_decrypt.py)

<details>
<summary><code>def root_ca(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download the Tenant Root CA Certificate. This CA Certificate can be used for TLS verification when utilizing the Aembit TLS Decrypt feature.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tls_decrypt.with_raw_response.root_ca()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tls_decrypt.with_raw_response.root_ca()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [RawError](aembit/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](aembit/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TrustProvider

> Source: [TrustProvider](aembit/apis/trust_provider.py)

<details>
<summary><code>def delete_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTrustProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Trust Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider.with_raw_response.delete_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustProviderErrorBody
```

**Async**

```python
result = await async_client.trust_provider.with_raw_response.delete_trust_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Trust Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteTrustProviderErrorBody](aembit/errors/delete_trust_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTrustProviderErrorBody](aembit/errors/delete_trust_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderDto, GetTrustProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Trust Provider identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider.with_raw_response.get_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProviderErrorBody
```

**Async**

```python
result = await async_client.trust_provider.with_raw_response.get_trust_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Trust Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderDto](aembit/models/trust_provider_dto.py), [GetTrustProviderErrorBody](aembit/errors/get_trust_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Trust Provider

**On `Failure`**: `error` is <code>[GetTrustProviderErrorBody](aembit/errors/get_trust_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", active: bool | None = None, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderListDto, GetTrustProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Trust Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider.with_raw_response.get_trust_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProvidersErrorBody
```

**Async**

```python
result = await async_client.trust_provider.with_raw_response.get_trust_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>active</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderListDto](aembit/models/trust_provider_list_dto.py), [GetTrustProvidersErrorBody](aembit/errors/get_trust_providers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderListDto](aembit/models/trust_provider_list_dto.py)</code> -- Page of Trust Providers

**On `Failure`**: `error` is <code>[GetTrustProvidersErrorBody](aembit/errors/get_trust_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderDto, PatchTrustProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a Trust Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider.with_raw_response.patch_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchTrustProviderErrorBody
```

**Async**

```python
result = await async_client.trust_provider.with_raw_response.patch_trust_provider(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchTrustProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Trust Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[TrustProviderPatchDto](aembit/models/trust_provider_patch_dto.py) \| [TrustProviderPatchDtoDict](aembit/models/trust_provider_patch_dto.py) \| None</code> | TrustProviderPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderDto](aembit/models/trust_provider_dto.py), [PatchTrustProviderErrorBody](aembit/errors/patch_trust_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Patched Trust Provider

**On `Failure`**: `error` is <code>[PatchTrustProviderErrorBody](aembit/errors/patch_trust_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_trust_provider(*, x_aembit_resource_set: UUID | None = None, body: TrustProviderDto | TrustProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderDto, PostTrustProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Trust Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider.with_raw_response.post_trust_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostTrustProviderErrorBody
```

**Async**

```python
result = await async_client.trust_provider.with_raw_response.post_trust_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostTrustProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[TrustProviderDto](aembit/models/trust_provider_dto.py) \| [TrustProviderDtoDict](aembit/models/trust_provider_dto.py) \| None</code> | TrustProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderDto](aembit/models/trust_provider_dto.py), [PostTrustProviderErrorBody](aembit/errors/post_trust_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Created Trust Provider

**On `Failure`**: `error` is <code>[PostTrustProviderErrorBody](aembit/errors/post_trust_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_trust_provider(*, x_aembit_resource_set: UUID | None = None, body: TrustProviderDto | TrustProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderDto, PutTrustProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Trust Provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider.with_raw_response.put_trust_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTrustProviderErrorBody
```

**Async**

```python
result = await async_client.trust_provider.with_raw_response.put_trust_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTrustProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[TrustProviderDto](aembit/models/trust_provider_dto.py) \| [TrustProviderDtoDict](aembit/models/trust_provider_dto.py) \| None</code> | TrustProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderDto](aembit/models/trust_provider_dto.py), [PutTrustProviderErrorBody](aembit/errors/put_trust_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Updated Trust Provider

**On `Failure`**: `error` is <code>[PutTrustProviderErrorBody](aembit/errors/put_trust_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TrustProviderSecret

> Source: [TrustProviderSecret](aembit/apis/trust_provider_secret.py)

<details>
<summary><code>def delete_trust_provider_secret(tp_id: UUID, secret_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTrustProviderSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Trust Provider Secret identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider_secret.with_raw_response.delete_trust_provider_secret(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustProviderSecretErrorBody
```

**Async**

```python
result = await async_client.trust_provider_secret.with_raw_response.delete_trust_provider_secret(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustProviderSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tp_id</code> | <code>UUID</code> | ID of Trust Provider |
| <code>secret_id</code> | <code>UUID</code> | ID of Trust Provider Secret |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteTrustProviderSecretErrorBody](aembit/errors/delete_trust_provider_secret_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTrustProviderSecretErrorBody](aembit/errors/delete_trust_provider_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_provider_secret(tp_id: UUID, secret_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderDto, GetTrustProviderSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Trust Provider Secret identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider_secret.with_raw_response.get_trust_provider_secret(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProviderSecretErrorBody
```

**Async**

```python
result = await async_client.trust_provider_secret.with_raw_response.get_trust_provider_secret(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProviderSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tp_id</code> | <code>UUID</code> | ID of Trust Provider |
| <code>secret_id</code> | <code>UUID</code> | ID of Trust Provider Secret |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderDto](aembit/models/trust_provider_dto.py), [GetTrustProviderSecretErrorBody](aembit/errors/get_trust_provider_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Trust Provider

**On `Failure`**: `error` is <code>[GetTrustProviderSecretErrorBody](aembit/errors/get_trust_provider_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_providers_secrets(tp_id: UUID, *, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderSecretDtoListDto, GetTrustProvidersSecretsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Trust Provider Secrets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider_secret.with_raw_response.get_trust_providers_secrets(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderSecretDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProvidersSecretsErrorBody
```

**Async**

```python
result = await async_client.trust_provider_secret.with_raw_response.get_trust_providers_secrets(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderSecretDtoListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustProvidersSecretsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tp_id</code> | <code>UUID</code> | ID of Trust Provider |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderSecretDtoListDto](aembit/models/trust_provider_secret_dto_list_dto.py), [GetTrustProvidersSecretsErrorBody](aembit/errors/get_trust_providers_secrets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderSecretDtoListDto](aembit/models/trust_provider_secret_dto_list_dto.py)</code> -- Page of Trust Providers Secrets

**On `Failure`**: `error` is <code>[GetTrustProvidersSecretsErrorBody](aembit/errors/get_trust_providers_secrets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_trust_provider_secret(tp_id: UUID, *, x_aembit_resource_set: UUID | None = None, body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustProviderSecretDto, PostTrustProviderSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Trust Provider Secret.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_provider_secret.with_raw_response.post_trust_provider_secret(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderSecretDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostTrustProviderSecretErrorBody
```

**Async**

```python
result = await async_client.trust_provider_secret.with_raw_response.post_trust_provider_secret(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustProviderSecretDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostTrustProviderSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tp_id</code> | <code>UUID</code> | ID of Trust Provider |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[TrustProviderSecretSlimDto](aembit/models/trust_provider_secret_slim_dto.py) \| [TrustProviderSecretSlimDtoDict](aembit/models/trust_provider_secret_slim_dto.py) \| None</code> | TrustProviderDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[TrustProviderSecretDto](aembit/models/trust_provider_secret_dto.py), [PostTrustProviderSecretErrorBody](aembit/errors/post_trust_provider_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustProviderSecretDto](aembit/models/trust_provider_secret_dto.py)</code> -- Created Trust Provider Secret

**On `Failure`**: `error` is <code>[PostTrustProviderSecretErrorBody](aembit/errors/post_trust_provider_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## User

> Source: [User](aembit/apis/user.py)

<details>
<summary><code>def delete_user(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a User identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.delete_user(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.delete_user(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of User |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;None, [DeleteUserErrorBody](aembit/errors/delete_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserErrorBody](aembit/errors/delete_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UserDto, GetUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a User identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.get_user(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.get_user(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of User |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[UserDto](aembit/models/user_dto.py), [GetUserErrorBody](aembit/errors/get_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UserDto](aembit/models/user_dto.py)</code> -- User

**On `Failure`**: `error` is <code>[GetUserErrorBody](aembit/errors/get_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_users(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[UserListDto, GetUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.get_users()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsersErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.get_users()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>group_by</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[UserListDto](aembit/models/user_list_dto.py), [GetUsersErrorBody](aembit/errors/get_users_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UserListDto](aembit/models/user_list_dto.py)</code> -- Page of Users

**On `Failure`**: `error` is <code>[GetUsersErrorBody](aembit/errors/get_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_user(id_: UUID, *, body: UserPatchDto | UserPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UserDto, PatchUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Patch a User identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.patch_user(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.patch_user(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of User |
| <code>body</code> | <code>[UserPatchDto](aembit/models/user_patch_dto.py) \| [UserPatchDtoDict](aembit/models/user_patch_dto.py) \| None</code> | UserPatchDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[UserDto](aembit/models/user_dto.py), [PatchUserErrorBody](aembit/errors/patch_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UserDto](aembit/models/user_dto.py)</code> -- Patched User

**On `Failure`**: `error` is <code>[PatchUserErrorBody](aembit/errors/patch_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_user(*, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UserDto, PostUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a User.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.post_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.post_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserDto](aembit/models/user_dto.py) \| [UserDtoDict](aembit/models/user_dto.py) \| None</code> | UserDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[UserDto](aembit/models/user_dto.py), [PostUserErrorBody](aembit/errors/post_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UserDto](aembit/models/user_dto.py)</code> -- Created User

**On `Failure`**: `error` is <code>[PostUserErrorBody](aembit/errors/post_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_user_unlock(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenericResponseDto, PostUserUnlockErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unlock a User identified by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.post_user_unlock(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostUserUnlockErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.post_user_unlock(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenericResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostUserUnlockErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of User |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[GenericResponseDto](aembit/models/generic_response_dto.py), [PostUserUnlockErrorBody](aembit/errors/post_user_unlock_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- Successfully unlocked User

**On `Failure`**: `error` is <code>[PostUserUnlockErrorBody](aembit/errors/post_user_unlock_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_user(id_: str, *, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UserDto, PutUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a User.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.put_user("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.put_user("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[UserDto](aembit/models/user_dto.py) \| [UserDtoDict](aembit/models/user_dto.py) \| None</code> | UserDTO<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[UserDto](aembit/models/user_dto.py), [PutUserErrorBody](aembit/errors/put_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UserDto](aembit/models/user_dto.py)</code> -- User

**On `Failure`**: `error` is <code>[PutUserErrorBody](aembit/errors/put_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WorkloadEvent

> Source: [WorkloadEvent](aembit/apis/workload_event.py)

<details>
<summary><code>def get_workload_event(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventDto, GetWorkloadEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Workload Event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_event.with_raw_response.get_workload_event(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkloadEventErrorBody
```

**Async**

```python
result = await async_client.workload_event.with_raw_response.get_workload_event(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkloadEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | ID of Workload Event |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[EventDto](aembit/models/event_dto.py), [GetWorkloadEventErrorBody](aembit/errors/get_workload_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventDto](aembit/models/event_dto.py)</code> -- Workload Event

**On `Failure`**: `error` is <code>[GetWorkloadEventErrorBody](aembit/errors/get_workload_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workload_events(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_hours: int | None = 24, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, application_protocol: str | None = "", severity: str | None = "", source_workload: list[UUID] | None = None, target_workload: list[UUID] | None = None, user_id: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventListDto, GetWorkloadEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a page of Workload Events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_event.with_raw_response.get_workload_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkloadEventsErrorBody
```

**Async**

```python
result = await async_client.workload_event.with_raw_response.get_workload_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkloadEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>order</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>span_last_minutes</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>span_last_hours</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>24</code> |
| <code>start_date</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>application_protocol</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>severity</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>source_workload</code> | <code>list&#91;UUID&#93; \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>target_workload</code> | <code>list&#91;UUID&#93; \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>user_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>x_aembit_resource_set</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aembit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aembit/core/results.py)&#91;[EventListDto](aembit/models/event_list_dto.py), [GetWorkloadEventsErrorBody](aembit/errors/get_workload_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventListDto](aembit/models/event_list_dto.py)</code> -- Page of Workload Events

**On `Failure`**: `error` is <code>[GetWorkloadEventsErrorBody](aembit/errors/get_workload_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](aembit/core/results.py)</code> |
| 500 | <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> |
| anything unmapped | <code>[RawError](aembit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

