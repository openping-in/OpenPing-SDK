# BroadcastCreate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Variables** | Pointer to **map[string]interface{}** |  | [optional] 
**Name** | **string** |  | 
**TemplateId** | **string** |  | 
**UploadId** | Pointer to **NullableString** |  | [optional] 
**UploadIds** | Pointer to **[]string** |  | [optional] [default to {}]
**ContactIds** | Pointer to **[]string** |  | [optional] [default to {}]
**ScheduledAt** | Pointer to **NullableTime** |  | [optional] 
**OnLimit** | Pointer to **string** |  | [optional] [default to "wait"]
**RetryHeldBack** | Pointer to **bool** |  | [optional] [default to false]

## Methods

### NewBroadcastCreate

`func NewBroadcastCreate(name string, templateId string, ) *BroadcastCreate`

NewBroadcastCreate instantiates a new BroadcastCreate object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBroadcastCreateWithDefaults

`func NewBroadcastCreateWithDefaults() *BroadcastCreate`

NewBroadcastCreateWithDefaults instantiates a new BroadcastCreate object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetVariables

`func (o *BroadcastCreate) GetVariables() map[string]interface{}`

GetVariables returns the Variables field if non-nil, zero value otherwise.

### GetVariablesOk

`func (o *BroadcastCreate) GetVariablesOk() (*map[string]interface{}, bool)`

GetVariablesOk returns a tuple with the Variables field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVariables

`func (o *BroadcastCreate) SetVariables(v map[string]interface{})`

SetVariables sets Variables field to given value.

### HasVariables

`func (o *BroadcastCreate) HasVariables() bool`

HasVariables returns a boolean if a field has been set.

### GetName

`func (o *BroadcastCreate) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *BroadcastCreate) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *BroadcastCreate) SetName(v string)`

SetName sets Name field to given value.


### GetTemplateId

`func (o *BroadcastCreate) GetTemplateId() string`

GetTemplateId returns the TemplateId field if non-nil, zero value otherwise.

### GetTemplateIdOk

`func (o *BroadcastCreate) GetTemplateIdOk() (*string, bool)`

GetTemplateIdOk returns a tuple with the TemplateId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTemplateId

`func (o *BroadcastCreate) SetTemplateId(v string)`

SetTemplateId sets TemplateId field to given value.


### GetUploadId

`func (o *BroadcastCreate) GetUploadId() string`

GetUploadId returns the UploadId field if non-nil, zero value otherwise.

### GetUploadIdOk

`func (o *BroadcastCreate) GetUploadIdOk() (*string, bool)`

GetUploadIdOk returns a tuple with the UploadId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUploadId

`func (o *BroadcastCreate) SetUploadId(v string)`

SetUploadId sets UploadId field to given value.

### HasUploadId

`func (o *BroadcastCreate) HasUploadId() bool`

HasUploadId returns a boolean if a field has been set.

### SetUploadIdNil

`func (o *BroadcastCreate) SetUploadIdNil(b bool)`

 SetUploadIdNil sets the value for UploadId to be an explicit nil

### UnsetUploadId
`func (o *BroadcastCreate) UnsetUploadId()`

UnsetUploadId ensures that no value is present for UploadId, not even an explicit nil
### GetUploadIds

`func (o *BroadcastCreate) GetUploadIds() []*string`

GetUploadIds returns the UploadIds field if non-nil, zero value otherwise.

### GetUploadIdsOk

`func (o *BroadcastCreate) GetUploadIdsOk() (*[]*string, bool)`

GetUploadIdsOk returns a tuple with the UploadIds field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUploadIds

`func (o *BroadcastCreate) SetUploadIds(v []*string)`

SetUploadIds sets UploadIds field to given value.

### HasUploadIds

`func (o *BroadcastCreate) HasUploadIds() bool`

HasUploadIds returns a boolean if a field has been set.

### GetContactIds

`func (o *BroadcastCreate) GetContactIds() []*string`

GetContactIds returns the ContactIds field if non-nil, zero value otherwise.

### GetContactIdsOk

`func (o *BroadcastCreate) GetContactIdsOk() (*[]*string, bool)`

GetContactIdsOk returns a tuple with the ContactIds field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContactIds

`func (o *BroadcastCreate) SetContactIds(v []*string)`

SetContactIds sets ContactIds field to given value.

### HasContactIds

`func (o *BroadcastCreate) HasContactIds() bool`

HasContactIds returns a boolean if a field has been set.

### GetScheduledAt

`func (o *BroadcastCreate) GetScheduledAt() time.Time`

GetScheduledAt returns the ScheduledAt field if non-nil, zero value otherwise.

### GetScheduledAtOk

`func (o *BroadcastCreate) GetScheduledAtOk() (*time.Time, bool)`

GetScheduledAtOk returns a tuple with the ScheduledAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetScheduledAt

`func (o *BroadcastCreate) SetScheduledAt(v time.Time)`

SetScheduledAt sets ScheduledAt field to given value.

### HasScheduledAt

`func (o *BroadcastCreate) HasScheduledAt() bool`

HasScheduledAt returns a boolean if a field has been set.

### SetScheduledAtNil

`func (o *BroadcastCreate) SetScheduledAtNil(b bool)`

 SetScheduledAtNil sets the value for ScheduledAt to be an explicit nil

### UnsetScheduledAt
`func (o *BroadcastCreate) UnsetScheduledAt()`

UnsetScheduledAt ensures that no value is present for ScheduledAt, not even an explicit nil
### GetOnLimit

`func (o *BroadcastCreate) GetOnLimit() string`

GetOnLimit returns the OnLimit field if non-nil, zero value otherwise.

### GetOnLimitOk

`func (o *BroadcastCreate) GetOnLimitOk() (*string, bool)`

GetOnLimitOk returns a tuple with the OnLimit field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOnLimit

`func (o *BroadcastCreate) SetOnLimit(v string)`

SetOnLimit sets OnLimit field to given value.

### HasOnLimit

`func (o *BroadcastCreate) HasOnLimit() bool`

HasOnLimit returns a boolean if a field has been set.

### GetRetryHeldBack

`func (o *BroadcastCreate) GetRetryHeldBack() bool`

GetRetryHeldBack returns the RetryHeldBack field if non-nil, zero value otherwise.

### GetRetryHeldBackOk

`func (o *BroadcastCreate) GetRetryHeldBackOk() (*bool, bool)`

GetRetryHeldBackOk returns a tuple with the RetryHeldBack field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRetryHeldBack

`func (o *BroadcastCreate) SetRetryHeldBack(v bool)`

SetRetryHeldBack sets RetryHeldBack field to given value.

### HasRetryHeldBack

`func (o *BroadcastCreate) HasRetryHeldBack() bool`

HasRetryHeldBack returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


