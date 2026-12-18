# \WhatsappApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_connection**](WhatsappApi.md#delete_connection) | **DELETE** /whatsapp/connection | Delete Connection
[**embedded_signup**](WhatsappApi.md#embedded_signup) | **POST** /whatsapp/embedded-signup | Embedded Signup
[**get_connection**](WhatsappApi.md#get_connection) | **GET** /whatsapp/connection | Get Connection
[**put_connection**](WhatsappApi.md#put_connection) | **PUT** /whatsapp/connection | Put Connection



## delete_connection

> serde_json::Value delete_connection()
Delete Connection

### Parameters

This endpoint does not need any parameter.

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## embedded_signup

> serde_json::Value embedded_signup(embedded_signup_request)
Embedded Signup

Finish Meta's Embedded Signup: the browser sends the pop-up's code and IDs.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**embedded_signup_request** | [**EmbeddedSignupRequest**](EmbeddedSignupRequest.md) |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_connection

> serde_json::Value get_connection()
Get Connection

Connection status. Any signed-in user may ask — the dashboard gate does — but webhook details only go to someone who can manage it.

### Parameters

This endpoint does not need any parameter.

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## put_connection

> serde_json::Value put_connection(connection_request)
Put Connection

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**connection_request** | [**ConnectionRequest**](ConnectionRequest.md) |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

