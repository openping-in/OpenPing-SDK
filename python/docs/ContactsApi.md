# openping.ContactsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_contact**](ContactsApi.md#create_contact) | **POST** /contacts | Create Contact
[**create_upload**](ContactsApi.md#create_upload) | **POST** /contacts/uploads | Create Upload
[**get_upload**](ContactsApi.md#get_upload) | **GET** /contacts/uploads/{upload_id} | Get Upload
[**list_contacts**](ContactsApi.md#list_contacts) | **GET** /contacts | List Contacts
[**list_uploads**](ContactsApi.md#list_uploads) | **GET** /contacts/uploads | List Uploads
[**opt_in_contact**](ContactsApi.md#opt_in_contact) | **DELETE** /contacts/{contact_id}/opt-out | Opt In Contact
[**opt_out_contact**](ContactsApi.md#opt_out_contact) | **PUT** /contacts/{contact_id}/opt-out | Opt Out Contact
[**read_headers**](ContactsApi.md#read_headers) | **POST** /contacts/uploads/headers | Read Headers


# **create_contact**
> object create_contact(contact_create)

Create Contact

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.contact_create import ContactCreate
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
    api_instance = openping.ContactsApi(api_client)
    contact_create = openping.ContactCreate() # ContactCreate | 

    try:
        # Create Contact
        api_response = api_instance.create_contact(contact_create)
        print("The response of ContactsApi->create_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->create_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **contact_create** | [**ContactCreate**](ContactCreate.md)|  | 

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

# **create_upload**
> object create_upload(file_name, mapping=mapping)

Create Upload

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
    api_instance = openping.ContactsApi(api_client)
    file_name = 'file_name_example' # str | 
    mapping = 'mapping_example' # str |  (optional)

    try:
        # Create Upload
        api_response = api_instance.create_upload(file_name, mapping=mapping)
        print("The response of ContactsApi->create_upload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->create_upload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_name** | **str**|  | 
 **mapping** | **str**|  | [optional] 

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

# **get_upload**
> object get_upload(upload_id)

Get Upload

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
    api_instance = openping.ContactsApi(api_client)
    upload_id = 'upload_id_example' # str | 

    try:
        # Get Upload
        api_response = api_instance.get_upload(upload_id)
        print("The response of ContactsApi->get_upload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->get_upload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **upload_id** | **str**|  | 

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

# **list_contacts**
> object list_contacts(limit=limit, offset=offset, q=q, sort=sort, order=order)

List Contacts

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
    api_instance = openping.ContactsApi(api_client)
    limit = 10 # int |  (optional) (default to 10)
    offset = 0 # int |  (optional) (default to 0)
    q = 'q_example' # str |  (optional)
    sort = 'id' # str |  (optional) (default to 'id')
    order = 'desc' # str |  (optional) (default to 'desc')

    try:
        # List Contacts
        api_response = api_instance.list_contacts(limit=limit, offset=offset, q=q, sort=sort, order=order)
        print("The response of ContactsApi->list_contacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->list_contacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 10]
 **offset** | **int**|  | [optional] [default to 0]
 **q** | **str**|  | [optional] 
 **sort** | **str**|  | [optional] [default to &#39;id&#39;]
 **order** | **str**|  | [optional] [default to &#39;desc&#39;]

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

# **list_uploads**
> object list_uploads(limit=limit, offset=offset)

List Uploads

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
    api_instance = openping.ContactsApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)

    try:
        # List Uploads
        api_response = api_instance.list_uploads(limit=limit, offset=offset)
        print("The response of ContactsApi->list_uploads:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->list_uploads: %s\n" % e)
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

# **opt_in_contact**
> object opt_in_contact(contact_id)

Opt In Contact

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
    api_instance = openping.ContactsApi(api_client)
    contact_id = 'contact_id_example' # str | 

    try:
        # Opt In Contact
        api_response = api_instance.opt_in_contact(contact_id)
        print("The response of ContactsApi->opt_in_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->opt_in_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **contact_id** | **str**|  | 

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

# **opt_out_contact**
> object opt_out_contact(contact_id)

Opt Out Contact

Exclude this number from every future broadcast.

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
    api_instance = openping.ContactsApi(api_client)
    contact_id = 'contact_id_example' # str | 

    try:
        # Opt Out Contact
        api_response = api_instance.opt_out_contact(contact_id)
        print("The response of ContactsApi->opt_out_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->opt_out_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **contact_id** | **str**|  | 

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

# **read_headers**
> object read_headers(file_name)

Read Headers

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
    api_instance = openping.ContactsApi(api_client)
    file_name = 'file_name_example' # str | 

    try:
        # Read Headers
        api_response = api_instance.read_headers(file_name)
        print("The response of ContactsApi->read_headers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->read_headers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_name** | **str**|  | 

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

