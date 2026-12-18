# WhatsappApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**deleteConnection**](WhatsappApi.md#deleteconnection) | **DELETE** /whatsapp/connection | Delete Connection |
| [**embeddedSignup**](WhatsappApi.md#embeddedsignupoperation) | **POST** /whatsapp/embedded-signup | Embedded Signup |
| [**getConnection**](WhatsappApi.md#getconnection) | **GET** /whatsapp/connection | Get Connection |
| [**putConnection**](WhatsappApi.md#putconnection) | **PUT** /whatsapp/connection | Put Connection |



## deleteConnection

> any deleteConnection()

Delete Connection

### Example

```ts
import {
  Configuration,
  WhatsappApi,
} from '@openping/sdk';
import type { DeleteConnectionRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new WhatsappApi(config);

  try {
    const data = await api.deleteConnection();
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


## embeddedSignup

> any embeddedSignup(embeddedSignupRequest)

Embedded Signup

Finish Meta\&#39;s Embedded Signup: the browser sends the pop-up\&#39;s code and IDs.

### Example

```ts
import {
  Configuration,
  WhatsappApi,
} from '@openping/sdk';
import type { EmbeddedSignupOperationRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new WhatsappApi(config);

  const body = {
    // EmbeddedSignupRequest
    embeddedSignupRequest: ...,
  } satisfies EmbeddedSignupOperationRequest;

  try {
    const data = await api.embeddedSignup(body);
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
| **embeddedSignupRequest** | [EmbeddedSignupRequest](EmbeddedSignupRequest.md) |  | |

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


## getConnection

> any getConnection()

Get Connection

Connection status. Any signed-in user may ask — the dashboard gate does — but webhook details only go to someone who can manage it.

### Example

```ts
import {
  Configuration,
  WhatsappApi,
} from '@openping/sdk';
import type { GetConnectionRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new WhatsappApi(config);

  try {
    const data = await api.getConnection();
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


## putConnection

> any putConnection(connectionRequest)

Put Connection

### Example

```ts
import {
  Configuration,
  WhatsappApi,
} from '@openping/sdk';
import type { PutConnectionRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new WhatsappApi(config);

  const body = {
    // ConnectionRequest
    connectionRequest: ...,
  } satisfies PutConnectionRequest;

  try {
    const data = await api.putConnection(body);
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
| **connectionRequest** | [ConnectionRequest](ConnectionRequest.md) |  | |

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

