# \WhatsappAPI

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**DeleteConnection**](WhatsappAPI.md#DeleteConnection) | **Delete** /whatsapp/connection | Delete Connection
[**EmbeddedSignup**](WhatsappAPI.md#EmbeddedSignup) | **Post** /whatsapp/embedded-signup | Embedded Signup
[**GetConnection**](WhatsappAPI.md#GetConnection) | **Get** /whatsapp/connection | Get Connection
[**PutConnection**](WhatsappAPI.md#PutConnection) | **Put** /whatsapp/connection | Put Connection



## DeleteConnection

> interface{} DeleteConnection(ctx).Execute()

Delete Connection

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
	resp, r, err := apiClient.WhatsappAPI.DeleteConnection(context.Background()).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `WhatsappAPI.DeleteConnection``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `DeleteConnection`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `WhatsappAPI.DeleteConnection`: %v\n", resp)
}
```

### Path Parameters

This endpoint does not need any parameter.

### Other Parameters

Other parameters are passed through a pointer to a apiDeleteConnectionRequest struct via the builder pattern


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


## EmbeddedSignup

> interface{} EmbeddedSignup(ctx).EmbeddedSignupRequest(embeddedSignupRequest).Execute()

Embedded Signup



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
	embeddedSignupRequest := *openapiclient.NewEmbeddedSignupRequest("WabaId_example", "PhoneNumberId_example", "Code_example", "Pin_example") // EmbeddedSignupRequest | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.WhatsappAPI.EmbeddedSignup(context.Background()).EmbeddedSignupRequest(embeddedSignupRequest).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `WhatsappAPI.EmbeddedSignup``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `EmbeddedSignup`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `WhatsappAPI.EmbeddedSignup`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiEmbeddedSignupRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **embeddedSignupRequest** | [**EmbeddedSignupRequest**](EmbeddedSignupRequest.md) |  | 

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


## GetConnection

> interface{} GetConnection(ctx).Execute()

Get Connection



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
	resp, r, err := apiClient.WhatsappAPI.GetConnection(context.Background()).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `WhatsappAPI.GetConnection``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetConnection`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `WhatsappAPI.GetConnection`: %v\n", resp)
}
```

### Path Parameters

This endpoint does not need any parameter.

### Other Parameters

Other parameters are passed through a pointer to a apiGetConnectionRequest struct via the builder pattern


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


## PutConnection

> interface{} PutConnection(ctx).ConnectionRequest(connectionRequest).Execute()

Put Connection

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
	connectionRequest := *openapiclient.NewConnectionRequest("WabaId_example", "PhoneNumberId_example") // ConnectionRequest | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.WhatsappAPI.PutConnection(context.Background()).ConnectionRequest(connectionRequest).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `WhatsappAPI.PutConnection``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `PutConnection`: interface{}
	fmt.Fprintf(os.Stdout, "Response from `WhatsappAPI.PutConnection`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiPutConnectionRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **connectionRequest** | [**ConnectionRequest**](ConnectionRequest.md) |  | 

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

