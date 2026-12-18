# openping.WhatsappApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_connection**](WhatsappApi.md#delete_connection) | **DELETE** /whatsapp/connection | Delete Connection
[**embedded_signup**](WhatsappApi.md#embedded_signup) | **POST** /whatsapp/embedded-signup | Embedded Signup
[**get_connection**](WhatsappApi.md#get_connection) | **GET** /whatsapp/connection | Get Connection
[**put_connection**](WhatsappApi.md#put_connection) | **PUT** /whatsapp/connection | Put Connection


# **delete_connection**
> object delete_connection()

Delete Connection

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
    api_instance = openping.WhatsappApi(api_client)

    try:
        # Delete Connection
        api_response = api_instance.delete_connection()
        print("The response of WhatsappApi->delete_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsappApi->delete_connection: %s\n" % e)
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

# **embedded_signup**
> object embedded_signup(embedded_signup_request)

Embedded Signup

Finish Meta's Embedded Signup: the browser sends the pop-up's code and IDs.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.embedded_signup_request import EmbeddedSignupRequest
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
    api_instance = openping.WhatsappApi(api_client)
    embedded_signup_request = openping.EmbeddedSignupRequest() # EmbeddedSignupRequest | 

    try:
        # Embedded Signup
        api_response = api_instance.embedded_signup(embedded_signup_request)
        print("The response of WhatsappApi->embedded_signup:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsappApi->embedded_signup: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **embedded_signup_request** | [**EmbeddedSignupRequest**](EmbeddedSignupRequest.md)|  | 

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

# **get_connection**
> object get_connection()

Get Connection

Connection status. Any signed-in user may ask — the dashboard gate
does — but webhook details only go to someone who can manage it.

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
    api_instance = openping.WhatsappApi(api_client)

    try:
        # Get Connection
        api_response = api_instance.get_connection()
        print("The response of WhatsappApi->get_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsappApi->get_connection: %s\n" % e)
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

# **put_connection**
> object put_connection(connection_request)

Put Connection

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.connection_request import ConnectionRequest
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
    api_instance = openping.WhatsappApi(api_client)
    connection_request = openping.ConnectionRequest() # ConnectionRequest | 

    try:
        # Put Connection
        api_response = api_instance.put_connection(connection_request)
        print("The response of WhatsappApi->put_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsappApi->put_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **connection_request** | [**ConnectionRequest**](ConnectionRequest.md)|  | 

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

