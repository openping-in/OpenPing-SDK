# openping.BroadcastsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**broadcast_report**](BroadcastsApi.md#broadcast_report) | **GET** /broadcasts/{broadcast_id}/report | Broadcast Report
[**cancel_broadcast**](BroadcastsApi.md#cancel_broadcast) | **POST** /broadcasts/{broadcast_id}/cancel | Cancel Broadcast
[**create_broadcast**](BroadcastsApi.md#create_broadcast) | **POST** /broadcasts | Create Broadcast
[**daily_allowance**](BroadcastsApi.md#daily_allowance) | **GET** /broadcasts/allowance | Daily Allowance
[**export_broadcast**](BroadcastsApi.md#export_broadcast) | **GET** /broadcasts/{broadcast_id}/export.csv | Export Broadcast
[**get_broadcast**](BroadcastsApi.md#get_broadcast) | **GET** /broadcasts/{broadcast_id} | Get Broadcast
[**list_broadcasts**](BroadcastsApi.md#list_broadcasts) | **GET** /broadcasts | List Broadcasts
[**list_sendable_templates**](BroadcastsApi.md#list_sendable_templates) | **GET** /broadcasts/templates | List Sendable Templates
[**pause_broadcast**](BroadcastsApi.md#pause_broadcast) | **POST** /broadcasts/{broadcast_id}/pause | Pause Broadcast
[**preview_broadcast**](BroadcastsApi.md#preview_broadcast) | **POST** /broadcasts/preview | Preview Broadcast
[**retry_broadcast**](BroadcastsApi.md#retry_broadcast) | **POST** /broadcasts/{broadcast_id}/retry | Retry Broadcast
[**send_test**](BroadcastsApi.md#send_test) | **POST** /broadcasts/test | Send Test
[**upload_media**](BroadcastsApi.md#upload_media) | **POST** /broadcasts/media | Upload Media


# **broadcast_report**
> object broadcast_report(broadcast_id)

Broadcast Report

ClickHouse recipient counts matching GET /broadcasts/{id}; briefly delayed after webhooks,
503 if unavailable.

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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_id = 'broadcast_id_example' # str | 

    try:
        # Broadcast Report
        api_response = api_instance.broadcast_report(broadcast_id)
        print("The response of BroadcastsApi->broadcast_report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->broadcast_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_id** | **str**|  | 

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

# **cancel_broadcast**
> object cancel_broadcast(broadcast_id)

Cancel Broadcast

Stop for good. Pending recipients are never sent.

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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_id = 'broadcast_id_example' # str | 

    try:
        # Cancel Broadcast
        api_response = api_instance.cancel_broadcast(broadcast_id)
        print("The response of BroadcastsApi->cancel_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->cancel_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_id** | **str**|  | 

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

# **create_broadcast**
> object create_broadcast(broadcast_create)

Create Broadcast

Queue a template broadcast now or at scheduled_at; poll GET /broadcasts/{id} for worker
progress.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.broadcast_create import BroadcastCreate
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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_create = openping.BroadcastCreate() # BroadcastCreate | 

    try:
        # Create Broadcast
        api_response = api_instance.create_broadcast(broadcast_create)
        print("The response of BroadcastsApi->create_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->create_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_create** | [**BroadcastCreate**](BroadcastCreate.md)|  | 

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

# **daily_allowance**
> object daily_allowance()

Daily Allowance

Meta's daily messaging limit and what is left of it.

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
    api_instance = openping.BroadcastsApi(api_client)

    try:
        # Daily Allowance
        api_response = api_instance.daily_allowance()
        print("The response of BroadcastsApi->daily_allowance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->daily_allowance: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **export_broadcast**
> object export_broadcast(broadcast_id)

Export Broadcast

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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_id = 'broadcast_id_example' # str | 

    try:
        # Export Broadcast
        api_response = api_instance.export_broadcast(broadcast_id)
        print("The response of BroadcastsApi->export_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->export_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_id** | **str**|  | 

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

# **get_broadcast**
> object get_broadcast(broadcast_id, limit=limit, offset=offset, status=status, q=q)

Get Broadcast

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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_id = 'broadcast_id_example' # str | 
    limit = 100 # int |  (optional) (default to 100)
    offset = 0 # int |  (optional) (default to 0)
    status = 'status_example' # str |  (optional)
    q = 'q_example' # str |  (optional)

    try:
        # Get Broadcast
        api_response = api_instance.get_broadcast(broadcast_id, limit=limit, offset=offset, status=status, q=q)
        print("The response of BroadcastsApi->get_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->get_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_id** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 100]
 **offset** | **int**|  | [optional] [default to 0]
 **status** | **str**|  | [optional] 
 **q** | **str**|  | [optional] 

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

# **list_broadcasts**
> object list_broadcasts(limit=limit, offset=offset)

List Broadcasts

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
    api_instance = openping.BroadcastsApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)

    try:
        # List Broadcasts
        api_response = api_instance.list_broadcasts(limit=limit, offset=offset)
        print("The response of BroadcastsApi->list_broadcasts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->list_broadcasts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]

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

# **list_sendable_templates**
> object list_sendable_templates()

List Sendable Templates

Approved templates plus the variables each one needs at send time.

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
    api_instance = openping.BroadcastsApi(api_client)

    try:
        # List Sendable Templates
        api_response = api_instance.list_sendable_templates()
        print("The response of BroadcastsApi->list_sendable_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->list_sendable_templates: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **pause_broadcast**
> object pause_broadcast(broadcast_id)

Pause Broadcast

Stop after the current chunk. Resume continues the pending recipients.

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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_id = 'broadcast_id_example' # str | 

    try:
        # Pause Broadcast
        api_response = api_instance.pause_broadcast(broadcast_id)
        print("The response of BroadcastsApi->pause_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->pause_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_id** | **str**|  | 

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

# **preview_broadcast**
> object preview_broadcast(broadcast_preview)

Preview Broadcast

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.broadcast_preview import BroadcastPreview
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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_preview = openping.BroadcastPreview() # BroadcastPreview | 

    try:
        # Preview Broadcast
        api_response = api_instance.preview_broadcast(broadcast_preview)
        print("The response of BroadcastsApi->preview_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->preview_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_preview** | [**BroadcastPreview**](BroadcastPreview.md)|  | 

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

# **retry_broadcast**
> object retry_broadcast(broadcast_id, include_unknown=include_unknown)

Retry Broadcast

Resume a broadcast that stopped part way. PENDING recipients only,
unless include_unknown is set.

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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_id = 'broadcast_id_example' # str | 
    include_unknown = False # bool | Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. (optional) (default to False)

    try:
        # Retry Broadcast
        api_response = api_instance.retry_broadcast(broadcast_id, include_unknown=include_unknown)
        print("The response of BroadcastsApi->retry_broadcast:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->retry_broadcast: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_id** | **str**|  | 
 **include_unknown** | **bool**| Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. | [optional] [default to False]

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

# **send_test**
> object send_test(broadcast_test)

Send Test

Send the message for real to one contact, without creating a broadcast.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.broadcast_test import BroadcastTest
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
    api_instance = openping.BroadcastsApi(api_client)
    broadcast_test = openping.BroadcastTest() # BroadcastTest | 

    try:
        # Send Test
        api_response = api_instance.send_test(broadcast_test)
        print("The response of BroadcastsApi->send_test:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->send_test: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcast_test** | [**BroadcastTest**](BroadcastTest.md)|  | 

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

# **upload_media**
> object upload_media(file)

Upload Media

Upload an attachment for use as variables.header.media_id. Sends nothing.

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
    api_instance = openping.BroadcastsApi(api_client)
    file = None # bytes | 

    try:
        # Upload Media
        api_response = api_instance.upload_media(file)
        print("The response of BroadcastsApi->upload_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BroadcastsApi->upload_media: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

