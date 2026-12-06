# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AembitClient](aembit/client.py)

## AccessAuthorizationEvent

> Source: [AccessAuthorizationEvent](aembit/apis/access_authorization_event.py)

<details>
<summary><code>def get_access_authorization_event(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AuthorizationEventDto</code></summary>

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
try:
    response = client.access_authorization_event.get_access_authorization_event(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type AuthorizationEventDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessAuthorizationEventErrorBody
```

**Async**

```python
try:
    response = await async_client.access_authorization_event.get_access_authorization_event(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type AuthorizationEventDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessAuthorizationEventErrorBody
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

**OnSuccess**: <code>[AuthorizationEventDto](aembit/models/authorization_event_dto.py)</code> -- Access Authorization Event

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessAuthorizationEventErrorBody](aembit/errors/get_access_authorization_event_error.py)&#93;</code>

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
<summary><code>def get_access_authorization_events(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_hours: int | None = 24, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, severity: str | None = "", event_type: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AuthorizationEventListDto</code></summary>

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
try:
    response = client.access_authorization_event.get_access_authorization_events()
    # TODO: Handle 'response' of type AuthorizationEventListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessAuthorizationEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.access_authorization_event.get_access_authorization_events()
    # TODO: Handle 'response' of type AuthorizationEventListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessAuthorizationEventsErrorBody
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

**OnSuccess**: <code>[AuthorizationEventListDto](aembit/models/authorization_event_list_dto.py)</code> -- Page of Access Authorization Events

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessAuthorizationEventsErrorBody](aembit/errors/get_access_authorization_events_error.py)&#93;</code>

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
<summary><code>def delete_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_condition_api.delete_access_condition(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessConditionErrorBody
```

**Async**

```python
try:
    await async_client.access_condition_api.delete_access_condition(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessConditionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteAccessConditionErrorBody](aembit/errors/delete_access_condition_error.py)&#93;</code>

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
<summary><code>def get_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AccessConditionDto</code></summary>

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
try:
    response = client.access_condition_api.get_access_condition(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessConditionErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_api.get_access_condition(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessConditionErrorBody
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

**OnSuccess**: <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessConditionErrorBody](aembit/errors/get_access_condition_error.py)&#93;</code>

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
<summary><code>def get_access_conditions(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AccessConditionDtoAccessConditionListDto</code></summary>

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
try:
    response = client.access_condition_api.get_access_conditions()
    # TODO: Handle 'response' of type AccessConditionDtoAccessConditionListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessConditionsErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_api.get_access_conditions()
    # TODO: Handle 'response' of type AccessConditionDtoAccessConditionListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessConditionsErrorBody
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

**OnSuccess**: <code>[AccessConditionDtoAccessConditionListDto](aembit/models/access_condition_dto_access_condition_list_dto.py)</code> -- Page of Access Conditions

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessConditionsErrorBody](aembit/errors/get_access_conditions_error.py)&#93;</code>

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
<summary><code>def patch_access_condition(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccessConditionDto</code></summary>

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
try:
    response = client.access_condition_api.patch_access_condition(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessConditionErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_api.patch_access_condition(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessConditionErrorBody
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

**OnSuccess**: <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Successfully updated Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchAccessConditionErrorBody](aembit/errors/patch_access_condition_error.py)&#93;</code>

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
<summary><code>def post_access_condition(*, x_aembit_resource_set: UUID | None = None, body: AccessConditionDto | AccessConditionDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccessConditionDto</code></summary>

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
try:
    response = client.access_condition_api.post_access_condition()
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessConditionErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_api.post_access_condition()
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessConditionErrorBody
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

**OnSuccess**: <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Successfully created Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAccessConditionErrorBody](aembit/errors/post_access_condition_error.py)&#93;</code>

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
<summary><code>def put_access_condition(*, x_aembit_resource_set: UUID | None = None, body: AccessConditionDto | AccessConditionDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccessConditionDto</code></summary>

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
try:
    response = client.access_condition_api.put_access_condition()
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessConditionErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_api.put_access_condition()
    # TODO: Handle 'response' of type AccessConditionDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessConditionErrorBody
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

**OnSuccess**: <code>[AccessConditionDto](aembit/models/access_condition_dto.py)</code> -- Successfully updated Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutAccessConditionErrorBody](aembit/errors/put_access_condition_error.py)&#93;</code>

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
<summary><code>def delete_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_condition_v2.delete_access_condition2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessCondition2ErrorBody
```

**Async**

```python
try:
    await async_client.access_condition_v2.delete_access_condition2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessCondition2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteAccessCondition2ErrorBody](aembit/errors/delete_access_condition2_error.py)&#93;</code>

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
<summary><code>def get_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2AccessConditionsResponse</code></summary>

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
try:
    response = client.access_condition_v2.get_access_condition2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessCondition2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_v2.get_access_condition2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessCondition2ErrorBody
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

**OnSuccess**: <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessCondition2ErrorBody](aembit/errors/get_access_condition2_error.py)&#93;</code>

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
<summary><code>def get_access_conditions2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AccessConditionV2DtoAccessConditionListDto</code></summary>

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
try:
    response = client.access_condition_v2.get_access_conditions2()
    # TODO: Handle 'response' of type AccessConditionV2DtoAccessConditionListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessConditions2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_v2.get_access_conditions2()
    # TODO: Handle 'response' of type AccessConditionV2DtoAccessConditionListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessConditions2ErrorBody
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

**OnSuccess**: <code>[AccessConditionV2DtoAccessConditionListDto](aembit/models/access_condition_v2_dto_access_condition_list_dto.py)</code> -- Page of Access Conditions

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessConditions2ErrorBody](aembit/errors/get_access_conditions2_error.py)&#93;</code>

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
<summary><code>def patch_access_condition2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: AccessConditionPatchDto | AccessConditionPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2AccessConditionsResponse</code></summary>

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
try:
    response = client.access_condition_v2.patch_access_condition2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessCondition2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_v2.patch_access_condition2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessCondition2ErrorBody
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

**OnSuccess**: <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Successfully updated Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchAccessCondition2ErrorBody](aembit/errors/patch_access_condition2_error.py)&#93;</code>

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
<summary><code>def post_access_condition2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2AccessConditionsResponse</code></summary>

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
try:
    response = client.access_condition_v2.post_access_condition2()
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessCondition2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_v2.post_access_condition2()
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessCondition2ErrorBody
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

**OnSuccess**: <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Successfully created Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAccessCondition2ErrorBody](aembit/errors/post_access_condition2_error.py)&#93;</code>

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
<summary><code>def put_access_condition2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2AccessConditionsRequest | ApiV2AccessConditionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2AccessConditionsResponse</code></summary>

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
try:
    response = client.access_condition_v2.put_access_condition2()
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessCondition2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_condition_v2.put_access_condition2()
    # TODO: Handle 'response' of type ApiV2AccessConditionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessCondition2ErrorBody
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

**OnSuccess**: <code>[ApiV2AccessConditionsResponse](aembit/models/unions/api_v2_access_conditions_response.py)</code> -- Successfully updated Access Condition

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutAccessCondition2ErrorBody](aembit/errors/put_access_condition2_error.py)&#93;</code>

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
<summary><code>def delete_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy_deprecated.delete_access_policy(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessPolicyErrorBody
```

**Async**

```python
try:
    await async_client.access_policy_deprecated.delete_access_policy(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteAccessPolicyErrorBody](aembit/errors/delete_access_policy_error.py)&#93;</code>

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
<summary><code>def get_access_policies(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> PolicyListDto</code></summary>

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
try:
    response = client.access_policy_deprecated.get_access_policies()
    # TODO: Handle 'response' of type PolicyListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPoliciesErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_deprecated.get_access_policies()
    # TODO: Handle 'response' of type PolicyListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPoliciesErrorBody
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

**OnSuccess**: <code>[PolicyListDto](aembit/models/policy_list_dto.py)</code> -- Page of Access Policies

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPoliciesErrorBody](aembit/errors/get_access_policies_error.py)&#93;</code>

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
<summary><code>def get_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> PolicyExternalDto</code></summary>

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
try:
    response = client.access_policy_deprecated.get_access_policy(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PolicyExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_deprecated.get_access_policy(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyErrorBody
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

**OnSuccess**: <code>[PolicyExternalDto](aembit/models/policy_external_dto.py)</code> -- Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPolicyErrorBody](aembit/errors/get_access_policy_error.py)&#93;</code>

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
<summary><code>def get_access_policy_by_workloads(client_workload_id: UUID, server_workload_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> PolicyExternalDto</code></summary>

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
try:
    response = client.access_policy_deprecated.get_access_policy_by_workloads(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyByWorkloadsErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_deprecated.get_access_policy_by_workloads(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyByWorkloadsErrorBody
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

**OnSuccess**: <code>[PolicyExternalDto](aembit/models/policy_external_dto.py)</code> -- Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPolicyByWorkloadsErrorBody](aembit/errors/get_access_policy_by_workloads_error.py)&#93;</code>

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
<summary><code>def patch_access_policy(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: PolicyPatchDto | PolicyPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PolicyDto</code></summary>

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
try:
    response = client.access_policy_deprecated.patch_access_policy(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_deprecated.patch_access_policy(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessPolicyErrorBody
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

**OnSuccess**: <code>[PolicyDto](aembit/models/policy_dto.py)</code> -- Patched Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchAccessPolicyErrorBody](aembit/errors/patch_access_policy_error.py)&#93;</code>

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
<summary><code>def post_access_policy(*, x_aembit_resource_set: UUID | None = None, body: PolicyDto | PolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PolicyDto</code></summary>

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
try:
    response = client.access_policy_deprecated.post_access_policy()
    # TODO: Handle 'response' of type PolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_deprecated.post_access_policy()
    # TODO: Handle 'response' of type PolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyErrorBody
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

**OnSuccess**: <code>[PolicyDto](aembit/models/policy_dto.py)</code> -- Created Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAccessPolicyErrorBody](aembit/errors/post_access_policy_error.py)&#93;</code>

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
<summary><code>def post_access_policy_note(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: PolicyNoteDto | PolicyNoteDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy_deprecated.post_access_policy_note(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyNoteErrorBody
```

**Async**

```python
try:
    await async_client.access_policy_deprecated.post_access_policy_note(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyNoteErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAccessPolicyNoteErrorBody](aembit/errors/post_access_policy_note_error.py)&#93;</code>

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
<summary><code>def put_access_policy(*, x_aembit_resource_set: UUID | None = None, body: PolicyDto | PolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PolicyDto</code></summary>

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
try:
    response = client.access_policy_deprecated.put_access_policy()
    # TODO: Handle 'response' of type PolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_deprecated.put_access_policy()
    # TODO: Handle 'response' of type PolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessPolicyErrorBody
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

**OnSuccess**: <code>[PolicyDto](aembit/models/policy_dto.py)</code> -- Updated Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutAccessPolicyErrorBody](aembit/errors/put_access_policy_error.py)&#93;</code>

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
<summary><code>def delete_access_policy_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy_v2.delete_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessPolicyV2ErrorBody
```

**Async**

```python
try:
    await async_client.access_policy_v2.delete_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessPolicyV2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteAccessPolicyV2ErrorBody](aembit/errors/delete_access_policy_v2_error.py)&#93;</code>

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
<summary><code>def get_access_policies_v2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "ModifiedAt desc", group_by: str | None = "", query: str | None = "", request_options: RequestOptionsOrDict | None = None) -> GetPolicyDtoListDto</code></summary>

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
try:
    response = client.access_policy_v2.get_access_policies_v2()
    # TODO: Handle 'response' of type GetPolicyDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPoliciesV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.get_access_policies_v2()
    # TODO: Handle 'response' of type GetPolicyDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPoliciesV2ErrorBody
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

**OnSuccess**: <code>[GetPolicyDtoListDto](aembit/models/get_policy_dto_list_dto.py)</code> -- Page of Access Policies

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPoliciesV2ErrorBody](aembit/errors/get_access_policies_v2_error.py)&#93;</code>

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
<summary><code>def get_access_policy_by_workloads_v2(client_workload_id: UUID, server_workload_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> GetPolicyDto</code></summary>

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
try:
    response = client.access_policy_v2.get_access_policy_by_workloads_v2(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GetPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyByWorkloadsV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.get_access_policy_by_workloads_v2(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GetPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyByWorkloadsV2ErrorBody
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

**OnSuccess**: <code>[GetPolicyDto](aembit/models/get_policy_dto.py)</code> -- Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPolicyByWorkloadsV2ErrorBody](aembit/errors/get_access_policy_by_workloads_v2_error.py)&#93;</code>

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
<summary><code>def get_access_policy_credential_mappings_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> PolicyNoteDtoListDto</code></summary>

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
try:
    response = client.access_policy_v2.get_access_policy_credential_mappings_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyNoteDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyCredentialMappingsV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.get_access_policy_credential_mappings_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyNoteDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyCredentialMappingsV2ErrorBody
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

**OnSuccess**: <code>[PolicyNoteDtoListDto](aembit/models/policy_note_dto_list_dto.py)</code> -- Page of Credential Mappings

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPolicyCredentialMappingsV2ErrorBody](aembit/errors/get_access_policy_credential_mappings_v2_error.py)&#93;</code>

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
<summary><code>def get_access_policy_notes_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> PolicyNoteDtoListDto</code></summary>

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
try:
    response = client.access_policy_v2.get_access_policy_notes_v2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PolicyNoteDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyNotesV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.get_access_policy_notes_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PolicyNoteDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyNotesV2ErrorBody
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

**OnSuccess**: <code>[PolicyNoteDtoListDto](aembit/models/policy_note_dto_list_dto.py)</code> -- Page of Access Policy Notes

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPolicyNotesV2ErrorBody](aembit/errors/get_access_policy_notes_v2_error.py)&#93;</code>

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
<summary><code>def get_access_policy_v2(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> GetPolicyDto</code></summary>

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
try:
    response = client.access_policy_v2.get_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type GetPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.get_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type GetPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyV2ErrorBody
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

**OnSuccess**: <code>[GetPolicyDto](aembit/models/get_policy_dto.py)</code> -- Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAccessPolicyV2ErrorBody](aembit/errors/get_access_policy_v2_error.py)&#93;</code>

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
<summary><code>def patch_access_policy_v2(id_: UUID, *, body: PatchPolicyV2Dto | PatchPolicyV2DtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePolicyDto</code></summary>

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
try:
    response = client.access_policy_v2.patch_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type CreatePolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessPolicyV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.patch_access_policy_v2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type CreatePolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAccessPolicyV2ErrorBody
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

**OnSuccess**: <code>[CreatePolicyDto](aembit/models/create_policy_dto.py)</code> -- Patched Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchAccessPolicyV2ErrorBody](aembit/errors/patch_access_policy_v2_error.py)&#93;</code>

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
<summary><code>def post_access_policy_note_v2(id_: UUID, *, body: PolicyNoteDto | PolicyNoteDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy_v2.post_access_policy_note_v2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyNoteV2ErrorBody
```

**Async**

```python
try:
    await async_client.access_policy_v2.post_access_policy_note_v2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyNoteV2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAccessPolicyNoteV2ErrorBody](aembit/errors/post_access_policy_note_v2_error.py)&#93;</code>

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
<summary><code>def post_access_policy_v2(*, body: CreatePolicyDto | CreatePolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePolicyDto</code></summary>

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
try:
    response = client.access_policy_v2.post_access_policy_v2()
    # TODO: Handle 'response' of type CreatePolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.post_access_policy_v2()
    # TODO: Handle 'response' of type CreatePolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAccessPolicyV2ErrorBody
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

**OnSuccess**: <code>[CreatePolicyDto](aembit/models/create_policy_dto.py)</code> -- Created Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAccessPolicyV2ErrorBody](aembit/errors/post_access_policy_v2_error.py)&#93;</code>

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
<summary><code>def put_access_policy_v2(*, body: CreatePolicyDto | CreatePolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePolicyDto</code></summary>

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
try:
    response = client.access_policy_v2.put_access_policy_v2()
    # TODO: Handle 'response' of type CreatePolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessPolicyV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.access_policy_v2.put_access_policy_v2()
    # TODO: Handle 'response' of type CreatePolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAccessPolicyV2ErrorBody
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

**OnSuccess**: <code>[CreatePolicyDto](aembit/models/create_policy_dto.py)</code> -- Updated Access Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutAccessPolicyV2ErrorBody](aembit/errors/put_access_policy_v2_error.py)&#93;</code>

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
<summary><code>def delete_agent_controller(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.agent_controller.delete_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAgentControllerErrorBody
```

**Async**

```python
try:
    await async_client.agent_controller.delete_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAgentControllerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteAgentControllerErrorBody](aembit/errors/delete_agent_controller_error.py)&#93;</code>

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
<summary><code>def get_agent_controller(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> AgentControllerDto</code></summary>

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
try:
    response = client.agent_controller.get_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentControllerErrorBody
```

**Async**

```python
try:
    response = await async_client.agent_controller.get_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentControllerErrorBody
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

**OnSuccess**: <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Agent Controller

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAgentControllerErrorBody](aembit/errors/get_agent_controller_error.py)&#93;</code>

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
<summary><code>def get_agent_controllers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", check_tls_type: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> AgentControllerListDto</code></summary>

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
try:
    response = client.agent_controller.get_agent_controllers()
    # TODO: Handle 'response' of type AgentControllerListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentControllersErrorBody
```

**Async**

```python
try:
    response = await async_client.agent_controller.get_agent_controllers()
    # TODO: Handle 'response' of type AgentControllerListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentControllersErrorBody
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

**OnSuccess**: <code>[AgentControllerListDto](aembit/models/agent_controller_list_dto.py)</code> -- Page of Agent Controllers

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAgentControllersErrorBody](aembit/errors/get_agent_controllers_error.py)&#93;</code>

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
<summary><code>def patch_agent_controller(id_: UUID, *, body: AgentControllerPatchDto | AgentControllerPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AgentControllerDto</code></summary>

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
try:
    response = client.agent_controller.patch_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAgentControllerErrorBody
```

**Async**

```python
try:
    response = await async_client.agent_controller.patch_agent_controller(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAgentControllerErrorBody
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

**OnSuccess**: <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Patched Agent Controller

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchAgentControllerErrorBody](aembit/errors/patch_agent_controller_error.py)&#93;</code>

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
<summary><code>def post_agent_controller(*, body: AgentControllerDto | AgentControllerDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AgentControllerDto</code></summary>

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
try:
    response = client.agent_controller.post_agent_controller()
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAgentControllerErrorBody
```

**Async**

```python
try:
    response = await async_client.agent_controller.post_agent_controller()
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAgentControllerErrorBody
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

**OnSuccess**: <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Created Agent Controller

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAgentControllerErrorBody](aembit/errors/post_agent_controller_error.py)&#93;</code>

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
<summary><code>def post_agent_controller_device_code(agent_controller_external_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> AgentControllerDeviceCodeDto</code></summary>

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
try:
    response = client.agent_controller.post_agent_controller_device_code(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AgentControllerDeviceCodeDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAgentControllerDeviceCodeErrorBody
```

**Async**

```python
try:
    response = await async_client.agent_controller.post_agent_controller_device_code(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type AgentControllerDeviceCodeDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAgentControllerDeviceCodeErrorBody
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

**OnSuccess**: <code>[AgentControllerDeviceCodeDto](aembit/models/agent_controller_device_code_dto.py)</code> -- Agent Controller Device Code

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostAgentControllerDeviceCodeErrorBody](aembit/errors/post_agent_controller_device_code_error.py)&#93;</code>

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
<summary><code>def put_agent_controller(*, body: AgentControllerDto | AgentControllerDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AgentControllerDto</code></summary>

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
try:
    response = client.agent_controller.put_agent_controller()
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAgentControllerErrorBody
```

**Async**

```python
try:
    response = await async_client.agent_controller.put_agent_controller()
    # TODO: Handle 'response' of type AgentControllerDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAgentControllerErrorBody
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

**OnSuccess**: <code>[AgentControllerDto](aembit/models/agent_controller_dto.py)</code> -- Updated Agent Controller

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutAgentControllerErrorBody](aembit/errors/put_agent_controller_error.py)&#93;</code>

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
<summary><code>def get_audit_log(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AuditLogDto</code></summary>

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
try:
    response = client.audit_log.get_audit_log(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AuditLogDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAuditLogErrorBody
```

**Async**

```python
try:
    response = await async_client.audit_log.get_audit_log(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AuditLogDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAuditLogErrorBody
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

**OnSuccess**: <code>[AuditLogDto](aembit/models/audit_log_dto.py)</code> -- Audit Log

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAuditLogErrorBody](aembit/errors/get_audit_log_error.py)&#93;</code>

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
<summary><code>def get_audit_logs(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_days: int | None = 30, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, category: str | None = "", severity: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> AuditLogListDto</code></summary>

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
try:
    response = client.audit_log.get_audit_logs()
    # TODO: Handle 'response' of type AuditLogListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAuditLogsErrorBody
```

**Async**

```python
try:
    response = await async_client.audit_log.get_audit_logs()
    # TODO: Handle 'response' of type AuditLogListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAuditLogsErrorBody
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

**OnSuccess**: <code>[AuditLogListDto](aembit/models/audit_log_list_dto.py)</code> -- Page of Audit Logs

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetAuditLogsErrorBody](aembit/errors/get_audit_logs_error.py)&#93;</code>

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
<summary><code>def edge_api_auth(*, x_aembit_resource_set: UUID | None = None, body: AuthRequest | AuthRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TokenDto</code></summary>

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
try:
    response = client.auth_api.edge_api_auth()
    # TODO: Handle 'response' of type TokenDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EdgeApiAuthErrorBody
```

**Async**

```python
try:
    response = await async_client.auth_api.edge_api_auth()
    # TODO: Handle 'response' of type TokenDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EdgeApiAuthErrorBody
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

**OnSuccess**: <code>[TokenDto](aembit/models/token_dto.py)</code> -- Successfully retrieved access token

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[EdgeApiAuthErrorBody](aembit/errors/edge_api_auth_error.py)&#93;</code>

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
<summary><code>def delete_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.client_workload.delete_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClientWorkloadErrorBody
```

**Async**

```python
try:
    await async_client.client_workload.delete_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClientWorkloadErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteClientWorkloadErrorBody](aembit/errors/delete_client_workload_error.py)&#93;</code>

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
<summary><code>def get_client_identifiers(*, request_options: RequestOptionsOrDict | None = None) -> list[ClientIdentifierExternalDto]</code></summary>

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
try:
    response = client.client_workload.get_client_identifiers()
    # TODO: Handle 'response' of type list[ClientIdentifierExternalDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClientIdentifiersErrorBody
```

**Async**

```python
try:
    response = await async_client.client_workload.get_client_identifiers()
    # TODO: Handle 'response' of type list[ClientIdentifierExternalDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClientIdentifiersErrorBody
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

**OnSuccess**: <code>list&#91;[ClientIdentifierExternalDto](aembit/models/client_identifier_external_dto.py)&#93;</code> -- Client Identifiers

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetClientIdentifiersErrorBody](aembit/errors/get_client_identifiers_error.py)&#93;</code>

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
<summary><code>def get_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ClientWorkloadExternalDto</code></summary>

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
try:
    response = client.client_workload.get_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClientWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.client_workload.get_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClientWorkloadErrorBody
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

**OnSuccess**: <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Client Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetClientWorkloadErrorBody](aembit/errors/get_client_workload_error.py)&#93;</code>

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
<summary><code>def get_client_workloads(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ClientWorkloadListDto</code></summary>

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
try:
    response = client.client_workload.get_client_workloads()
    # TODO: Handle 'response' of type ClientWorkloadListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClientWorkloadsErrorBody
```

**Async**

```python
try:
    response = await async_client.client_workload.get_client_workloads()
    # TODO: Handle 'response' of type ClientWorkloadListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClientWorkloadsErrorBody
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

**OnSuccess**: <code>[ClientWorkloadListDto](aembit/models/client_workload_list_dto.py)</code> -- Page of Client Workloads

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetClientWorkloadsErrorBody](aembit/errors/get_client_workloads_error.py)&#93;</code>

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
<summary><code>def patch_client_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadPatchDto | ClientWorkloadPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ClientWorkloadExternalDto</code></summary>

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
try:
    response = client.client_workload.patch_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchClientWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.client_workload.patch_client_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchClientWorkloadErrorBody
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

**OnSuccess**: <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Patched Client Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchClientWorkloadErrorBody](aembit/errors/patch_client_workload_error.py)&#93;</code>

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
<summary><code>def post_client_workload(*, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ClientWorkloadExternalDto</code></summary>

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
try:
    response = client.client_workload.post_client_workload()
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostClientWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.client_workload.post_client_workload()
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostClientWorkloadErrorBody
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

**OnSuccess**: <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Created Client Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostClientWorkloadErrorBody](aembit/errors/post_client_workload_error.py)&#93;</code>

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
<summary><code>def put_client_workload(*, x_aembit_resource_set: UUID | None = None, body: ClientWorkloadExternalDto | ClientWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ClientWorkloadExternalDto</code></summary>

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
try:
    response = client.client_workload.put_client_workload()
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutClientWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.client_workload.put_client_workload()
    # TODO: Handle 'response' of type ClientWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutClientWorkloadErrorBody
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

**OnSuccess**: <code>[ClientWorkloadExternalDto](aembit/models/client_workload_external_dto.py)</code> -- Updated Client Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutClientWorkloadErrorBody](aembit/errors/put_client_workload_error.py)&#93;</code>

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
<summary><code>def get_compliance_settings(*, request_options: RequestOptionsOrDict | None = None) -> list[SettingDto]</code></summary>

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
try:
    response = client.compliance.get_compliance_settings()
    # TODO: Handle 'response' of type list[SettingDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComplianceSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.compliance.get_compliance_settings()
    # TODO: Handle 'response' of type list[SettingDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComplianceSettingsErrorBody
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

**OnSuccess**: <code>list&#91;[SettingDto](aembit/models/setting_dto.py)&#93;</code> -- A list of compliance settings

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetComplianceSettingsErrorBody](aembit/errors/get_compliance_settings_error.py)&#93;</code>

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
<summary><code>def update_compliance_setting(*, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SettingDto</code></summary>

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
try:
    response = client.compliance.update_compliance_setting()
    # TODO: Handle 'response' of type SettingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateComplianceSettingErrorBody
```

**Async**

```python
try:
    response = await async_client.compliance.update_compliance_setting()
    # TODO: Handle 'response' of type SettingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateComplianceSettingErrorBody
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

**OnSuccess**: <code>[SettingDto](aembit/models/setting_dto.py)</code> -- Successfully updated a compliance setting

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[UpdateComplianceSettingErrorBody](aembit/errors/update_compliance_setting_error.py)&#93;</code>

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
<summary><code>def delete_content_security(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.content_security_api.delete_content_security(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContentSecurityErrorBody
```

**Async**

```python
try:
    await async_client.content_security_api.delete_content_security(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContentSecurityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteContentSecurityErrorBody](aembit/errors/delete_content_security_error.py)&#93;</code>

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
<summary><code>def get_content_security(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1ContentSecurityResponse</code></summary>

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
try:
    response = client.content_security_api.get_content_security(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContentSecurityErrorBody
```

**Async**

```python
try:
    response = await async_client.content_security_api.get_content_security(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContentSecurityErrorBody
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

**OnSuccess**: <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Content Security

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetContentSecurityErrorBody](aembit/errors/get_content_security_error.py)&#93;</code>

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
<summary><code>def get_content_security_list(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ContentSecurityDtoListDto</code></summary>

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
try:
    response = client.content_security_api.get_content_security_list()
    # TODO: Handle 'response' of type ContentSecurityDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContentSecurityListErrorBody
```

**Async**

```python
try:
    response = await async_client.content_security_api.get_content_security_list()
    # TODO: Handle 'response' of type ContentSecurityDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContentSecurityListErrorBody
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

**OnSuccess**: <code>[ContentSecurityDtoListDto](aembit/models/content_security_dto_list_dto.py)</code> -- Page of Content Security

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetContentSecurityListErrorBody](aembit/errors/get_content_security_list_error.py)&#93;</code>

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
<summary><code>def patch_content_security(id_: UUID, *, body: ContentSecurityPatchDto | ContentSecurityPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1ContentSecurityResponse</code></summary>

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
try:
    response = client.content_security_api.patch_content_security(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchContentSecurityErrorBody
```

**Async**

```python
try:
    response = await async_client.content_security_api.patch_content_security(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchContentSecurityErrorBody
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

**OnSuccess**: <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Patched Content Security

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchContentSecurityErrorBody](aembit/errors/patch_content_security_error.py)&#93;</code>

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
<summary><code>def post_content_security(*, body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1ContentSecurityResponse</code></summary>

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
try:
    response = client.content_security_api.post_content_security()
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostContentSecurityErrorBody
```

**Async**

```python
try:
    response = await async_client.content_security_api.post_content_security()
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostContentSecurityErrorBody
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

**OnSuccess**: <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Created Content Security

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostContentSecurityErrorBody](aembit/errors/post_content_security_error.py)&#93;</code>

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
<summary><code>def put_content_security(*, body: ApiV1ContentSecurityRequest | ApiV1ContentSecurityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1ContentSecurityResponse</code></summary>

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
try:
    response = client.content_security_api.put_content_security()
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutContentSecurityErrorBody
```

**Async**

```python
try:
    response = await async_client.content_security_api.put_content_security()
    # TODO: Handle 'response' of type ApiV1ContentSecurityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutContentSecurityErrorBody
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

**OnSuccess**: <code>[ApiV1ContentSecurityResponse](aembit/models/unions/api_v1_content_security_response.py)</code> -- Updated Content Security

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutContentSecurityErrorBody](aembit/errors/put_content_security_error.py)&#93;</code>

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
<summary><code>def delete_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.credential_provider_deprecated.delete_credential_provider(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCredentialProviderErrorBody
```

**Async**

```python
try:
    await async_client.credential_provider_deprecated.delete_credential_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCredentialProviderErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteCredentialProviderErrorBody](aembit/errors/delete_credential_provider_error.py)&#93;</code>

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
<summary><code>def get_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialProviderUidto</code></summary>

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
try:
    response = client.credential_provider_deprecated.get_credential_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_deprecated.get_credential_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderErrorBody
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

**OnSuccess**: <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderErrorBody](aembit/errors/get_credential_provider_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_authorization(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.credential_provider_deprecated.get_credential_provider_authorization(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderAuthorizationErrorBody
```

**Async**

```python
try:
    await async_client.credential_provider_deprecated.get_credential_provider_authorization(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderAuthorizationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderAuthorizationErrorBody](aembit/errors/get_credential_provider_authorization_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_verification(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> GenericResponseDto</code></summary>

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
try:
    response = client.credential_provider_deprecated.get_credential_provider_verification(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderVerificationErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_deprecated.get_credential_provider_verification(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderVerificationErrorBody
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

**OnSuccess**: <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- Details on the verification of a Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderVerificationErrorBody](aembit/errors/get_credential_provider_verification_error.py)&#93;</code>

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
<summary><code>def get_credential_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialProviderUidtoCredentialProviderListDto</code></summary>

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
try:
    response = client.credential_provider_deprecated.get_credential_providers()
    # TODO: Handle 'response' of type CredentialProviderUidtoCredentialProviderListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProvidersErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_deprecated.get_credential_providers()
    # TODO: Handle 'response' of type CredentialProviderUidtoCredentialProviderListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProvidersErrorBody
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

**OnSuccess**: <code>[CredentialProviderUidtoCredentialProviderListDto](aembit/models/credential_provider_uidto_credential_provider_list_dto.py)</code> -- Page of Credential Providers

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProvidersErrorBody](aembit/errors/get_credential_providers_error.py)&#93;</code>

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
<summary><code>def patch_credential_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialProviderUidto</code></summary>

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
try:
    response = client.credential_provider_deprecated.patch_credential_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchCredentialProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_deprecated.patch_credential_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchCredentialProviderErrorBody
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

**OnSuccess**: <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Patched Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchCredentialProviderErrorBody](aembit/errors/patch_credential_provider_error.py)&#93;</code>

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
<summary><code>def post_credential_provider(*, x_aembit_resource_set: UUID | None = None, body: CredentialProviderDto | CredentialProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialProviderUidto</code></summary>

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
try:
    response = client.credential_provider_deprecated.post_credential_provider()
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCredentialProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_deprecated.post_credential_provider()
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCredentialProviderErrorBody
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

**OnSuccess**: <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Created Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostCredentialProviderErrorBody](aembit/errors/post_credential_provider_error.py)&#93;</code>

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
<summary><code>def put_credential_provider(*, x_aembit_resource_set: UUID | None = None, body: CredentialProviderDto | CredentialProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialProviderUidto</code></summary>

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
try:
    response = client.credential_provider_deprecated.put_credential_provider()
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCredentialProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_deprecated.put_credential_provider()
    # TODO: Handle 'response' of type CredentialProviderUidto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCredentialProviderErrorBody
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

**OnSuccess**: <code>[CredentialProviderUidto](aembit/models/credential_provider_uidto.py)</code> -- Updated Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutCredentialProviderErrorBody](aembit/errors/put_credential_provider_error.py)&#93;</code>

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
<summary><code>def delete_credential_provider_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.credential_provider_integration.delete_credential_provider_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCredentialProviderIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.credential_provider_integration.delete_credential_provider_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCredentialProviderIntegrationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteCredentialProviderIntegrationErrorBody](aembit/errors/delete_credential_provider_integration_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1CredentialIntegrationsResponse</code></summary>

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
try:
    response = client.credential_provider_integration.get_credential_provider_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_integration.get_credential_provider_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderIntegrationErrorBody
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

**OnSuccess**: <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Credential Provider Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderIntegrationErrorBody](aembit/errors/get_credential_provider_integration_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_integration_list(type_: CredentialProviderIntegrationTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> list[GuidStringKeyValuePairDto]</code></summary>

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
try:
    response = client.credential_provider_integration.get_credential_provider_integration_list(
        CredentialProviderIntegrationType.GIT_LAB
    )
    # TODO: Handle 'response' of type list[GuidStringKeyValuePairDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderIntegrationListErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_integration.get_credential_provider_integration_list(
        CredentialProviderIntegrationType.GIT_LAB
    )
    # TODO: Handle 'response' of type list[GuidStringKeyValuePairDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderIntegrationListErrorBody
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

**OnSuccess**: <code>list&#91;[GuidStringKeyValuePairDto](aembit/models/guid_string_key_value_pair_dto.py)&#93;</code> -- List of Credential Provider Integrations

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderIntegrationListErrorBody](aembit/errors/get_credential_provider_integration_list_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ListCredentialProviderIntegrationDtoListDto</code></summary>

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
try:
    response = client.credential_provider_integration.get_credential_provider_integrations()
    # TODO: Handle 'response' of type ListCredentialProviderIntegrationDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderIntegrationsErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_integration.get_credential_provider_integrations()
    # TODO: Handle 'response' of type ListCredentialProviderIntegrationDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderIntegrationsErrorBody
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

**OnSuccess**: <code>[ListCredentialProviderIntegrationDtoListDto](aembit/models/list_credential_provider_integration_dto_list_dto.py)</code> -- Page of Credential Provider Integrations

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderIntegrationsErrorBody](aembit/errors/get_credential_provider_integrations_error.py)&#93;</code>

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
<summary><code>def patch_credential_provider_integration(id_: UUID, *, body: CredentialProviderIntegrationPatchDto | CredentialProviderIntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1CredentialIntegrationsResponse</code></summary>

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
try:
    response = client.credential_provider_integration.patch_credential_provider_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchCredentialProviderIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_integration.patch_credential_provider_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchCredentialProviderIntegrationErrorBody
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

**OnSuccess**: <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Patched Credential Provider Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchCredentialProviderIntegrationErrorBody](aembit/errors/patch_credential_provider_integration_error.py)&#93;</code>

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
<summary><code>def post_credential_provider_integration(*, body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1CredentialIntegrationsResponse</code></summary>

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
try:
    response = client.credential_provider_integration.post_credential_provider_integration()
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCredentialProviderIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_integration.post_credential_provider_integration()
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCredentialProviderIntegrationErrorBody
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

**OnSuccess**: <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Created Credential Provider Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostCredentialProviderIntegrationErrorBody](aembit/errors/post_credential_provider_integration_error.py)&#93;</code>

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
<summary><code>def put_credential_provider_integration(*, body: ApiV1CredentialIntegrationsRequest | ApiV1CredentialIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1CredentialIntegrationsResponse</code></summary>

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
try:
    response = client.credential_provider_integration.put_credential_provider_integration()
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCredentialProviderIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_integration.put_credential_provider_integration()
    # TODO: Handle 'response' of type ApiV1CredentialIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCredentialProviderIntegrationErrorBody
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

**OnSuccess**: <code>[ApiV1CredentialIntegrationsResponse](aembit/models/unions/api_v1_credential_integrations_response.py)</code> -- Updated Credential Provider Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutCredentialProviderIntegrationErrorBody](aembit/errors/put_credential_provider_integration_error.py)&#93;</code>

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
<summary><code>def delete_credential_provider2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.credential_provider_v2.delete_credential_provider2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCredentialProvider2ErrorBody
```

**Async**

```python
try:
    await async_client.credential_provider_v2.delete_credential_provider2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCredentialProvider2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteCredentialProvider2ErrorBody](aembit/errors/delete_credential_provider2_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_authorization_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.credential_provider_v2.get_credential_provider_authorization_v2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderAuthorizationV2ErrorBody
```

**Async**

```python
try:
    await async_client.credential_provider_v2.get_credential_provider_authorization_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderAuthorizationV2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderAuthorizationV2ErrorBody](aembit/errors/get_credential_provider_authorization_v2_error.py)&#93;</code>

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
<summary><code>def get_credential_provider_verification_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> GenericResponseDto</code></summary>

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
try:
    response = client.credential_provider_v2.get_credential_provider_verification_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderVerificationV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_v2.get_credential_provider_verification_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProviderVerificationV2ErrorBody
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

**OnSuccess**: <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- Details on the verification of a Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProviderVerificationV2ErrorBody](aembit/errors/get_credential_provider_verification_v2_error.py)&#93;</code>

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
<summary><code>def get_credential_provider2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2CredentialProvidersResponse</code></summary>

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
try:
    response = client.credential_provider_v2.get_credential_provider2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProvider2ErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_v2.get_credential_provider2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProvider2ErrorBody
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

**OnSuccess**: <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProvider2ErrorBody](aembit/errors/get_credential_provider2_error.py)&#93;</code>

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
<summary><code>def get_credential_providers_v2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialProviderV2DtoCredentialProviderListDto</code></summary>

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
try:
    response = client.credential_provider_v2.get_credential_providers_v2()
    # TODO: Handle 'response' of type CredentialProviderV2DtoCredentialProviderListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProvidersV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_v2.get_credential_providers_v2()
    # TODO: Handle 'response' of type CredentialProviderV2DtoCredentialProviderListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCredentialProvidersV2ErrorBody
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

**OnSuccess**: <code>[CredentialProviderV2DtoCredentialProviderListDto](aembit/models/credential_provider_v2_dto_credential_provider_list_dto.py)</code> -- Page of Credential Providers

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetCredentialProvidersV2ErrorBody](aembit/errors/get_credential_providers_v2_error.py)&#93;</code>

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
<summary><code>def patch_credential_provider_v2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: CredentialProviderPatchDto | CredentialProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2CredentialProvidersResponse</code></summary>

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
try:
    response = client.credential_provider_v2.patch_credential_provider_v2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchCredentialProviderV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_v2.patch_credential_provider_v2(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchCredentialProviderV2ErrorBody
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

**OnSuccess**: <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Patched Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchCredentialProviderV2ErrorBody](aembit/errors/patch_credential_provider_v2_error.py)&#93;</code>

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
<summary><code>def post_credential_provider2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2CredentialProvidersResponse</code></summary>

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
try:
    response = client.credential_provider_v2.post_credential_provider2()
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCredentialProvider2ErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_v2.post_credential_provider2()
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCredentialProvider2ErrorBody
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

**OnSuccess**: <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Created Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostCredentialProvider2ErrorBody](aembit/errors/post_credential_provider2_error.py)&#93;</code>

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
<summary><code>def put_credential_provider2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2CredentialProvidersRequest | ApiV2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2CredentialProvidersResponse</code></summary>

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
try:
    response = client.credential_provider_v2.put_credential_provider2()
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCredentialProvider2ErrorBody
```

**Async**

```python
try:
    response = await async_client.credential_provider_v2.put_credential_provider2()
    # TODO: Handle 'response' of type ApiV2CredentialProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCredentialProvider2ErrorBody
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

**OnSuccess**: <code>[ApiV2CredentialProvidersResponse](aembit/models/unions/api_v2_credential_providers_response.py)</code> -- Updated Credential Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutCredentialProvider2ErrorBody](aembit/errors/put_credential_provider2_error.py)&#93;</code>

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
<summary><code>def edge_api_get_credentials(*, x_aembit_resource_set: UUID | None = None, body: CredentialsRequest | CredentialsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CredentialsResponse</code></summary>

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
try:
    response = client.credentials.edge_api_get_credentials()
    # TODO: Handle 'response' of type CredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EdgeApiGetCredentialsErrorBody
```

**Async**

```python
try:
    response = await async_client.credentials.edge_api_get_credentials()
    # TODO: Handle 'response' of type CredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EdgeApiGetCredentialsErrorBody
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

**OnSuccess**: <code>[CredentialsResponse](aembit/models/credentials_response.py)</code> -- Credentials returned for specified Client Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[EdgeApiGetCredentialsErrorBody](aembit/errors/edge_api_get_credentials_error.py)&#93;</code>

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
<summary><code>def delete_discovery_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.discovery_integration.delete_discovery_integration(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDiscoveryIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.discovery_integration.delete_discovery_integration(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDiscoveryIntegrationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteDiscoveryIntegrationErrorBody](aembit/errors/delete_discovery_integration_error.py)&#93;</code>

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
<summary><code>def get_discovery_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> DiscoveryIntegrationDto</code></summary>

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
try:
    response = client.discovery_integration.get_discovery_integration(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiscoveryIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.discovery_integration.get_discovery_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiscoveryIntegrationErrorBody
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

**OnSuccess**: <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetDiscoveryIntegrationErrorBody](aembit/errors/get_discovery_integration_error.py)&#93;</code>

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
<summary><code>def get_discovery_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", request_options: RequestOptionsOrDict | None = None) -> DiscoveryIntegrationListDto</code></summary>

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
try:
    response = client.discovery_integration.get_discovery_integrations()
    # TODO: Handle 'response' of type DiscoveryIntegrationListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiscoveryIntegrationsErrorBody
```

**Async**

```python
try:
    response = await async_client.discovery_integration.get_discovery_integrations()
    # TODO: Handle 'response' of type DiscoveryIntegrationListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiscoveryIntegrationsErrorBody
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

**OnSuccess**: <code>[DiscoveryIntegrationListDto](aembit/models/discovery_integration_list_dto.py)</code> -- Page of Integrations

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetDiscoveryIntegrationsErrorBody](aembit/errors/get_discovery_integrations_error.py)&#93;</code>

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
<summary><code>def patch_discovery_integration(id_: UUID, *, body: DiscoveryIntegrationPatchDto | DiscoveryIntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DiscoveryIntegrationDto</code></summary>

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
try:
    response = client.discovery_integration.patch_discovery_integration(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchDiscoveryIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.discovery_integration.patch_discovery_integration(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchDiscoveryIntegrationErrorBody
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

**OnSuccess**: <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Patched Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchDiscoveryIntegrationErrorBody](aembit/errors/patch_discovery_integration_error.py)&#93;</code>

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
<summary><code>def post_discovery_integration(*, body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DiscoveryIntegrationDto</code></summary>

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
try:
    response = client.discovery_integration.post_discovery_integration()
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostDiscoveryIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.discovery_integration.post_discovery_integration()
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostDiscoveryIntegrationErrorBody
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

**OnSuccess**: <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Created Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostDiscoveryIntegrationErrorBody](aembit/errors/post_discovery_integration_error.py)&#93;</code>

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
<summary><code>def put_discovery_integration(*, body: DiscoveryIntegrationDto | DiscoveryIntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DiscoveryIntegrationDto</code></summary>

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
try:
    response = client.discovery_integration.put_discovery_integration()
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDiscoveryIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.discovery_integration.put_discovery_integration()
    # TODO: Handle 'response' of type DiscoveryIntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDiscoveryIntegrationErrorBody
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

**OnSuccess**: <code>[DiscoveryIntegrationDto](aembit/models/discovery_integration_dto.py)</code> -- Updated Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutDiscoveryIntegrationErrorBody](aembit/errors/put_discovery_integration_error.py)&#93;</code>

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
<summary><code>def get_api_alpha_server_workload_drafts_by_id(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.discovery_server_workload_draft.get_api_alpha_server_workload_drafts_by_id(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.discovery_server_workload_draft.get_api_alpha_server_workload_drafts_by_id(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[RawError](aembit/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Health

> Source: [Health](aembit/apis/health.py)

<details>
<summary><code>def get_health(*, request_options: RequestOptionsOrDict | None = None) -> HealthDto</code></summary>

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
try:
    response = client.health.get_health()
    # TODO: Handle 'response' of type HealthDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.health.get_health()
    # TODO: Handle 'response' of type HealthDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[HealthDto](aembit/models/health_dto.py)</code> -- API Health

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[RawError](aembit/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## IntegrationApi

> Source: [IntegrationApi](aembit/apis/integration_api.py)

<details>
<summary><code>def delete_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.integration_api.delete_integration(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.integration_api.delete_integration(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntegrationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteIntegrationErrorBody](aembit/errors/delete_integration_error.py)&#93;</code>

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
<summary><code>def get_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> IntegrationDto</code></summary>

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
try:
    response = client.integration_api.get_integration(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_api.get_integration(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegrationErrorBody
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

**OnSuccess**: <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIntegrationErrorBody](aembit/errors/get_integration_error.py)&#93;</code>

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
<summary><code>def get_integrations(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> IntegrationDtoIntegrationListDto</code></summary>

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
try:
    response = client.integration_api.get_integrations()
    # TODO: Handle 'response' of type IntegrationDtoIntegrationListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegrationsErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_api.get_integrations()
    # TODO: Handle 'response' of type IntegrationDtoIntegrationListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegrationsErrorBody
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

**OnSuccess**: <code>[IntegrationDtoIntegrationListDto](aembit/models/integration_dto_integration_list_dto.py)</code> -- Page of Integrations

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIntegrationsErrorBody](aembit/errors/get_integrations_error.py)&#93;</code>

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
<summary><code>def patch_integration(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> IntegrationDto</code></summary>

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
try:
    response = client.integration_api.patch_integration(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_api.patch_integration(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchIntegrationErrorBody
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

**OnSuccess**: <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Patched Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchIntegrationErrorBody](aembit/errors/patch_integration_error.py)&#93;</code>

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
<summary><code>def post_integration(*, x_aembit_resource_set: UUID | None = None, body: IntegrationDto | IntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> IntegrationDto</code></summary>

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
try:
    response = client.integration_api.post_integration()
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_api.post_integration()
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostIntegrationErrorBody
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

**OnSuccess**: <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Created Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostIntegrationErrorBody](aembit/errors/post_integration_error.py)&#93;</code>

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
<summary><code>def put_integration(*, x_aembit_resource_set: UUID | None = None, body: IntegrationDto | IntegrationDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> IntegrationDto</code></summary>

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
try:
    response = client.integration_api.put_integration()
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_api.put_integration()
    # TODO: Handle 'response' of type IntegrationDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutIntegrationErrorBody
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

**OnSuccess**: <code>[IntegrationDto](aembit/models/integration_dto.py)</code> -- Updated Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutIntegrationErrorBody](aembit/errors/put_integration_error.py)&#93;</code>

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
<summary><code>def delete_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.integration_v2.delete_integration2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntegration2ErrorBody
```

**Async**

```python
try:
    await async_client.integration_v2.delete_integration2(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntegration2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteIntegration2ErrorBody](aembit/errors/delete_integration2_error.py)&#93;</code>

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
<summary><code>def get_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2IntegrationsResponse</code></summary>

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
try:
    response = client.integration_v2.get_integration2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegration2ErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_v2.get_integration2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegration2ErrorBody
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

**OnSuccess**: <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIntegration2ErrorBody](aembit/errors/get_integration2_error.py)&#93;</code>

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
<summary><code>def get_integrations2(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> IntegrationV2DtoIntegrationListDto</code></summary>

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
try:
    response = client.integration_v2.get_integrations2()
    # TODO: Handle 'response' of type IntegrationV2DtoIntegrationListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegrations2ErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_v2.get_integrations2()
    # TODO: Handle 'response' of type IntegrationV2DtoIntegrationListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntegrations2ErrorBody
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

**OnSuccess**: <code>[IntegrationV2DtoIntegrationListDto](aembit/models/integration_v2_dto_integration_list_dto.py)</code> -- Page of Integrations

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIntegrations2ErrorBody](aembit/errors/get_integrations2_error.py)&#93;</code>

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
<summary><code>def patch_integration2(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: IntegrationPatchDto | IntegrationPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2IntegrationsResponse</code></summary>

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
try:
    response = client.integration_v2.patch_integration2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchIntegration2ErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_v2.patch_integration2(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchIntegration2ErrorBody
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

**OnSuccess**: <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Patched Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchIntegration2ErrorBody](aembit/errors/patch_integration2_error.py)&#93;</code>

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
<summary><code>def post_integration2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2IntegrationsResponse</code></summary>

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
try:
    response = client.integration_v2.post_integration2()
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostIntegration2ErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_v2.post_integration2()
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostIntegration2ErrorBody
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

**OnSuccess**: <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Created Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostIntegration2ErrorBody](aembit/errors/post_integration2_error.py)&#93;</code>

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
<summary><code>def put_integration2(*, x_aembit_resource_set: UUID | None = None, body: ApiV2IntegrationsRequest | ApiV2IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV2IntegrationsResponse</code></summary>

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
try:
    response = client.integration_v2.put_integration2()
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutIntegration2ErrorBody
```

**Async**

```python
try:
    response = await async_client.integration_v2.put_integration2()
    # TODO: Handle 'response' of type ApiV2IntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutIntegration2ErrorBody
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

**OnSuccess**: <code>[ApiV2IntegrationsResponse](aembit/models/unions/api_v2_integrations_response.py)</code> -- Updated Integration

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutIntegration2ErrorBody](aembit/errors/put_integration2_error.py)&#93;</code>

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
<summary><code>def delete_log_stream(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.log_stream_api.delete_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLogStreamErrorBody
```

**Async**

```python
try:
    await async_client.log_stream_api.delete_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLogStreamErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteLogStreamErrorBody](aembit/errors/delete_log_stream_error.py)&#93;</code>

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
<summary><code>def get_log_stream(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1LogStreamsResponse</code></summary>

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
try:
    response = client.log_stream_api.get_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLogStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.log_stream_api.get_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLogStreamErrorBody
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

**OnSuccess**: <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Log Stream

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetLogStreamErrorBody](aembit/errors/get_log_stream_error.py)&#93;</code>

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
<summary><code>def get_log_streams(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", request_options: RequestOptionsOrDict | None = None) -> LogStreamListDto</code></summary>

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
try:
    response = client.log_stream_api.get_log_streams()
    # TODO: Handle 'response' of type LogStreamListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLogStreamsErrorBody
```

**Async**

```python
try:
    response = await async_client.log_stream_api.get_log_streams()
    # TODO: Handle 'response' of type LogStreamListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLogStreamsErrorBody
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

**OnSuccess**: <code>[LogStreamListDto](aembit/models/log_stream_list_dto.py)</code> -- Page of Log Streams

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetLogStreamsErrorBody](aembit/errors/get_log_streams_error.py)&#93;</code>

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
<summary><code>def patch_log_stream(id_: UUID, *, body: LogStreamPatchDto | LogStreamPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1LogStreamsResponse</code></summary>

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
try:
    response = client.log_stream_api.patch_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchLogStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.log_stream_api.patch_log_stream(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchLogStreamErrorBody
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

**OnSuccess**: <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Patched Log Stream

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchLogStreamErrorBody](aembit/errors/patch_log_stream_error.py)&#93;</code>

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
<summary><code>def post_log_stream(*, body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1LogStreamsResponse</code></summary>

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
try:
    response = client.log_stream_api.post_log_stream()
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostLogStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.log_stream_api.post_log_stream()
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostLogStreamErrorBody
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

**OnSuccess**: <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Created Log Stream

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostLogStreamErrorBody](aembit/errors/post_log_stream_error.py)&#93;</code>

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
<summary><code>def put_log_stream(*, body: ApiV1LogStreamsRequest | ApiV1LogStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1LogStreamsResponse</code></summary>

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
try:
    response = client.log_stream_api.put_log_stream()
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutLogStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.log_stream_api.put_log_stream()
    # TODO: Handle 'response' of type ApiV1LogStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutLogStreamErrorBody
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

**OnSuccess**: <code>[ApiV1LogStreamsResponse](aembit/models/unions/api_v1_log_streams_response.py)</code> -- Updated Log Stream

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutLogStreamErrorBody](aembit/errors/put_log_stream_error.py)&#93;</code>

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
<summary><code>def put_mfa_signon_policy(*, body: MfaSignInPolicyDto | MfaSignInPolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> MfaSignInPolicyDto</code></summary>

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
try:
    response = client.mfa_sign_on_policy.put_mfa_signon_policy()
    # TODO: Handle 'response' of type MfaSignInPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutMfaSignonPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.mfa_sign_on_policy.put_mfa_signon_policy()
    # TODO: Handle 'response' of type MfaSignInPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutMfaSignonPolicyErrorBody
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

**OnSuccess**: <code>[MfaSignInPolicyDto](aembit/models/mfa_sign_in_policy_dto.py)</code> -- Updated MFA SignOn Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutMfaSignonPolicyErrorBody](aembit/errors/put_mfa_signon_policy_error.py)&#93;</code>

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
<summary><code>def get_compliance_settings2(*, request_options: RequestOptionsOrDict | None = None) -> list[SettingDto]</code></summary>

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
try:
    response = client.policy.get_compliance_settings2()
    # TODO: Handle 'response' of type list[SettingDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComplianceSettings2ErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.get_compliance_settings2()
    # TODO: Handle 'response' of type list[SettingDto]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComplianceSettings2ErrorBody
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

**OnSuccess**: <code>list&#91;[SettingDto](aembit/models/setting_dto.py)&#93;</code> -- A list of compliance settings

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetComplianceSettings2ErrorBody](aembit/errors/get_compliance_settings2_error.py)&#93;</code>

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
<summary><code>def update_compliance_setting2(*, body: SettingDto | SettingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SettingDto</code></summary>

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
try:
    response = client.policy.update_compliance_setting2()
    # TODO: Handle 'response' of type SettingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateComplianceSetting2ErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.update_compliance_setting2()
    # TODO: Handle 'response' of type SettingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateComplianceSetting2ErrorBody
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

**OnSuccess**: <code>[SettingDto](aembit/models/setting_dto.py)</code> -- Successfully updated a compliance setting

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[UpdateComplianceSetting2ErrorBody](aembit/errors/update_compliance_setting2_error.py)&#93;</code>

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
<summary><code>def delete_resource_set_integration(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.resource_set.delete_resource_set_integration(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourceSetIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.resource_set.delete_resource_set_integration(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourceSetIntegrationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteResourceSetIntegrationErrorBody](aembit/errors/delete_resource_set_integration_error.py)&#93;</code>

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
<summary><code>def get_resource_set(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ResourceSetDto</code></summary>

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
try:
    response = client.resource_set.get_resource_set(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceSetErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_set.get_resource_set(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceSetErrorBody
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

**OnSuccess**: <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Resource Set

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetResourceSetErrorBody](aembit/errors/get_resource_set_error.py)&#93;</code>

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
<summary><code>def get_resource_sets(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ResourceSetDtoListDto</code></summary>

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
try:
    response = client.resource_set.get_resource_sets()
    # TODO: Handle 'response' of type ResourceSetDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceSetsErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_set.get_resource_sets()
    # TODO: Handle 'response' of type ResourceSetDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceSetsErrorBody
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

**OnSuccess**: <code>[ResourceSetDtoListDto](aembit/models/resource_set_dto_list_dto.py)</code> -- Page of Resource Sets

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetResourceSetsErrorBody](aembit/errors/get_resource_sets_error.py)&#93;</code>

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
<summary><code>def patch_resource_set(id_: UUID, *, body: ResourceSetPatchDto | ResourceSetPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResourceSetDto</code></summary>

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
try:
    response = client.resource_set.patch_resource_set(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchResourceSetErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_set.patch_resource_set(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchResourceSetErrorBody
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

**OnSuccess**: <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Patched Resource Set

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchResourceSetErrorBody](aembit/errors/patch_resource_set_error.py)&#93;</code>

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
<summary><code>def post_resource_set(*, body: ResourceSetDto | ResourceSetDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResourceSetDto</code></summary>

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
try:
    response = client.resource_set.post_resource_set()
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostResourceSetErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_set.post_resource_set()
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostResourceSetErrorBody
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

**OnSuccess**: <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Created Resource Set

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostResourceSetErrorBody](aembit/errors/post_resource_set_error.py)&#93;</code>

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
<summary><code>def put_resource_set(*, body: ResourceSetDto | ResourceSetDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResourceSetDto</code></summary>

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
try:
    response = client.resource_set.put_resource_set()
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourceSetErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_set.put_resource_set()
    # TODO: Handle 'response' of type ResourceSetDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourceSetErrorBody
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

**OnSuccess**: <code>[ResourceSetDto](aembit/models/resource_set_dto.py)</code> -- Updated Resource Set

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutResourceSetErrorBody](aembit/errors/put_resource_set_error.py)&#93;</code>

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
<summary><code>def delete_role(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.role.delete_role(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRoleErrorBody
```

**Async**

```python
try:
    await async_client.role.delete_role(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRoleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteRoleErrorBody](aembit/errors/delete_role_error.py)&#93;</code>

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
<summary><code>def get_role(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> RoleDto</code></summary>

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
try:
    response = client.role.get_role(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type RoleDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoleErrorBody
```

**Async**

```python
try:
    response = await async_client.role.get_role(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type RoleDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoleErrorBody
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

**OnSuccess**: <code>[RoleDto](aembit/models/role_dto.py)</code> -- Role

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetRoleErrorBody](aembit/errors/get_role_error.py)&#93;</code>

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
<summary><code>def get_roles(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> RoleListDto</code></summary>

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
try:
    response = client.role.get_roles()
    # TODO: Handle 'response' of type RoleListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRolesErrorBody
```

**Async**

```python
try:
    response = await async_client.role.get_roles()
    # TODO: Handle 'response' of type RoleListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRolesErrorBody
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

**OnSuccess**: <code>[RoleListDto](aembit/models/role_list_dto.py)</code> -- Page of Roles

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetRolesErrorBody](aembit/errors/get_roles_error.py)&#93;</code>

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
<summary><code>def patch_role(id_: UUID, *, body: RolePatchDto | RolePatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.role.patch_role(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchRoleErrorBody
```

**Async**

```python
try:
    await async_client.role.patch_role(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchRoleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchRoleErrorBody](aembit/errors/patch_role_error.py)&#93;</code>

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
<summary><code>def post_role(*, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RoleDto</code></summary>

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
try:
    response = client.role.post_role()
    # TODO: Handle 'response' of type RoleDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostRoleErrorBody
```

**Async**

```python
try:
    response = await async_client.role.post_role()
    # TODO: Handle 'response' of type RoleDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostRoleErrorBody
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

**OnSuccess**: <code>[RoleDto](aembit/models/role_dto.py)</code> -- Created Role

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostRoleErrorBody](aembit/errors/post_role_error.py)&#93;</code>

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
<summary><code>def put_role(*, body: RoleDto | RoleDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RoleDto</code></summary>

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
try:
    response = client.role.put_role()
    # TODO: Handle 'response' of type RoleDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRoleErrorBody
```

**Async**

```python
try:
    response = await async_client.role.put_role()
    # TODO: Handle 'response' of type RoleDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRoleErrorBody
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

**OnSuccess**: <code>[RoleDto](aembit/models/role_dto.py)</code> -- Updated Role

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutRoleErrorBody](aembit/errors/put_role_error.py)&#93;</code>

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
<summary><code>def get_routing(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> RoutingDto</code></summary>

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
try:
    response = client.routing.get_routing(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoutingErrorBody
```

**Async**

```python
try:
    response = await async_client.routing.get_routing(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoutingErrorBody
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

**OnSuccess**: <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Routing

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetRoutingErrorBody](aembit/errors/get_routing_error.py)&#93;</code>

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
<summary><code>def get_routings(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> RoutingDtoListDto</code></summary>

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
try:
    response = client.routing.get_routings()
    # TODO: Handle 'response' of type RoutingDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoutingsErrorBody
```

**Async**

```python
try:
    response = await async_client.routing.get_routings()
    # TODO: Handle 'response' of type RoutingDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoutingsErrorBody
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

**OnSuccess**: <code>[RoutingDtoListDto](aembit/models/routing_dto_list_dto.py)</code> -- Page of Routings

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetRoutingsErrorBody](aembit/errors/get_routings_error.py)&#93;</code>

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
<summary><code>def patch_routing(id_: UUID, *, body: RoutingPatchDto | RoutingPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RoutingDto</code></summary>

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
try:
    response = client.routing.patch_routing(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchRoutingErrorBody
```

**Async**

```python
try:
    response = await async_client.routing.patch_routing(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchRoutingErrorBody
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

**OnSuccess**: <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Patched Routing

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchRoutingErrorBody](aembit/errors/patch_routing_error.py)&#93;</code>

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
<summary><code>def post_routing(*, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RoutingDto</code></summary>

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
try:
    response = client.routing.post_routing()
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostRoutingErrorBody
```

**Async**

```python
try:
    response = await async_client.routing.post_routing()
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostRoutingErrorBody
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

**OnSuccess**: <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Created Routing

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostRoutingErrorBody](aembit/errors/post_routing_error.py)&#93;</code>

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
<summary><code>def put_routing(*, body: RoutingDto | RoutingDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RoutingDto</code></summary>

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
try:
    response = client.routing.put_routing()
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRoutingErrorBody
```

**Async**

```python
try:
    response = await async_client.routing.put_routing()
    # TODO: Handle 'response' of type RoutingDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRoutingErrorBody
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

**OnSuccess**: <code>[RoutingDto](aembit/models/routing_dto.py)</code> -- Updated Routing

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutRoutingErrorBody](aembit/errors/put_routing_error.py)&#93;</code>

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
<summary><code>def delete_identity_provider(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.sso_identity_provider.delete_identity_provider(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdentityProviderErrorBody
```

**Async**

```python
try:
    await async_client.sso_identity_provider.delete_identity_provider(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdentityProviderErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteIdentityProviderErrorBody](aembit/errors/delete_identity_provider_error.py)&#93;</code>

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
<summary><code>def get_identity_provider(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1SsoIdpsResponse</code></summary>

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
try:
    response = client.sso_identity_provider.get_identity_provider(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdentityProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_identity_provider.get_identity_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdentityProviderErrorBody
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

**OnSuccess**: <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- SSO Identity Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIdentityProviderErrorBody](aembit/errors/get_identity_provider_error.py)&#93;</code>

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
<summary><code>def get_identity_provider_verification(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> GenericResponseDto</code></summary>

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
try:
    response = client.sso_identity_provider.get_identity_provider_verification(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdentityProviderVerificationErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_identity_provider.get_identity_provider_verification(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdentityProviderVerificationErrorBody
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

**OnSuccess**: <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- SSO Identity Provider verification

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIdentityProviderVerificationErrorBody](aembit/errors/get_identity_provider_verification_error.py)&#93;</code>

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
<summary><code>def get_identity_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> SsoIdentityProviderDtoListDto</code></summary>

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
try:
    response = client.sso_identity_provider.get_identity_providers()
    # TODO: Handle 'response' of type SsoIdentityProviderDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdentityProvidersErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_identity_provider.get_identity_providers()
    # TODO: Handle 'response' of type SsoIdentityProviderDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdentityProvidersErrorBody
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

**OnSuccess**: <code>[SsoIdentityProviderDtoListDto](aembit/models/sso_identity_provider_dto_list_dto.py)</code> -- Page of SSO Identity Providers

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetIdentityProvidersErrorBody](aembit/errors/get_identity_providers_error.py)&#93;</code>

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
<summary><code>def patch_identity_provider(id_: UUID, *, body: SsoIdentityProviderPatchDto | SsoIdentityProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1SsoIdpsResponse</code></summary>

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
try:
    response = client.sso_identity_provider.patch_identity_provider(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchIdentityProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_identity_provider.patch_identity_provider(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchIdentityProviderErrorBody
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

**OnSuccess**: <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- Patched SSO Identity Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchIdentityProviderErrorBody](aembit/errors/patch_identity_provider_error.py)&#93;</code>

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
<summary><code>def post_identity_provider(*, body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1SsoIdpsResponse</code></summary>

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
try:
    response = client.sso_identity_provider.post_identity_provider()
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostIdentityProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_identity_provider.post_identity_provider()
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostIdentityProviderErrorBody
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

**OnSuccess**: <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- Created SSO Identity Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostIdentityProviderErrorBody](aembit/errors/post_identity_provider_error.py)&#93;</code>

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
<summary><code>def put_identity_provider(*, body: ApiV1SsoIdpsRequest | ApiV1SsoIdpsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1SsoIdpsResponse</code></summary>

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
try:
    response = client.sso_identity_provider.put_identity_provider()
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutIdentityProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_identity_provider.put_identity_provider()
    # TODO: Handle 'response' of type ApiV1SsoIdpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutIdentityProviderErrorBody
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

**OnSuccess**: <code>[ApiV1SsoIdpsResponse](aembit/models/unions/api_v1_sso_idps_response.py)</code> -- Updated SSO Identity Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutIdentityProviderErrorBody](aembit/errors/put_identity_provider_error.py)&#93;</code>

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
<summary><code>def put_sso_signon_policy(*, body: SsoSignInPolicyDto | SsoSignInPolicyDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SsoSignInPolicyDto</code></summary>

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
try:
    response = client.sso_sign_on_policy.put_sso_signon_policy()
    # TODO: Handle 'response' of type SsoSignInPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutSsoSignonPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.sso_sign_on_policy.put_sso_signon_policy()
    # TODO: Handle 'response' of type SsoSignInPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutSsoSignonPolicyErrorBody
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

**OnSuccess**: <code>[SsoSignInPolicyDto](aembit/models/sso_sign_in_policy_dto.py)</code> -- Updated SSO SignOn Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutSsoSignonPolicyErrorBody](aembit/errors/put_sso_signon_policy_error.py)&#93;</code>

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
<summary><code>def delete_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.server_workload.delete_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteServerWorkloadErrorBody
```

**Async**

```python
try:
    await async_client.server_workload.delete_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteServerWorkloadErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteServerWorkloadErrorBody](aembit/errors/delete_server_workload_error.py)&#93;</code>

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
<summary><code>def get_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ServerWorkloadExternalDto</code></summary>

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
try:
    response = client.server_workload.get_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServerWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.server_workload.get_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServerWorkloadErrorBody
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

**OnSuccess**: <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Server Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetServerWorkloadErrorBody](aembit/errors/get_server_workload_error.py)&#93;</code>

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
<summary><code>def get_server_workloads(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ServerWorkloadListDto</code></summary>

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
try:
    response = client.server_workload.get_server_workloads()
    # TODO: Handle 'response' of type ServerWorkloadListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServerWorkloadsErrorBody
```

**Async**

```python
try:
    response = await async_client.server_workload.get_server_workloads()
    # TODO: Handle 'response' of type ServerWorkloadListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServerWorkloadsErrorBody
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

**OnSuccess**: <code>[ServerWorkloadListDto](aembit/models/server_workload_list_dto.py)</code> -- Page of Server Workloads

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetServerWorkloadsErrorBody](aembit/errors/get_server_workloads_error.py)&#93;</code>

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
<summary><code>def patch_server_workload(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: EntityPatchDto | EntityPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ServerWorkloadExternalDto</code></summary>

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
try:
    response = client.server_workload.patch_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchServerWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.server_workload.patch_server_workload(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchServerWorkloadErrorBody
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

**OnSuccess**: <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Patched Server Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchServerWorkloadErrorBody](aembit/errors/patch_server_workload_error.py)&#93;</code>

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
<summary><code>def post_server_workload(*, x_aembit_resource_set: UUID | None = None, body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ServerWorkloadExternalDto</code></summary>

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
try:
    response = client.server_workload.post_server_workload()
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostServerWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.server_workload.post_server_workload()
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostServerWorkloadErrorBody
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

**OnSuccess**: <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Created Server Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostServerWorkloadErrorBody](aembit/errors/post_server_workload_error.py)&#93;</code>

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
<summary><code>def put_server_workload(*, x_aembit_resource_set: UUID | None = None, body: ServerWorkloadExternalDto | ServerWorkloadExternalDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ServerWorkloadExternalDto</code></summary>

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
try:
    response = client.server_workload.put_server_workload()
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutServerWorkloadErrorBody
```

**Async**

```python
try:
    response = await async_client.server_workload.put_server_workload()
    # TODO: Handle 'response' of type ServerWorkloadExternalDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutServerWorkloadErrorBody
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

**OnSuccess**: <code>[ServerWorkloadExternalDto](aembit/models/server_workload_external_dto.py)</code> -- Updated Server Workload

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutServerWorkloadErrorBody](aembit/errors/put_server_workload_error.py)&#93;</code>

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
<summary><code>def get_signon_policy(*, request_options: RequestOptionsOrDict | None = None) -> GetSignInPolicyDto</code></summary>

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
try:
    response = client.sign_on_policy.get_signon_policy()
    # TODO: Handle 'response' of type GetSignInPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSignonPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.sign_on_policy.get_signon_policy()
    # TODO: Handle 'response' of type GetSignInPolicyDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSignonPolicyErrorBody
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

**OnSuccess**: <code>[GetSignInPolicyDto](aembit/models/get_sign_in_policy_dto.py)</code> -- SignOn Policy

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetSignonPolicyErrorBody](aembit/errors/get_signon_policy_error.py)&#93;</code>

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
<summary><code>def delete_standalone_certificate_authority(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.standalone_certificate_authority.delete_standalone_certificate_authority(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
try:
    await async_client.standalone_certificate_authority.delete_standalone_certificate_authority(
        UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStandaloneCertificateAuthorityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteStandaloneCertificateAuthorityErrorBody](aembit/errors/delete_standalone_certificate_authority_error.py)&#93;</code>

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
<summary><code>def get_standalone_certificate_authorities(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> StandaloneCertificateResponseDtoListDto</code></summary>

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
try:
    response = client.standalone_certificate_authority.get_standalone_certificate_authorities()
    # TODO: Handle 'response' of type StandaloneCertificateResponseDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStandaloneCertificateAuthoritiesErrorBody
```

**Async**

```python
try:
    response = await async_client.standalone_certificate_authority.get_standalone_certificate_authorities()
    # TODO: Handle 'response' of type StandaloneCertificateResponseDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStandaloneCertificateAuthoritiesErrorBody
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

**OnSuccess**: <code>[StandaloneCertificateResponseDtoListDto](aembit/models/standalone_certificate_response_dto_list_dto.py)</code> -- Page of Standalone Certificate Authorities

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetStandaloneCertificateAuthoritiesErrorBody](aembit/errors/get_standalone_certificate_authorities_error.py)&#93;</code>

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
<summary><code>def get_standalone_certificate_authority(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> StandaloneCertificateResponseDto</code></summary>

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
try:
    response = client.standalone_certificate_authority.get_standalone_certificate_authority(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
try:
    response = await async_client.standalone_certificate_authority.get_standalone_certificate_authority(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStandaloneCertificateAuthorityErrorBody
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

**OnSuccess**: <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Standalone Certificate Authority

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetStandaloneCertificateAuthorityErrorBody](aembit/errors/get_standalone_certificate_authority_error.py)&#93;</code>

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
<summary><code>def patch_standalone_certificate_authority(id_: UUID, *, body: StandaloneCertificatePatchDto | StandaloneCertificatePatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StandaloneCertificateResponseDto</code></summary>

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
try:
    response = client.standalone_certificate_authority.patch_standalone_certificate_authority(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
try:
    response = await async_client.standalone_certificate_authority.patch_standalone_certificate_authority(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchStandaloneCertificateAuthorityErrorBody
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

**OnSuccess**: <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Patched Standalone Certificate Authority

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchStandaloneCertificateAuthorityErrorBody](aembit/errors/patch_standalone_certificate_authority_error.py)&#93;</code>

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
<summary><code>def post_standalone_certificate_authority(*, body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StandaloneCertificateResponseDto</code></summary>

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
try:
    response = client.standalone_certificate_authority.post_standalone_certificate_authority()
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
try:
    response = await async_client.standalone_certificate_authority.post_standalone_certificate_authority()
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostStandaloneCertificateAuthorityErrorBody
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

**OnSuccess**: <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Created Standalone Certificate Authority

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostStandaloneCertificateAuthorityErrorBody](aembit/errors/post_standalone_certificate_authority_error.py)&#93;</code>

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
<summary><code>def put_standalone_certificate_authority(*, body: StandaloneCertificateRequestDto | StandaloneCertificateRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StandaloneCertificateResponseDto</code></summary>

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
try:
    response = client.standalone_certificate_authority.put_standalone_certificate_authority()
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutStandaloneCertificateAuthorityErrorBody
```

**Async**

```python
try:
    response = await async_client.standalone_certificate_authority.put_standalone_certificate_authority()
    # TODO: Handle 'response' of type StandaloneCertificateResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutStandaloneCertificateAuthorityErrorBody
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

**OnSuccess**: <code>[StandaloneCertificateResponseDto](aembit/models/standalone_certificate_response_dto.py)</code> -- Updated Standalone Certificate Authority

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutStandaloneCertificateAuthorityErrorBody](aembit/errors/put_standalone_certificate_authority_error.py)&#93;</code>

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
<summary><code>def standalone_root_ca(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.standalone_tls_decrypt.standalone_root_ca(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.standalone_tls_decrypt.standalone_root_ca(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[RawError](aembit/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TlsDecrypt

> Source: [TlsDecrypt](aembit/apis/tls_decrypt.py)

<details>
<summary><code>def root_ca(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tls_decrypt.root_ca()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.tls_decrypt.root_ca()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[RawError](aembit/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TrustProvider

> Source: [TrustProvider](aembit/apis/trust_provider.py)

<details>
<summary><code>def delete_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.trust_provider.delete_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTrustProviderErrorBody
```

**Async**

```python
try:
    await async_client.trust_provider.delete_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTrustProviderErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteTrustProviderErrorBody](aembit/errors/delete_trust_provider_error.py)&#93;</code>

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
<summary><code>def get_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderDto</code></summary>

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
try:
    response = client.trust_provider.get_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider.get_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProviderErrorBody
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

**OnSuccess**: <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Trust Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetTrustProviderErrorBody](aembit/errors/get_trust_provider_error.py)&#93;</code>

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
<summary><code>def get_trust_providers(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", active: bool | None = None, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderListDto</code></summary>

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
try:
    response = client.trust_provider.get_trust_providers()
    # TODO: Handle 'response' of type TrustProviderListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProvidersErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider.get_trust_providers()
    # TODO: Handle 'response' of type TrustProviderListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProvidersErrorBody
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

**OnSuccess**: <code>[TrustProviderListDto](aembit/models/trust_provider_list_dto.py)</code> -- Page of Trust Providers

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetTrustProvidersErrorBody](aembit/errors/get_trust_providers_error.py)&#93;</code>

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
<summary><code>def patch_trust_provider(id_: UUID, *, x_aembit_resource_set: UUID | None = None, body: TrustProviderPatchDto | TrustProviderPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderDto</code></summary>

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
try:
    response = client.trust_provider.patch_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchTrustProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider.patch_trust_provider(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchTrustProviderErrorBody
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

**OnSuccess**: <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Patched Trust Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchTrustProviderErrorBody](aembit/errors/patch_trust_provider_error.py)&#93;</code>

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
<summary><code>def post_trust_provider(*, x_aembit_resource_set: UUID | None = None, body: TrustProviderDto | TrustProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderDto</code></summary>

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
try:
    response = client.trust_provider.post_trust_provider()
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostTrustProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider.post_trust_provider()
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostTrustProviderErrorBody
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

**OnSuccess**: <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Created Trust Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostTrustProviderErrorBody](aembit/errors/post_trust_provider_error.py)&#93;</code>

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
<summary><code>def put_trust_provider(*, x_aembit_resource_set: UUID | None = None, body: TrustProviderDto | TrustProviderDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderDto</code></summary>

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
try:
    response = client.trust_provider.put_trust_provider()
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutTrustProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider.put_trust_provider()
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutTrustProviderErrorBody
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

**OnSuccess**: <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Updated Trust Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutTrustProviderErrorBody](aembit/errors/put_trust_provider_error.py)&#93;</code>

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
<summary><code>def delete_trust_provider_secret(tp_id: UUID, secret_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.trust_provider_secret.delete_trust_provider_secret(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTrustProviderSecretErrorBody
```

**Async**

```python
try:
    await async_client.trust_provider_secret.delete_trust_provider_secret(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTrustProviderSecretErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteTrustProviderSecretErrorBody](aembit/errors/delete_trust_provider_secret_error.py)&#93;</code>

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
<summary><code>def get_trust_provider_secret(tp_id: UUID, secret_id: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderDto</code></summary>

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
try:
    response = client.trust_provider_secret.get_trust_provider_secret(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProviderSecretErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider_secret.get_trust_provider_secret(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TrustProviderDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProviderSecretErrorBody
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

**OnSuccess**: <code>[TrustProviderDto](aembit/models/trust_provider_dto.py)</code> -- Trust Provider

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetTrustProviderSecretErrorBody](aembit/errors/get_trust_provider_secret_error.py)&#93;</code>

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
<summary><code>def get_trust_providers_secrets(tp_id: UUID, *, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderSecretDtoListDto</code></summary>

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
try:
    response = client.trust_provider_secret.get_trust_providers_secrets(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TrustProviderSecretDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProvidersSecretsErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider_secret.get_trust_providers_secrets(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TrustProviderSecretDtoListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrustProvidersSecretsErrorBody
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

**OnSuccess**: <code>[TrustProviderSecretDtoListDto](aembit/models/trust_provider_secret_dto_list_dto.py)</code> -- Page of Trust Providers Secrets

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetTrustProvidersSecretsErrorBody](aembit/errors/get_trust_providers_secrets_error.py)&#93;</code>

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
<summary><code>def post_trust_provider_secret(tp_id: UUID, *, x_aembit_resource_set: UUID | None = None, body: TrustProviderSecretSlimDto | TrustProviderSecretSlimDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TrustProviderSecretDto</code></summary>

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
try:
    response = client.trust_provider_secret.post_trust_provider_secret(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TrustProviderSecretDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostTrustProviderSecretErrorBody
```

**Async**

```python
try:
    response = await async_client.trust_provider_secret.post_trust_provider_secret(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TrustProviderSecretDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostTrustProviderSecretErrorBody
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

**OnSuccess**: <code>[TrustProviderSecretDto](aembit/models/trust_provider_secret_dto.py)</code> -- Created Trust Provider Secret

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostTrustProviderSecretErrorBody](aembit/errors/post_trust_provider_secret_error.py)&#93;</code>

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
<summary><code>def delete_user(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.user.delete_user(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUserErrorBody
```

**Async**

```python
try:
    await async_client.user.delete_user(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUserErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[DeleteUserErrorBody](aembit/errors/delete_user_error.py)&#93;</code>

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
<summary><code>def get_user(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> UserDto</code></summary>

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
try:
    response = client.user.get_user(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserErrorBody
```

**Async**

```python
try:
    response = await async_client.user.get_user(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserErrorBody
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

**OnSuccess**: <code>[UserDto](aembit/models/user_dto.py)</code> -- User

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetUserErrorBody](aembit/errors/get_user_error.py)&#93;</code>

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
<summary><code>def get_users(*, page: int | None = 1, per_page: int | None = 100, filter_: str | None = "", order: str | None = "", group_by: str | None = "", request_options: RequestOptionsOrDict | None = None) -> UserListDto</code></summary>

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
try:
    response = client.user.get_users()
    # TODO: Handle 'response' of type UserListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUsersErrorBody
```

**Async**

```python
try:
    response = await async_client.user.get_users()
    # TODO: Handle 'response' of type UserListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUsersErrorBody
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

**OnSuccess**: <code>[UserListDto](aembit/models/user_list_dto.py)</code> -- Page of Users

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetUsersErrorBody](aembit/errors/get_users_error.py)&#93;</code>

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
<summary><code>def patch_user(id_: UUID, *, body: UserPatchDto | UserPatchDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UserDto</code></summary>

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
try:
    response = client.user.patch_user(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchUserErrorBody
```

**Async**

```python
try:
    response = await async_client.user.patch_user(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchUserErrorBody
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

**OnSuccess**: <code>[UserDto](aembit/models/user_dto.py)</code> -- Patched User

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PatchUserErrorBody](aembit/errors/patch_user_error.py)&#93;</code>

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
<summary><code>def post_user(*, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UserDto</code></summary>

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
try:
    response = client.user.post_user()
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostUserErrorBody
```

**Async**

```python
try:
    response = await async_client.user.post_user()
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostUserErrorBody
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

**OnSuccess**: <code>[UserDto](aembit/models/user_dto.py)</code> -- Created User

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostUserErrorBody](aembit/errors/post_user_error.py)&#93;</code>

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
<summary><code>def post_user_unlock(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> GenericResponseDto</code></summary>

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
try:
    response = client.user.post_user_unlock(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostUserUnlockErrorBody
```

**Async**

```python
try:
    response = await async_client.user.post_user_unlock(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type GenericResponseDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostUserUnlockErrorBody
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

**OnSuccess**: <code>[GenericResponseDto](aembit/models/generic_response_dto.py)</code> -- Successfully unlocked User

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PostUserUnlockErrorBody](aembit/errors/post_user_unlock_error.py)&#93;</code>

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
<summary><code>def put_user(id_: str, *, body: UserDto | UserDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UserDto</code></summary>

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
try:
    response = client.user.put_user("some example string")
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutUserErrorBody
```

**Async**

```python
try:
    response = await async_client.user.put_user("some example string")
    # TODO: Handle 'response' of type UserDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutUserErrorBody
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

**OnSuccess**: <code>[UserDto](aembit/models/user_dto.py)</code> -- User

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[PutUserErrorBody](aembit/errors/put_user_error.py)&#93;</code>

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
<summary><code>def get_workload_event(id_: UUID, *, x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> EventDto</code></summary>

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
try:
    response = client.workload_event.get_workload_event(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type EventDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkloadEventErrorBody
```

**Async**

```python
try:
    response = await async_client.workload_event.get_workload_event(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type EventDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkloadEventErrorBody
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

**OnSuccess**: <code>[EventDto](aembit/models/event_dto.py)</code> -- Workload Event

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetWorkloadEventErrorBody](aembit/errors/get_workload_event_error.py)&#93;</code>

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
<summary><code>def get_workload_events(*, page: int | None = 1, per_page: int | None = 100, order: str | None = "", search: str | None = "", span_last_minutes: int | None = 0, span_last_hours: int | None = 24, start_date: RFC3339DateTime | None = None, end_date: RFC3339DateTime | None = None, application_protocol: str | None = "", severity: str | None = "", source_workload: list[UUID] | None = None, target_workload: list[UUID] | None = None, user_id: str | None = "", x_aembit_resource_set: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> EventListDto</code></summary>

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
try:
    response = client.workload_event.get_workload_events()
    # TODO: Handle 'response' of type EventListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkloadEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.workload_event.get_workload_events()
    # TODO: Handle 'response' of type EventListDto
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkloadEventsErrorBody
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

**OnSuccess**: <code>[EventListDto](aembit/models/event_list_dto.py)</code> -- Page of Workload Events

**OnError**: <code>[ApiError](aembit/core/exceptions.py)&#91;[GetWorkloadEventsErrorBody](aembit/errors/get_workload_events_error.py)&#93;</code>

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

