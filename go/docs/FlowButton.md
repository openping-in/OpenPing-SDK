# FlowButton

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Type** | Pointer to **string** |  | [optional] [default to "FLOW"]
**Text** | **string** |  | 
**FlowId** | **string** |  | 
**FlowAction** | Pointer to **string** |  | [optional] [default to "NAVIGATE"]
**NavigateScreen** | Pointer to **NullableString** |  | [optional] 

## Methods

### NewFlowButton

`func NewFlowButton(text string, flowId string, ) *FlowButton`

NewFlowButton instantiates a new FlowButton object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewFlowButtonWithDefaults

`func NewFlowButtonWithDefaults() *FlowButton`

NewFlowButtonWithDefaults instantiates a new FlowButton object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetType

`func (o *FlowButton) GetType() string`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *FlowButton) GetTypeOk() (*string, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *FlowButton) SetType(v string)`

SetType sets Type field to given value.

### HasType

`func (o *FlowButton) HasType() bool`

HasType returns a boolean if a field has been set.

### GetText

`func (o *FlowButton) GetText() string`

GetText returns the Text field if non-nil, zero value otherwise.

### GetTextOk

`func (o *FlowButton) GetTextOk() (*string, bool)`

GetTextOk returns a tuple with the Text field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetText

`func (o *FlowButton) SetText(v string)`

SetText sets Text field to given value.


### GetFlowId

`func (o *FlowButton) GetFlowId() string`

GetFlowId returns the FlowId field if non-nil, zero value otherwise.

### GetFlowIdOk

`func (o *FlowButton) GetFlowIdOk() (*string, bool)`

GetFlowIdOk returns a tuple with the FlowId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFlowId

`func (o *FlowButton) SetFlowId(v string)`

SetFlowId sets FlowId field to given value.


### GetFlowAction

`func (o *FlowButton) GetFlowAction() string`

GetFlowAction returns the FlowAction field if non-nil, zero value otherwise.

### GetFlowActionOk

`func (o *FlowButton) GetFlowActionOk() (*string, bool)`

GetFlowActionOk returns a tuple with the FlowAction field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFlowAction

`func (o *FlowButton) SetFlowAction(v string)`

SetFlowAction sets FlowAction field to given value.

### HasFlowAction

`func (o *FlowButton) HasFlowAction() bool`

HasFlowAction returns a boolean if a field has been set.

### GetNavigateScreen

`func (o *FlowButton) GetNavigateScreen() string`

GetNavigateScreen returns the NavigateScreen field if non-nil, zero value otherwise.

### GetNavigateScreenOk

`func (o *FlowButton) GetNavigateScreenOk() (*string, bool)`

GetNavigateScreenOk returns a tuple with the NavigateScreen field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNavigateScreen

`func (o *FlowButton) SetNavigateScreen(v string)`

SetNavigateScreen sets NavigateScreen field to given value.

### HasNavigateScreen

`func (o *FlowButton) HasNavigateScreen() bool`

HasNavigateScreen returns a boolean if a field has been set.

### SetNavigateScreenNil

`func (o *FlowButton) SetNavigateScreenNil(b bool)`

 SetNavigateScreenNil sets the value for NavigateScreen to be an explicit nil

### UnsetNavigateScreen
`func (o *FlowButton) UnsetNavigateScreen()`

UnsetNavigateScreen ensures that no value is present for NavigateScreen, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


