# ContactsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**createContact**](ContactsApi.md#createcontact) | **POST** /contacts | Create Contact |
| [**createUpload**](ContactsApi.md#createupload) | **POST** /contacts/uploads | Create Upload |
| [**getUpload**](ContactsApi.md#getupload) | **GET** /contacts/uploads/{upload_id} | Get Upload |
| [**listContacts**](ContactsApi.md#listcontacts) | **GET** /contacts | List Contacts |
| [**listUploads**](ContactsApi.md#listuploads) | **GET** /contacts/uploads | List Uploads |
| [**optInContact**](ContactsApi.md#optincontact) | **DELETE** /contacts/{contact_id}/opt-out | Opt In Contact |
| [**optOutContact**](ContactsApi.md#optoutcontact) | **PUT** /contacts/{contact_id}/opt-out | Opt Out Contact |
| [**readHeaders**](ContactsApi.md#readheaders) | **POST** /contacts/uploads/headers | Read Headers |



## createContact

> any createContact(contactCreate)

Create Contact

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { CreateContactRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // ContactCreate
    contactCreate: ...,
  } satisfies CreateContactRequest;

  try {
    const data = await api.createContact(body);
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
| **contactCreate** | [ContactCreate](ContactCreate.md) |  | |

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


## createUpload

> any createUpload(fileName, mapping)

Create Upload

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { CreateUploadRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // string
    fileName: fileName_example,
    // string (optional)
    mapping: mapping_example,
  } satisfies CreateUploadRequest;

  try {
    const data = await api.createUpload(body);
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
| **fileName** | `string` |  | [Defaults to `undefined`] |
| **mapping** | `string` |  | [Optional] [Defaults to `undefined`] |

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


## getUpload

> any getUpload(uploadId)

Get Upload

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { GetUploadRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // string
    uploadId: uploadId_example,
  } satisfies GetUploadRequest;

  try {
    const data = await api.getUpload(body);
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
| **uploadId** | `string` |  | [Defaults to `undefined`] |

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


## listContacts

> any listContacts(limit, offset, q, sort, order)

List Contacts

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { ListContactsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // number (optional)
    limit: 56,
    // number (optional)
    offset: 56,
    // string (optional)
    q: q_example,
    // string (optional)
    sort: sort_example,
    // string (optional)
    order: order_example,
  } satisfies ListContactsRequest;

  try {
    const data = await api.listContacts(body);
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
| **limit** | `number` |  | [Optional] [Defaults to `10`] |
| **offset** | `number` |  | [Optional] [Defaults to `0`] |
| **q** | `string` |  | [Optional] [Defaults to `undefined`] |
| **sort** | `string` |  | [Optional] [Defaults to `&#39;id&#39;`] |
| **order** | `string` |  | [Optional] [Defaults to `&#39;desc&#39;`] |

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


## listUploads

> any listUploads(limit, offset)

List Uploads

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { ListUploadsRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // number (optional)
    limit: 56,
    // number (optional)
    offset: 56,
  } satisfies ListUploadsRequest;

  try {
    const data = await api.listUploads(body);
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


## optInContact

> any optInContact(contactId)

Opt In Contact

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { OptInContactRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // string
    contactId: contactId_example,
  } satisfies OptInContactRequest;

  try {
    const data = await api.optInContact(body);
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
| **contactId** | `string` |  | [Defaults to `undefined`] |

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


## optOutContact

> any optOutContact(contactId)

Opt Out Contact

Exclude this number from every future broadcast.

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { OptOutContactRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // string
    contactId: contactId_example,
  } satisfies OptOutContactRequest;

  try {
    const data = await api.optOutContact(body);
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
| **contactId** | `string` |  | [Defaults to `undefined`] |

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


## readHeaders

> any readHeaders(fileName)

Read Headers

### Example

```ts
import {
  Configuration,
  ContactsApi,
} from '@openping/sdk';
import type { ReadHeadersRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new ContactsApi(config);

  const body = {
    // string
    fileName: fileName_example,
  } satisfies ReadHeadersRequest;

  try {
    const data = await api.readHeaders(body);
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
| **fileName** | `string` |  | [Defaults to `undefined`] |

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

