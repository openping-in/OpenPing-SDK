# CreateApiTokenRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | **string** |  | 
**ExpiresInDays** | Pointer to **NullableInt32** |  | [optional] 

## Methods

### NewCreateApiTokenRequest

`func NewCreateApiTokenRequest(name string, ) *CreateApiTokenRequest`

NewCreateApiTokenRequest instantiates a new CreateApiTokenRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewCreateApiTokenRequestWithDefaults

`func NewCreateApiTokenRequestWithDefaults() *CreateApiTokenRequest`

NewCreateApiTokenRequestWithDefaults instantiates a new CreateApiTokenRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetName

`func (o *CreateApiTokenRequest) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *CreateApiTokenRequest) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *CreateApiTokenRequest) SetName(v string)`

SetName sets Name field to given value.


### GetExpiresInDays

`func (o *CreateApiTokenRequest) GetExpiresInDays() int32`

GetExpiresInDays returns the ExpiresInDays field if non-nil, zero value otherwise.

### GetExpiresInDaysOk

`func (o *CreateApiTokenRequest) GetExpiresInDaysOk() (*int32, bool)`

GetExpiresInDaysOk returns a tuple with the ExpiresInDays field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExpiresInDays

`func (o *CreateApiTokenRequest) SetExpiresInDays(v int32)`

SetExpiresInDays sets ExpiresInDays field to given value.

### HasExpiresInDays

`func (o *CreateApiTokenRequest) HasExpiresInDays() bool`

HasExpiresInDays returns a boolean if a field has been set.

### SetExpiresInDaysNil

`func (o *CreateApiTokenRequest) SetExpiresInDaysNil(b bool)`

 SetExpiresInDaysNil sets the value for ExpiresInDays to be an explicit nil

### UnsetExpiresInDays
`func (o *CreateApiTokenRequest) UnsetExpiresInDays()`

UnsetExpiresInDays ensures that no value is present for ExpiresInDays, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


