# BroadcastPreview

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Variables** | Pointer to **map[string]interface{}** |  | [optional] 
**TemplateId** | **string** |  | 
**ContactId** | Pointer to **NullableString** |  | [optional] 

## Methods

### NewBroadcastPreview

`func NewBroadcastPreview(templateId string, ) *BroadcastPreview`

NewBroadcastPreview instantiates a new BroadcastPreview object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBroadcastPreviewWithDefaults

`func NewBroadcastPreviewWithDefaults() *BroadcastPreview`

NewBroadcastPreviewWithDefaults instantiates a new BroadcastPreview object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetVariables

`func (o *BroadcastPreview) GetVariables() map[string]interface{}`

GetVariables returns the Variables field if non-nil, zero value otherwise.

### GetVariablesOk

`func (o *BroadcastPreview) GetVariablesOk() (*map[string]interface{}, bool)`

GetVariablesOk returns a tuple with the Variables field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVariables

`func (o *BroadcastPreview) SetVariables(v map[string]interface{})`

SetVariables sets Variables field to given value.

### HasVariables

`func (o *BroadcastPreview) HasVariables() bool`

HasVariables returns a boolean if a field has been set.

### GetTemplateId

`func (o *BroadcastPreview) GetTemplateId() string`

GetTemplateId returns the TemplateId field if non-nil, zero value otherwise.

### GetTemplateIdOk

`func (o *BroadcastPreview) GetTemplateIdOk() (*string, bool)`

GetTemplateIdOk returns a tuple with the TemplateId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTemplateId

`func (o *BroadcastPreview) SetTemplateId(v string)`

SetTemplateId sets TemplateId field to given value.


### GetContactId

`func (o *BroadcastPreview) GetContactId() string`

GetContactId returns the ContactId field if non-nil, zero value otherwise.

### GetContactIdOk

`func (o *BroadcastPreview) GetContactIdOk() (*string, bool)`

GetContactIdOk returns a tuple with the ContactId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContactId

`func (o *BroadcastPreview) SetContactId(v string)`

SetContactId sets ContactId field to given value.

### HasContactId

`func (o *BroadcastPreview) HasContactId() bool`

HasContactId returns a boolean if a field has been set.

### SetContactIdNil

`func (o *BroadcastPreview) SetContactIdNil(b bool)`

 SetContactIdNil sets the value for ContactId to be an explicit nil

### UnsetContactId
`func (o *BroadcastPreview) UnsetContactId()`

UnsetContactId ensures that no value is present for ContactId, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


