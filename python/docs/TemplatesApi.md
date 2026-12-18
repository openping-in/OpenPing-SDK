# openping.TemplatesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_template**](TemplatesApi.md#create_template) | **POST** /templates | Create Template
[**delete_template**](TemplatesApi.md#delete_template) | **DELETE** /templates/{template_id} | Delete Template
[**list_templates**](TemplatesApi.md#list_templates) | **GET** /templates | List Templates
[**sync_templates**](TemplatesApi.md#sync_templates) | **POST** /templates/sync | Sync Templates
[**update_template**](TemplatesApi.md#update_template) | **PUT** /templates/{template_id} | Update Template
[**upload_media_sample**](TemplatesApi.md#upload_media_sample) | **POST** /templates/media | Upload Media Sample


# **create_template**
> object create_template(template_create)

Create Template

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.template_create import TemplateCreate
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
    api_instance = openping.TemplatesApi(api_client)
    template_create = openping.TemplateCreate() # TemplateCreate | 

    try:
        # Create Template
        api_response = api_instance.create_template(template_create)
        print("The response of TemplatesApi->create_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->create_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_create** | [**TemplateCreate**](TemplateCreate.md)|  | 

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

# **delete_template**
> object delete_template(template_id)

Delete Template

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
    api_instance = openping.TemplatesApi(api_client)
    template_id = 'template_id_example' # str | 

    try:
        # Delete Template
        api_response = api_instance.delete_template(template_id)
        print("The response of TemplatesApi->delete_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->delete_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**|  | 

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

# **list_templates**
> object list_templates(limit=limit, offset=offset, status=status)

List Templates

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
    api_instance = openping.TemplatesApi(api_client)
    limit = 10 # int |  (optional) (default to 10)
    offset = 0 # int |  (optional) (default to 0)
    status = 'status_example' # str |  (optional)

    try:
        # List Templates
        api_response = api_instance.list_templates(limit=limit, offset=offset, status=status)
        print("The response of TemplatesApi->list_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->list_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 10]
 **offset** | **int**|  | [optional] [default to 0]
 **status** | **str**|  | [optional] 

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

# **sync_templates**
> object sync_templates()

Sync Templates

Reconcile local statuses against Meta. Complements the webhook.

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
    api_instance = openping.TemplatesApi(api_client)

    try:
        # Sync Templates
        api_response = api_instance.sync_templates()
        print("The response of TemplatesApi->sync_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->sync_templates: %s\n" % e)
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

# **update_template**
> object update_template(template_id, template_create)

Update Template

Resubmit a template. Meta replaces components wholesale, so the body is
the complete template, not a patch.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import openping
from openping.models.template_create import TemplateCreate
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
    api_instance = openping.TemplatesApi(api_client)
    template_id = 'template_id_example' # str | 
    template_create = openping.TemplateCreate() # TemplateCreate | 

    try:
        # Update Template
        api_response = api_instance.update_template(template_id, template_create)
        print("The response of TemplatesApi->update_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->update_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**|  | 
 **template_create** | [**TemplateCreate**](TemplateCreate.md)|  | 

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

# **upload_media_sample**
> object upload_media_sample(file)

Upload Media Sample

Upload a header sample to Meta and return the handle a template needs.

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
    api_instance = openping.TemplatesApi(api_client)
    file = None # bytes | 

    try:
        # Upload Media Sample
        api_response = api_instance.upload_media_sample(file)
        print("The response of TemplatesApi->upload_media_sample:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->upload_media_sample: %s\n" % e)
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

