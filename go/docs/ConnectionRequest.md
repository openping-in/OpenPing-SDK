# ConnectionRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**WabaId** | **string** |  | 
**PhoneNumberId** | **string** |  | 
**AccessToken** | Pointer to **NullableString** |  | [optional] 
**AppSecret** | Pointer to **NullableString** |  | [optional] 
**WebhookVerifyToken** | Pointer to **NullableString** |  | [optional] 

## Methods

### NewConnectionRequest

`func NewConnectionRequest(wabaId string, phoneNumberId string, ) *ConnectionRequest`

NewConnectionRequest instantiates a new ConnectionRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewConnectionRequestWithDefaults

`func NewConnectionRequestWithDefaults() *ConnectionRequest`

NewConnectionRequestWithDefaults instantiates a new ConnectionRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetWabaId

`func (o *ConnectionRequest) GetWabaId() string`

GetWabaId returns the WabaId field if non-nil, zero value otherwise.

### GetWabaIdOk

`func (o *ConnectionRequest) GetWabaIdOk() (*string, bool)`

GetWabaIdOk returns a tuple with the WabaId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWabaId

`func (o *ConnectionRequest) SetWabaId(v string)`

SetWabaId sets WabaId field to given value.


### GetPhoneNumberId

`func (o *ConnectionRequest) GetPhoneNumberId() string`

GetPhoneNumberId returns the PhoneNumberId field if non-nil, zero value otherwise.

### GetPhoneNumberIdOk

`func (o *ConnectionRequest) GetPhoneNumberIdOk() (*string, bool)`

GetPhoneNumberIdOk returns a tuple with the PhoneNumberId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPhoneNumberId

`func (o *ConnectionRequest) SetPhoneNumberId(v string)`

SetPhoneNumberId sets PhoneNumberId field to given value.


### GetAccessToken

`func (o *ConnectionRequest) GetAccessToken() string`

GetAccessToken returns the AccessToken field if non-nil, zero value otherwise.

### GetAccessTokenOk

`func (o *ConnectionRequest) GetAccessTokenOk() (*string, bool)`

GetAccessTokenOk returns a tuple with the AccessToken field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAccessToken

`func (o *ConnectionRequest) SetAccessToken(v string)`

SetAccessToken sets AccessToken field to given value.

### HasAccessToken

`func (o *ConnectionRequest) HasAccessToken() bool`

HasAccessToken returns a boolean if a field has been set.

### SetAccessTokenNil

`func (o *ConnectionRequest) SetAccessTokenNil(b bool)`

 SetAccessTokenNil sets the value for AccessToken to be an explicit nil

### UnsetAccessToken
`func (o *ConnectionRequest) UnsetAccessToken()`

UnsetAccessToken ensures that no value is present for AccessToken, not even an explicit nil
### GetAppSecret

`func (o *ConnectionRequest) GetAppSecret() string`

GetAppSecret returns the AppSecret field if non-nil, zero value otherwise.

### GetAppSecretOk

`func (o *ConnectionRequest) GetAppSecretOk() (*string, bool)`

GetAppSecretOk returns a tuple with the AppSecret field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAppSecret

`func (o *ConnectionRequest) SetAppSecret(v string)`

SetAppSecret sets AppSecret field to given value.

### HasAppSecret

`func (o *ConnectionRequest) HasAppSecret() bool`

HasAppSecret returns a boolean if a field has been set.

### SetAppSecretNil

`func (o *ConnectionRequest) SetAppSecretNil(b bool)`

 SetAppSecretNil sets the value for AppSecret to be an explicit nil

### UnsetAppSecret
`func (o *ConnectionRequest) UnsetAppSecret()`

UnsetAppSecret ensures that no value is present for AppSecret, not even an explicit nil
### GetWebhookVerifyToken

`func (o *ConnectionRequest) GetWebhookVerifyToken() string`

GetWebhookVerifyToken returns the WebhookVerifyToken field if non-nil, zero value otherwise.

### GetWebhookVerifyTokenOk

`func (o *ConnectionRequest) GetWebhookVerifyTokenOk() (*string, bool)`

GetWebhookVerifyTokenOk returns a tuple with the WebhookVerifyToken field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWebhookVerifyToken

`func (o *ConnectionRequest) SetWebhookVerifyToken(v string)`

SetWebhookVerifyToken sets WebhookVerifyToken field to given value.

### HasWebhookVerifyToken

`func (o *ConnectionRequest) HasWebhookVerifyToken() bool`

HasWebhookVerifyToken returns a boolean if a field has been set.

### SetWebhookVerifyTokenNil

`func (o *ConnectionRequest) SetWebhookVerifyTokenNil(b bool)`

 SetWebhookVerifyTokenNil sets the value for WebhookVerifyToken to be an explicit nil

### UnsetWebhookVerifyToken
`func (o *ConnectionRequest) UnsetWebhookVerifyToken()`

UnsetWebhookVerifyToken ensures that no value is present for WebhookVerifyToken, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


