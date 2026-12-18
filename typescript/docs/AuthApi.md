# AuthApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**me**](AuthApi.md#me) | **GET** /auth/me | Me |



## me

> any me()

Me

### Example

```ts
import {
  Configuration,
  AuthApi,
} from '@openping/sdk';
import type { MeRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new AuthApi(config);

  try {
    const data = await api.me();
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

