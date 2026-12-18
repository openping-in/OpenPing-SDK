# \BroadcastsApi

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



## broadcast_report

> serde_json::Value broadcast_report(broadcast_id)
Broadcast Report

ClickHouse recipient counts matching GET /broadcasts/{id}; briefly delayed after webhooks, 503 if unavailable.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_id** | **String** |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## cancel_broadcast

> serde_json::Value cancel_broadcast(broadcast_id)
Cancel Broadcast

Stop for good. Pending recipients are never sent.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_id** | **String** |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_broadcast

> serde_json::Value create_broadcast(broadcast_create)
Create Broadcast

Queue a template broadcast now or at scheduled_at; poll GET /broadcasts/{id} for worker progress.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_create** | [**BroadcastCreate**](BroadcastCreate.md) |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## daily_allowance

> serde_json::Value daily_allowance()
Daily Allowance

Meta's daily messaging limit and what is left of it.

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


## export_broadcast

> serde_json::Value export_broadcast(broadcast_id)
Export Broadcast

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_id** | **String** |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_broadcast

> serde_json::Value get_broadcast(broadcast_id, limit, offset, status, q)
Get Broadcast

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_id** | **String** |  | [required] |
**limit** | Option<**i32**> |  |  |[default to 100]
**offset** | Option<**i32**> |  |  |[default to 0]
**status** | Option<**String**> |  |  |
**q** | Option<**String**> |  |  |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_broadcasts

> serde_json::Value list_broadcasts(limit, offset)
List Broadcasts

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i32**> |  |  |[default to 20]
**offset** | Option<**i32**> |  |  |[default to 0]

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_sendable_templates

> serde_json::Value list_sendable_templates()
List Sendable Templates

Approved templates plus the variables each one needs at send time.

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


## pause_broadcast

> serde_json::Value pause_broadcast(broadcast_id)
Pause Broadcast

Stop after the current chunk. Resume continues the pending recipients.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_id** | **String** |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## preview_broadcast

> serde_json::Value preview_broadcast(broadcast_preview)
Preview Broadcast

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_preview** | [**BroadcastPreview**](BroadcastPreview.md) |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retry_broadcast

> serde_json::Value retry_broadcast(broadcast_id, include_unknown)
Retry Broadcast

Resume a broadcast that stopped part way. PENDING recipients only, unless include_unknown is set.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_id** | **String** |  | [required] |
**include_unknown** | Option<**bool**> | Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. |  |[default to false]

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## send_test

> serde_json::Value send_test(broadcast_test)
Send Test

Send the message for real to one contact, without creating a broadcast.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**broadcast_test** | [**BroadcastTest**](BroadcastTest.md) |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## upload_media

> serde_json::Value upload_media(file)
Upload Media

Upload an attachment for use as variables.header.media_id. Sends nothing.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**file** | **std::path::PathBuf** |  | [required] |

### Return type

[**serde_json::Value**](serde_json::Value.md)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: multipart/form-data
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

