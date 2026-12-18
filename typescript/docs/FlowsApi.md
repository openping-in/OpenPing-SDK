# FlowsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**catalogProducts**](FlowsApi.md#catalogproducts) | **GET** /flows/meta/catalogs/{catalog_id}/products | Catalog Products |
| [**catalogs**](FlowsApi.md#catalogs) | **GET** /flows/meta/catalogs | Catalogs |
| [**checkGraph**](FlowsApi.md#checkgraph) | **POST** /flows/check | Check Graph |
| [**createFlow**](FlowsApi.md#createflow) | **POST** /flows | Create Flow |
| [**deleteFlow**](FlowsApi.md#deleteflow) | **DELETE** /flows/{flow_id} | Delete Flow |
| [**getFlow**](FlowsApi.md#getflow) | **GET** /flows/{flow_id} | Get Flow |
| [**listFlows**](FlowsApi.md#listflows) | **GET** /flows | List Flows |
| [**listMedia**](FlowsApi.md#listmedia) | **GET** /flows/media | List Media |
| [**mediaFile**](FlowsApi.md#mediafile) | **GET** /flows/media/{media_id}/file | Media File |
| [**nodeCatalog**](FlowsApi.md#nodecatalog) | **GET** /flows/node-catalog | Node Catalog |
| [**updateFlow**](FlowsApi.md#updateflow) | **PATCH** /flows/{flow_id} | Update Flow |
| [**uploadFlowMedia**](FlowsApi.md#uploadflowmedia) | **POST** /flows/media | Upload Flow Media |
| [**whatsappFlows**](FlowsApi.md#whatsappflows) | **GET** /flows/meta/whatsapp-flows | Whatsapp Flows |



## catalogProducts

> any catalogProducts(catalogId, q)

Catalog Products

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { CatalogProductsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // string
    catalogId: catalogId_example,
    // string (optional)
    q: q_example,
  } satisfies CatalogProductsRequest;

  try {
    const data = await api.catalogProducts(body);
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
| **catalogId** | `string` |  | [Defaults to `undefined`] |
| **q** | `string` |  | [Optional] [Defaults to `&#39;&#39;`] |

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


## catalogs

> any catalogs()

Catalogs

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { CatalogsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  try {
    const data = await api.catalogs();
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


## checkGraph

> any checkGraph(flowGraph)

Check Graph

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { CheckGraphRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // FlowGraph
    flowGraph: ...,
  } satisfies CheckGraphRequest;

  try {
    const data = await api.checkGraph(body);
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
| **flowGraph** | [FlowGraph](FlowGraph.md) |  | |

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


## createFlow

> any createFlow(flowWorkflowCreate)

Create Flow

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { CreateFlowRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // FlowWorkflowCreate
    flowWorkflowCreate: ...,
  } satisfies CreateFlowRequest;

  try {
    const data = await api.createFlow(body);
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
| **flowWorkflowCreate** | [FlowWorkflowCreate](FlowWorkflowCreate.md) |  | |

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


## deleteFlow

> deleteFlow(flowId)

Delete Flow

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { DeleteFlowRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // string
    flowId: flowId_example,
  } satisfies DeleteFlowRequest;

  try {
    const data = await api.deleteFlow(body);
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
| **flowId** | `string` |  | [Defaults to `undefined`] |

### Return type

`void` (Empty response body)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **204** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## getFlow

> any getFlow(flowId)

Get Flow

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { GetFlowRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // string
    flowId: flowId_example,
  } satisfies GetFlowRequest;

  try {
    const data = await api.getFlow(body);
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
| **flowId** | `string` |  | [Defaults to `undefined`] |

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


## listFlows

> any listFlows()

List Flows

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { ListFlowsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  try {
    const data = await api.listFlows();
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


## listMedia

> any listMedia(kind)

List Media

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { ListMediaRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // 'image' | 'video' | 'audio' | 'document' | 'sticker'
    kind: kind_example,
  } satisfies ListMediaRequest;

  try {
    const data = await api.listMedia(body);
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
| **kind** | `image`, `video`, `audio`, `document`, `sticker` |  | [Defaults to `undefined`] [Enum: image, video, audio, document, sticker] |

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


## mediaFile

> any mediaFile(mediaId)

Media File

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { MediaFileRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // string
    mediaId: mediaId_example,
  } satisfies MediaFileRequest;

  try {
    const data = await api.mediaFile(body);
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
| **mediaId** | `string` |  | [Defaults to `undefined`] |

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


## nodeCatalog

> any nodeCatalog()

Node Catalog

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { NodeCatalogRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  try {
    const data = await api.nodeCatalog();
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


## updateFlow

> any updateFlow(flowId, flowWorkflowUpdate)

Update Flow

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { UpdateFlowRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // string
    flowId: flowId_example,
    // FlowWorkflowUpdate
    flowWorkflowUpdate: ...,
  } satisfies UpdateFlowRequest;

  try {
    const data = await api.updateFlow(body);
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
| **flowId** | `string` |  | [Defaults to `undefined`] |
| **flowWorkflowUpdate** | [FlowWorkflowUpdate](FlowWorkflowUpdate.md) |  | |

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


## uploadFlowMedia

> any uploadFlowMedia(kind, file)

Upload Flow Media

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { UploadFlowMediaRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  const body = {
    // 'image' | 'video' | 'audio' | 'document' | 'sticker'
    kind: kind_example,
    // Blob
    file: BINARY_DATA_HERE,
  } satisfies UploadFlowMediaRequest;

  try {
    const data = await api.uploadFlowMedia(body);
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
| **kind** | `image`, `video`, `audio`, `document`, `sticker` |  | [Defaults to `undefined`] [Enum: image, video, audio, document, sticker] |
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
| **201** | Successful Response |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## whatsappFlows

> any whatsappFlows()

Whatsapp Flows

### Example

```ts
import {
  Configuration,
  FlowsApi,
} from '@openping/sdk';
import type { WhatsappFlowsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FlowsApi(config);

  try {
    const data = await api.whatsappFlows();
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

