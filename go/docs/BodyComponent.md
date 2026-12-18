# BodyComponent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Text** | **string** |  | 
**Examples** | Pointer to **[]string** |  | [optional] [default to {}]

## Methods

### NewBodyComponent

`func NewBodyComponent(text string, ) *BodyComponent`

NewBodyComponent instantiates a new BodyComponent object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBodyComponentWithDefaults

`func NewBodyComponentWithDefaults() *BodyComponent`

NewBodyComponentWithDefaults instantiates a new BodyComponent object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetText

`func (o *BodyComponent) GetText() string`

GetText returns the Text field if non-nil, zero value otherwise.

### GetTextOk

`func (o *BodyComponent) GetTextOk() (*string, bool)`

GetTextOk returns a tuple with the Text field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetText

`func (o *BodyComponent) SetText(v string)`

SetText sets Text field to given value.


### GetExamples

`func (o *BodyComponent) GetExamples() []string`

GetExamples returns the Examples field if non-nil, zero value otherwise.

### GetExamplesOk

`func (o *BodyComponent) GetExamplesOk() (*[]string, bool)`

GetExamplesOk returns a tuple with the Examples field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExamples

`func (o *BodyComponent) SetExamples(v []string)`

SetExamples sets Examples field to given value.

### HasExamples

`func (o *BodyComponent) HasExamples() bool`

HasExamples returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


