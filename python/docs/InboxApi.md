# openping.InboxApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**conversations**](InboxApi.md#conversations) | **GET** /inbox/conversations | Conversations
[**download**](InboxApi.md#download) | **GET** /inbox/media/{asset_id} | Download
[**messages**](InboxApi.md#messages) | **GET** /inbox/conversations/{cid}/messages | Messages
[**read**](InboxApi.md#read) | **POST** /inbox/conversations/{cid}/read | Read
[**retry_download**](InboxApi.md#retry_download) | **POST** /inbox/media/{asset_id}/retry | Retry Download
[**send**](InboxApi.md#send) | **POST** /inbox/conversations/{cid}/messages | Send
[**start_conversation**](InboxApi.md#start_conversation) | **POST** /inbox/conversations | Start Conversation
[**upload**](InboxApi.md#upload) | **POST** /inbox/media | Upload


# **conversations**
> object conversations(q=q, unread=unread, cursor=cursor, limit=limit)

Conversations

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    q = '' # str |  (optional) (default to '')
    unread = False # bool |  (optional) (default to False)
    cursor = 'cursor_example' # str |  (optional)
    limit = 50 # int |  (optional) (default to 50)

    try:
        # Conversations
        api_response = api_instance.conversations(q=q, unread=unread, cursor=cursor, limit=limit)
        print("The response of InboxApi->conversations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->conversations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional] [default to &#39;&#39;]
 **unread** | **bool**|  | [optional] [default to False]
 **cursor** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 50]

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **download**
> object download(asset_id)

Download

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    asset_id = 'asset_id_example' # str | 

    try:
        # Download
        api_response = api_instance.download(asset_id)
        print("The response of InboxApi->download:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **asset_id** | **str**|  | 

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messages**
> object messages(cid, before_seq=before_seq, limit=limit)

Messages

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    cid = 'cid_example' # str | 
    before_seq = 56 # int |  (optional)
    limit = 50 # int |  (optional) (default to 50)

    try:
        # Messages
        api_response = api_instance.messages(cid, before_seq=before_seq, limit=limit)
        print("The response of InboxApi->messages:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->messages: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cid** | **str**|  | 
 **before_seq** | **int**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 50]

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **read**
> object read(cid, read_body)

Read

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.read_body import ReadBody
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    cid = 'cid_example' # str | 
    read_body = openping.ReadBody() # ReadBody | 

    try:
        # Read
        api_response = api_instance.read(cid, read_body)
        print("The response of InboxApi->read:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->read: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cid** | **str**|  | 
 **read_body** | [**ReadBody**](ReadBody.md)|  | 

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **retry_download**
> object retry_download(asset_id)

Retry Download

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    asset_id = 'asset_id_example' # str | 

    try:
        # Retry Download
        api_response = api_instance.retry_download(asset_id)
        print("The response of InboxApi->retry_download:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->retry_download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **asset_id** | **str**|  | 

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send**
> object send(cid, send_body)

Send

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.send_body import SendBody
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    cid = 'cid_example' # str | 
    send_body = openping.SendBody() # SendBody | 

    try:
        # Send
        api_response = api_instance.send(cid, send_body)
        print("The response of InboxApi->send:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->send: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cid** | **str**|  | 
 **send_body** | [**SendBody**](SendBody.md)|  | 

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **start_conversation**
> object start_conversation(start_body)

Start Conversation

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.start_body import StartBody
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    start_body = openping.StartBody() # StartBody | 

    try:
        # Start Conversation
        api_response = api_instance.start_conversation(start_body)
        print("The response of InboxApi->start_conversation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->start_conversation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start_body** | [**StartBody**](StartBody.md)|  | 

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload**
> object upload(kind, file)

Upload

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openping.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = openping.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with openping.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openping.InboxApi(api_client)
    kind = 'kind_example' # str | 
    file = None # bytes | 

    try:
        # Upload
        api_response = api_instance.upload(kind, file)
        print("The response of InboxApi->upload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling InboxApi->upload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **kind** | **str**|  | 
 **file** | **bytes**|  | 

### Return type

**object**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

