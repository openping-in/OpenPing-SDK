# \BroadcastsAPI

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**BroadcastReport**](BroadcastsAPI.md#BroadcastReport) | **Get** /broadcasts/{broadcast_id}/report | Broadcast Report
[**CancelBroadcast**](BroadcastsAPI.md#CancelBroadcast) | **Post** /broadcasts/{broadcast_id}/cancel | Cancel Broadcast
[**CreateBroadcast**](BroadcastsAPI.md#CreateBroadcast) | **Post** /broadcasts | Create Broadcast
[**DailyAllowance**](BroadcastsAPI.md#DailyAllowance) | **Get** /broadcasts/allowance | Daily Allowance
[**ExportBroadcast**](BroadcastsAPI.md#ExportBroadcast) | **Get** /broadcasts/{broadcast_id}/export.csv | Export Broadcast
[**GetBroadcast**](BroadcastsAPI.md#GetBroadcast) | **Get** /broadcasts/{broadcast_id} | Get Broadcast
[**ListBroadcasts**](BroadcastsAPI.md#ListBroadcasts) | **Get** /broadcasts | List Broadcasts
[**ListSendableTemplates**](BroadcastsAPI.md#ListSendableTemplates) | **Get** /broadcasts/templates | List Sendable Templates
[**PauseBroadcast**](BroadcastsAPI.md#PauseBroadcast) | **Post** /broadcasts/{broadcast_id}/pause | Pause Broadcast
[**PreviewBroadcast**](BroadcastsAPI.md#PreviewBroadcast) | **Post** /broadcasts/preview | Preview Broadcast
[**RetryBroadcast**](BroadcastsAPI.md#RetryBroadcast) | **Post** /broadcasts/{broadcast_id}/retry | Retry Broadcast
[**SendTest**](BroadcastsAPI.md#SendTest) | **Post** /broadcasts/test | Send Test
[**UploadMedia**](BroadcastsAPI.md#UploadMedia) | **Post** /broadcasts/media | Upload Media



## BroadcastReport

> interface{} BroadcastReport(ctx, broadcastId).Execute()

Broadcast Report



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastId := "broadcastId_example" // string | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.BroadcastReport(context.Background(), broadcastId).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.BroadcastReport``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `BroadcastReport`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.BroadcastReport`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**broadcastId** | **string** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiBroadcastReportRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------


### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## CancelBroadcast

> interface{} CancelBroadcast(ctx, broadcastId).Execute()

Cancel Broadcast



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastId := "broadcastId_example" // string | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.CancelBroadcast(context.Background(), broadcastId).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.CancelBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `CancelBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.CancelBroadcast`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**broadcastId** | **string** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiCancelBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------


### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## CreateBroadcast

> interface{} CreateBroadcast(ctx).BroadcastCreate(broadcastCreate).Execute()

Create Broadcast



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastCreate := *openapiclient.NewBroadcastCreate("Name_example", "TemplateId_example") // BroadcastCreate | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.CreateBroadcast(context.Background()).BroadcastCreate(broadcastCreate).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.CreateBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `CreateBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.CreateBroadcast`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiCreateBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcastCreate** | [**BroadcastCreate**](BroadcastCreate.md) |  | 

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## DailyAllowance

> interface{} DailyAllowance(ctx).Execute()

Daily Allowance



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.DailyAllowance(context.Background()).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.DailyAllowance``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `DailyAllowance`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.DailyAllowance`: %v\n", resp)
}
```

### Path Parameters

This endpoint does not need any parameter.

### Other Parameters

Other parameters are passed through a pointer to a apiDailyAllowanceRequest struct via the builder pattern


### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ExportBroadcast

> interface{} ExportBroadcast(ctx, broadcastId).Execute()

Export Broadcast

### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastId := "broadcastId_example" // string | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.ExportBroadcast(context.Background(), broadcastId).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.ExportBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ExportBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.ExportBroadcast`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**broadcastId** | **string** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiExportBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------


### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## GetBroadcast

> interface{} GetBroadcast(ctx, broadcastId).Limit(limit).Offset(offset).Status(status).Q(q).Execute()

Get Broadcast

### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastId := "broadcastId_example" // string | 
	limit := int32(56) // int32 |  (optional) (default to 100)
	offset := int32(56) // int32 |  (optional) (default to 0)
	status := "status_example" // string |  (optional)
	q := "q_example" // string |  (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.GetBroadcast(context.Background(), broadcastId).Limit(limit).Offset(offset).Status(status).Q(q).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.GetBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.GetBroadcast`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**broadcastId** | **string** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiGetBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------

 **limit** | **int32** |  | [default to 100]
 **offset** | **int32** |  | [default to 0]
 **status** | **string** |  | 
 **q** | **string** |  | 

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ListBroadcasts

> interface{} ListBroadcasts(ctx).Limit(limit).Offset(offset).Execute()

List Broadcasts

### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	limit := int32(56) // int32 |  (optional) (default to 20)
	offset := int32(56) // int32 |  (optional) (default to 0)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.ListBroadcasts(context.Background()).Limit(limit).Offset(offset).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.ListBroadcasts``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListBroadcasts`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.ListBroadcasts`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiListBroadcastsRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int32** |  | [default to 20]
 **offset** | **int32** |  | [default to 0]

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ListSendableTemplates

> interface{} ListSendableTemplates(ctx).Execute()

List Sendable Templates



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.ListSendableTemplates(context.Background()).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.ListSendableTemplates``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListSendableTemplates`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.ListSendableTemplates`: %v\n", resp)
}
```

### Path Parameters

This endpoint does not need any parameter.

### Other Parameters

Other parameters are passed through a pointer to a apiListSendableTemplatesRequest struct via the builder pattern


### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## PauseBroadcast

> interface{} PauseBroadcast(ctx, broadcastId).Execute()

Pause Broadcast



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastId := "broadcastId_example" // string | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.PauseBroadcast(context.Background(), broadcastId).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.PauseBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `PauseBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.PauseBroadcast`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**broadcastId** | **string** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiPauseBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------


### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## PreviewBroadcast

> interface{} PreviewBroadcast(ctx).BroadcastPreview(broadcastPreview).Execute()

Preview Broadcast

### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastPreview := *openapiclient.NewBroadcastPreview("TemplateId_example") // BroadcastPreview | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.PreviewBroadcast(context.Background()).BroadcastPreview(broadcastPreview).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.PreviewBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `PreviewBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.PreviewBroadcast`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiPreviewBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcastPreview** | [**BroadcastPreview**](BroadcastPreview.md) |  | 

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## RetryBroadcast

> interface{} RetryBroadcast(ctx, broadcastId).IncludeUnknown(includeUnknown).Execute()

Retry Broadcast



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastId := "broadcastId_example" // string | 
	includeUnknown := true // bool | Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. (optional) (default to false)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.RetryBroadcast(context.Background(), broadcastId).IncludeUnknown(includeUnknown).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.RetryBroadcast``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `RetryBroadcast`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.RetryBroadcast`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**broadcastId** | **string** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiRetryBroadcastRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------

 **includeUnknown** | **bool** | Also re-send recipients left IN_FLIGHT by a fan-out that died before recording an outcome. Meta may already have accepted these, so this can duplicate. | [default to false]

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## SendTest

> interface{} SendTest(ctx).BroadcastTest(broadcastTest).Execute()

Send Test



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	broadcastTest := *openapiclient.NewBroadcastTest("TemplateId_example") // BroadcastTest | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.SendTest(context.Background()).BroadcastTest(broadcastTest).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.SendTest``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `SendTest`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.SendTest`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiSendTestRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broadcastTest** | [**BroadcastTest**](BroadcastTest.md) |  | 

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## UploadMedia

> interface{} UploadMedia(ctx).File(file).Execute()

Upload Media



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	file := os.NewFile(1234, "some_file") // *os.File | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.BroadcastsAPI.UploadMedia(context.Background()).File(file).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `BroadcastsAPI.UploadMedia``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `UploadMedia`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `BroadcastsAPI.UploadMedia`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiUploadMediaRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | ***os.File** |  | 

### Return type

**interface{}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: multipart/form-data
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

