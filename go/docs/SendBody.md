# SendBody

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Type** | Pointer to **string** |  | [optional] [default to "text"]
**Text** | Pointer to **string** |  | [optional] [default to ""]
**TemplateId** | Pointer to **NullableString** |  | [optional] 
**Variables** | Pointer to **map[string]interface{}** |  | [optional] 
**AssetId** | Pointer to **NullableString** |  | [optional] 
**ReplyTo** | Pointer to **NullableString** |  | [optional] 
**Emoji** | Pointer to **string** |  | [optional] [default to ""]
**ResendOf** | Pointer to **NullableString** |  | [optional] 
**ConfirmDuplicateRisk** | Pointer to **bool** |  | [optional] [default to false]

## Methods

### NewSendBody

`func NewSendBody() *SendBody`

NewSendBody instantiates a new SendBody object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSendBodyWithDefaults

`func NewSendBodyWithDefaults() *SendBody`

NewSendBodyWithDefaults instantiates a new SendBody object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetType

`func (o *SendBody) GetType() string`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *SendBody) GetTypeOk() (*string, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *SendBody) SetType(v string)`

SetType sets Type field to given value.

### HasType

`func (o *SendBody) HasType() bool`

HasType returns a boolean if a field has been set.

### GetText

`func (o *SendBody) GetText() string`

GetText returns the Text field if non-nil, zero value otherwise.

### GetTextOk

`func (o *SendBody) GetTextOk() (*string, bool)`

GetTextOk returns a tuple with the Text field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetText

`func (o *SendBody) SetText(v string)`

SetText sets Text field to given value.

### HasText

`func (o *SendBody) HasText() bool`

HasText returns a boolean if a field has been set.

### GetTemplateId

`func (o *SendBody) GetTemplateId() string`

GetTemplateId returns the TemplateId field if non-nil, zero value otherwise.

### GetTemplateIdOk

`func (o *SendBody) GetTemplateIdOk() (*string, bool)`

GetTemplateIdOk returns a tuple with the TemplateId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTemplateId

`func (o *SendBody) SetTemplateId(v string)`

SetTemplateId sets TemplateId field to given value.

### HasTemplateId

`func (o *SendBody) HasTemplateId() bool`

HasTemplateId returns a boolean if a field has been set.

### SetTemplateIdNil

`func (o *SendBody) SetTemplateIdNil(b bool)`

 SetTemplateIdNil sets the value for TemplateId to be an explicit nil

### UnsetTemplateId
`func (o *SendBody) UnsetTemplateId()`

UnsetTemplateId ensures that no value is present for TemplateId, not even an explicit nil
### GetVariables

`func (o *SendBody) GetVariables() map[string]interface{}`

GetVariables returns the Variables field if non-nil, zero value otherwise.

### GetVariablesOk

`func (o *SendBody) GetVariablesOk() (*map[string]interface{}, bool)`

GetVariablesOk returns a tuple with the Variables field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVariables

`func (o *SendBody) SetVariables(v map[string]interface{})`

SetVariables sets Variables field to given value.

### HasVariables

`func (o *SendBody) HasVariables() bool`

HasVariables returns a boolean if a field has been set.

### GetAssetId

`func (o *SendBody) GetAssetId() string`

GetAssetId returns the AssetId field if non-nil, zero value otherwise.

### GetAssetIdOk

`func (o *SendBody) GetAssetIdOk() (*string, bool)`

GetAssetIdOk returns a tuple with the AssetId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAssetId

`func (o *SendBody) SetAssetId(v string)`

SetAssetId sets AssetId field to given value.

### HasAssetId

`func (o *SendBody) HasAssetId() bool`

HasAssetId returns a boolean if a field has been set.

### SetAssetIdNil

`func (o *SendBody) SetAssetIdNil(b bool)`

 SetAssetIdNil sets the value for AssetId to be an explicit nil

### UnsetAssetId
`func (o *SendBody) UnsetAssetId()`

UnsetAssetId ensures that no value is present for AssetId, not even an explicit nil
### GetReplyTo

`func (o *SendBody) GetReplyTo() string`

GetReplyTo returns the ReplyTo field if non-nil, zero value otherwise.

### GetReplyToOk

`func (o *SendBody) GetReplyToOk() (*string, bool)`

GetReplyToOk returns a tuple with the ReplyTo field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetReplyTo

`func (o *SendBody) SetReplyTo(v string)`

SetReplyTo sets ReplyTo field to given value.

### HasReplyTo

`func (o *SendBody) HasReplyTo() bool`

HasReplyTo returns a boolean if a field has been set.

### SetReplyToNil

`func (o *SendBody) SetReplyToNil(b bool)`

 SetReplyToNil sets the value for ReplyTo to be an explicit nil

### UnsetReplyTo
`func (o *SendBody) UnsetReplyTo()`

UnsetReplyTo ensures that no value is present for ReplyTo, not even an explicit nil
### GetEmoji

`func (o *SendBody) GetEmoji() string`

GetEmoji returns the Emoji field if non-nil, zero value otherwise.

### GetEmojiOk

`func (o *SendBody) GetEmojiOk() (*string, bool)`

GetEmojiOk returns a tuple with the Emoji field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEmoji

`func (o *SendBody) SetEmoji(v string)`

SetEmoji sets Emoji field to given value.

### HasEmoji

`func (o *SendBody) HasEmoji() bool`

HasEmoji returns a boolean if a field has been set.

### GetResendOf

`func (o *SendBody) GetResendOf() string`

GetResendOf returns the ResendOf field if non-nil, zero value otherwise.

### GetResendOfOk

`func (o *SendBody) GetResendOfOk() (*string, bool)`

GetResendOfOk returns a tuple with the ResendOf field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetResendOf

`func (o *SendBody) SetResendOf(v string)`

SetResendOf sets ResendOf field to given value.

### HasResendOf

`func (o *SendBody) HasResendOf() bool`

HasResendOf returns a boolean if a field has been set.

### SetResendOfNil

`func (o *SendBody) SetResendOfNil(b bool)`

 SetResendOfNil sets the value for ResendOf to be an explicit nil

### UnsetResendOf
`func (o *SendBody) UnsetResendOf()`

UnsetResendOf ensures that no value is present for ResendOf, not even an explicit nil
### GetConfirmDuplicateRisk

`func (o *SendBody) GetConfirmDuplicateRisk() bool`

GetConfirmDuplicateRisk returns the ConfirmDuplicateRisk field if non-nil, zero value otherwise.

### GetConfirmDuplicateRiskOk

`func (o *SendBody) GetConfirmDuplicateRiskOk() (*bool, bool)`

GetConfirmDuplicateRiskOk returns a tuple with the ConfirmDuplicateRisk field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetConfirmDuplicateRisk

`func (o *SendBody) SetConfirmDuplicateRisk(v bool)`

SetConfirmDuplicateRisk sets ConfirmDuplicateRisk field to given value.

### HasConfirmDuplicateRisk

`func (o *SendBody) HasConfirmDuplicateRisk() bool`

HasConfirmDuplicateRisk returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


