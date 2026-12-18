# QuickReplyButton

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Type** | Pointer to **string** |  | [optional] [default to "QUICK_REPLY"]
**Text** | **string** |  | 

## Methods

### NewQuickReplyButton

`func NewQuickReplyButton(text string, ) *QuickReplyButton`

NewQuickReplyButton instantiates a new QuickReplyButton object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewQuickReplyButtonWithDefaults

`func NewQuickReplyButtonWithDefaults() *QuickReplyButton`

NewQuickReplyButtonWithDefaults instantiates a new QuickReplyButton object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetType

`func (o *QuickReplyButton) GetType() string`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *QuickReplyButton) GetTypeOk() (*string, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *QuickReplyButton) SetType(v string)`

SetType sets Type field to given value.

### HasType

`func (o *QuickReplyButton) HasType() bool`

HasType returns a boolean if a field has been set.

### GetText

`func (o *QuickReplyButton) GetText() string`

GetText returns the Text field if non-nil, zero value otherwise.

### GetTextOk

`func (o *QuickReplyButton) GetTextOk() (*string, bool)`

GetTextOk returns a tuple with the Text field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetText

`func (o *QuickReplyButton) SetText(v string)`

SetText sets Text field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


