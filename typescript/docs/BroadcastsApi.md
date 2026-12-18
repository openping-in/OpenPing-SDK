# BroadcastsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**broadcastReport**](BroadcastsApi.md#broadcastreport) | **GET** /broadcasts/{broadcast_id}/report | Broadcast Report |
| [**cancelBroadcast**](BroadcastsApi.md#cancelbroadcast) | **POST** /broadcasts/{broadcast_id}/cancel | Cancel Broadcast |
| [**createBroadcast**](BroadcastsApi.md#createbroadcast) | **POST** /broadcasts | Create Broadcast |
| [**dailyAllowance**](BroadcastsApi.md#dailyallowance) | **GET** /broadcasts/allowance | Daily Allowance |
| [**exportBroadcast**](BroadcastsApi.md#exportbroadcast) | **GET** /broadcasts/{broadcast_id}/export.csv | Export Broadcast |
| [**getBroadcast**](BroadcastsApi.md#getbroadcast) | **GET** /broadcasts/{broadcast_id} | Get Broadcast |
| [**listBroadcasts**](BroadcastsApi.md#listbroadcasts) | **GET** /broadcasts | List Broadcasts |
| [**listSendableTemplates**](BroadcastsApi.md#listsendabletemplates) | **GET** /broadcasts/templates | List Sendable Templates |
| [**pauseBroadcast**](BroadcastsApi.md#pausebroadcast) | **POST** /broadcasts/{broadcast_id}/pause | Pause Broadcast |
| [**previewBroadcast**](BroadcastsApi.md#previewbroadcast) | **POST** /broadcasts/preview | Preview Broadcast |
| [**retryBroadcast**](BroadcastsApi.md#retrybroadcast) | **POST** /broadcasts/{broadcast_id}/retry | Retry Broadcast |
| [**sendTest**](BroadcastsApi.md#sendtest) | **POST** /broadcasts/test | Send Test |
| [**uploadMedia**](BroadcastsApi.md#uploadmedia) | **POST** /broadcasts/media | Upload Media |



## broadcastReport

> any broadcastReport(broadcastId)

Broadcast Report

ClickHouse recipient counts matching GET /broadcasts/{id}; briefly delayed after webhooks, 503 if unavailable.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { BroadcastReportRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // string
    broadcastId: broadcastId_example,
  } satisfies BroadcastReportRequest;

  try {
    const data = await api.broadcastReport(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastId** | `string` |  | [Defaults to `undefined`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## cancelBroadcast

> any cancelBroadcast(broadcastId)

Cancel Broadcast

Stop for good. Pending recipients are never sent.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { CancelBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // string
    broadcastId: broadcastId_example,
  } satisfies CancelBroadcastRequest;

  try {
    const data = await api.cancelBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastId** | `string` |  | [Defaults to `undefined`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## createBroadcast

> any createBroadcast(broadcastCreate)

Create Broadcast

Queue a template broadcast now or at scheduled_at; poll GET /broadcasts/{id} for worker progress.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { CreateBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // BroadcastCreate
    broadcastCreate: ...,
  } satisfies CreateBroadcastRequest;

  try {
    const data = await api.createBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastCreate** | [BroadcastCreate](BroadcastCreate.md) |  | |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## dailyAllowance

> any dailyAllowance()

Daily Allowance

Meta\&#39;s daily messaging limit and what is left of it.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { DailyAllowanceRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  try {
    const data = await api.dailyAllowance();
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters

This endpoint does not need any parameter.

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## exportBroadcast

> any exportBroadcast(broadcastId)

Export Broadcast

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { ExportBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // string
    broadcastId: broadcastId_example,
  } satisfies ExportBroadcastRequest;

  try {
    const data = await api.exportBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastId** | `string` |  | [Defaults to `undefined`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## getBroadcast

> any getBroadcast(broadcastId, limit, offset, status, q)

Get Broadcast

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { GetBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // string
    broadcastId: broadcastId_example,
    // number (optional)
    limit: 56,
    // number (optional)
    offset: 56,
    // 'PENDING' | 'IN_FLIGHT' | 'SKIPPED' | 'SENT' | 'FAILED' | 'DELIVERED' | 'READ' (optional)
    status: status_example,
    // string (optional)
    q: q_example,
  } satisfies GetBroadcastRequest;

  try {
    const data = await api.getBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastId** | `string` |  | [Defaults to `undefined`] |
| **limit** | `number` |  | [Optional] [Defaults to `100`] |
| **offset** | `number` |  | [Optional] [Defaults to `0`] |
| **status** | `PENDING`, `IN_FLIGHT`, `SKIPPED`, `SENT`, `FAILED`, `DELIVERED`, `READ` |  | [Optional] [Defaults to `undefined`] [Enum: PENDING, IN_FLIGHT, SKIPPED, SENT, FAILED, DELIVERED, READ] |
| **q** | `string` |  | [Optional] [Defaults to `undefined`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## listBroadcasts

> any listBroadcasts(limit, offset)

List Broadcasts

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { ListBroadcastsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // number (optional)
    limit: 56,
    // number (optional)
    offset: 56,
  } satisfies ListBroadcastsRequest;

  try {
    const data = await api.listBroadcasts(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **limit** | `number` |  | [Optional] [Defaults to `20`] |
| **offset** | `number` |  | [Optional] [Defaults to `0`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## listSendableTemplates

> any listSendableTemplates()

List Sendable Templates

Approved templates plus the variables each one needs at send time.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { ListSendableTemplatesRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  try {
    const data = await api.listSendableTemplates();
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters

This endpoint does not need any parameter.

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## pauseBroadcast

> any pauseBroadcast(broadcastId)

Pause Broadcast

Stop after the current chunk. Resume continues the pending recipients.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { PauseBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // string
    broadcastId: broadcastId_example,
  } satisfies PauseBroadcastRequest;

  try {
    const data = await api.pauseBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastId** | `string` |  | [Defaults to `undefined`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## previewBroadcast

> any previewBroadcast(broadcastPreview)

Preview Broadcast

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { PreviewBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // BroadcastPreview
    broadcastPreview: ...,
  } satisfies PreviewBroadcastRequest;

  try {
    const data = await api.previewBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastPreview** | [BroadcastPreview](BroadcastPreview.md) |  | |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## retryBroadcast

> any retryBroadcast(broadcastId, includeUnknown)

Retry Broadcast

Resume a broadcast that stopped part way. PENDING recipients only, unless include_unknown is set.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { RetryBroadcastRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // string
    broadcastId: broadcastId_example,
    // boolean | Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. (optional)
    includeUnknown: true,
  } satisfies RetryBroadcastRequest;

  try {
    const data = await api.retryBroadcast(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastId** | `string` |  | [Defaults to `undefined`] |
| **includeUnknown** | `boolean` | Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. | [Optional] [Defaults to `false`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## sendTest

> any sendTest(broadcastTest)

Send Test

Send the message for real to one contact, without creating a broadcast.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { SendTestRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // BroadcastTest
    broadcastTest: ...,
  } satisfies SendTestRequest;

  try {
    const data = await api.sendTest(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **broadcastTest** | [BroadcastTest](BroadcastTest.md) |  | |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## uploadMedia

> any uploadMedia(file)

Upload Media

Upload an attachment for use as variables.header.media_id. Sends nothing.

### Example

```ts
import {
  Configuration,
  BroadcastsApi,
} from '@openping/sdk';
import type { UploadMediaRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new BroadcastsApi(config);

  const body = {
    // Blob
    file: BINARY_DATA_HERE,
  } satisfies UploadMediaRequest;

  try {
    const data = await api.uploadMedia(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **file** | `Blob` |  | [Defaults to `undefined`] |

### Return type

**any**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

