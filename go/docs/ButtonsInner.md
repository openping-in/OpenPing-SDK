# ButtonsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Type** | Pointer to **string** |  | [optional] [default to "QUICK_REPLY"]
**Text** | **string** |  | 
**Url** | **string** |  | 
**Example** | **string** |  | 
**PhoneNumber** | **string** |  | 
**FlowId** | **string** |  | 
**FlowAction** | Pointer to **string** |  | [optional] [default to "NAVIGATE"]
**NavigateScreen** | Pointer to **NullableString** |  | [optional] 

## Methods

### NewButtonsInner

`func NewButtonsInner(text string, url string, example string, phoneNumber string, flowId string, ) *ButtonsInner`

NewButtonsInner instantiates a new ButtonsInner object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewButtonsInnerWithDefaults

`func NewButtonsInnerWithDefaults() *ButtonsInner`

NewButtonsInnerWithDefaults instantiates a new ButtonsInner object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetType

`func (o *ButtonsInner) GetType() string`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *ButtonsInner) GetTypeOk() (*string, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *ButtonsInner) SetType(v string)`

SetType sets Type field to given value.

### HasType

`func (o *ButtonsInner) HasType() bool`

HasType returns a boolean if a field has been set.

### GetText

`func (o *ButtonsInner) GetText() string`

GetText returns the Text field if non-nil, zero value otherwise.

### GetTextOk

`func (o *ButtonsInner) GetTextOk() (*string, bool)`

GetTextOk returns a tuple with the Text field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetText

`func (o *ButtonsInner) SetText(v string)`

SetText sets Text field to given value.


### GetUrl

`func (o *ButtonsInner) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *ButtonsInner) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *ButtonsInner) SetUrl(v string)`

SetUrl sets Url field to given value.


### GetExample

`func (o *ButtonsInner) GetExample() string`

GetExample returns the Example field if non-nil, zero value otherwise.

### GetExampleOk

`func (o *ButtonsInner) GetExampleOk() (*string, bool)`

GetExampleOk returns a tuple with the Example field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExample

`func (o *ButtonsInner) SetExample(v string)`

SetExample sets Example field to given value.


### GetPhoneNumber

`func (o *ButtonsInner) GetPhoneNumber() string`

GetPhoneNumber returns the PhoneNumber field if non-nil, zero value otherwise.

### GetPhoneNumberOk

`func (o *ButtonsInner) GetPhoneNumberOk() (*string, bool)`

GetPhoneNumberOk returns a tuple with the PhoneNumber field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPhoneNumber

`func (o *ButtonsInner) SetPhoneNumber(v string)`

SetPhoneNumber sets PhoneNumber field to given value.


### GetFlowId

`func (o *ButtonsInner) GetFlowId() string`

GetFlowId returns the FlowId field if non-nil, zero value otherwise.

### GetFlowIdOk

`func (o *ButtonsInner) GetFlowIdOk() (*string, bool)`

GetFlowIdOk returns a tuple with the FlowId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFlowId

`func (o *ButtonsInner) SetFlowId(v string)`

SetFlowId sets FlowId field to given value.


### GetFlowAction

`func (o *ButtonsInner) GetFlowAction() string`

GetFlowAction returns the FlowAction field if non-nil, zero value otherwise.

### GetFlowActionOk

`func (o *ButtonsInner) GetFlowActionOk() (*string, bool)`

GetFlowActionOk returns a tuple with the FlowAction field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFlowAction

`func (o *ButtonsInner) SetFlowAction(v string)`

SetFlowAction sets FlowAction field to given value.

### HasFlowAction

`func (o *ButtonsInner) HasFlowAction() bool`

HasFlowAction returns a boolean if a field has been set.

### GetNavigateScreen

`func (o *ButtonsInner) GetNavigateScreen() string`

GetNavigateScreen returns the NavigateScreen field if non-nil, zero value otherwise.

### GetNavigateScreenOk

`func (o *ButtonsInner) GetNavigateScreenOk() (*string, bool)`

GetNavigateScreenOk returns a tuple with the NavigateScreen field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNavigateScreen

`func (o *ButtonsInner) SetNavigateScreen(v string)`

SetNavigateScreen sets NavigateScreen field to given value.

### HasNavigateScreen

`func (o *ButtonsInner) HasNavigateScreen() bool`

HasNavigateScreen returns a boolean if a field has been set.

### SetNavigateScreenNil

`func (o *ButtonsInner) SetNavigateScreenNil(b bool)`

 SetNavigateScreenNil sets the value for NavigateScreen to be an explicit nil

### UnsetNavigateScreen
`func (o *ButtonsInner) UnsetNavigateScreen()`

UnsetNavigateScreen ensures that no value is present for NavigateScreen, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


