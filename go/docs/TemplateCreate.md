# TemplateCreate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | **string** |  | 
**Category** | **string** |  | 
**Language** | Pointer to **string** |  | [optional] [default to "en_US"]
**TemplateType** | Pointer to **string** |  | [optional] [default to "STANDARD"]
**ParameterFormat** | Pointer to **string** |  | [optional] [default to "POSITIONAL"]
**SubCategory** | Pointer to **NullableString** |  | [optional] 
**MessageSendTtlSeconds** | Pointer to **NullableInt32** |  | [optional] 
**Header** | Pointer to [**NullableHeaderComponent**](HeaderComponent.md) |  | [optional] 
**Body** | Pointer to [**NullableBodyComponent**](BodyComponent.md) |  | [optional] 
**Footer** | Pointer to [**NullableFooterComponent**](FooterComponent.md) |  | [optional] 
**Buttons** | Pointer to [**[]ButtonsInner**](ButtonsInner.md) |  | [optional] [default to {}]
**Authentication** | Pointer to [**NullableAuthenticationComponent**](AuthenticationComponent.md) |  | [optional] 
**Carousel** | Pointer to [**[]CarouselCard**](CarouselCard.md) |  | [optional] [default to {}]
**LimitedTimeOffer** | Pointer to [**NullableLimitedTimeOffer**](LimitedTimeOffer.md) |  | [optional] 

## Methods

### NewTemplateCreate

`func NewTemplateCreate(name string, category string, ) *TemplateCreate`

NewTemplateCreate instantiates a new TemplateCreate object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTemplateCreateWithDefaults

`func NewTemplateCreateWithDefaults() *TemplateCreate`

NewTemplateCreateWithDefaults instantiates a new TemplateCreate object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetName

`func (o *TemplateCreate) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *TemplateCreate) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *TemplateCreate) SetName(v string)`

SetName sets Name field to given value.


### GetCategory

`func (o *TemplateCreate) GetCategory() string`

GetCategory returns the Category field if non-nil, zero value otherwise.

### GetCategoryOk

`func (o *TemplateCreate) GetCategoryOk() (*string, bool)`

GetCategoryOk returns a tuple with the Category field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCategory

`func (o *TemplateCreate) SetCategory(v string)`

SetCategory sets Category field to given value.


### GetLanguage

`func (o *TemplateCreate) GetLanguage() string`

GetLanguage returns the Language field if non-nil, zero value otherwise.

### GetLanguageOk

`func (o *TemplateCreate) GetLanguageOk() (*string, bool)`

GetLanguageOk returns a tuple with the Language field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLanguage

`func (o *TemplateCreate) SetLanguage(v string)`

SetLanguage sets Language field to given value.

### HasLanguage

`func (o *TemplateCreate) HasLanguage() bool`

HasLanguage returns a boolean if a field has been set.

### GetTemplateType

`func (o *TemplateCreate) GetTemplateType() string`

GetTemplateType returns the TemplateType field if non-nil, zero value otherwise.

### GetTemplateTypeOk

`func (o *TemplateCreate) GetTemplateTypeOk() (*string, bool)`

GetTemplateTypeOk returns a tuple with the TemplateType field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTemplateType

`func (o *TemplateCreate) SetTemplateType(v string)`

SetTemplateType sets TemplateType field to given value.

### HasTemplateType

`func (o *TemplateCreate) HasTemplateType() bool`

HasTemplateType returns a boolean if a field has been set.

### GetParameterFormat

`func (o *TemplateCreate) GetParameterFormat() string`

GetParameterFormat returns the ParameterFormat field if non-nil, zero value otherwise.

### GetParameterFormatOk

`func (o *TemplateCreate) GetParameterFormatOk() (*string, bool)`

GetParameterFormatOk returns a tuple with the ParameterFormat field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetParameterFormat

`func (o *TemplateCreate) SetParameterFormat(v string)`

SetParameterFormat sets ParameterFormat field to given value.

### HasParameterFormat

`func (o *TemplateCreate) HasParameterFormat() bool`

HasParameterFormat returns a boolean if a field has been set.

### GetSubCategory

`func (o *TemplateCreate) GetSubCategory() string`

GetSubCategory returns the SubCategory field if non-nil, zero value otherwise.

### GetSubCategoryOk

`func (o *TemplateCreate) GetSubCategoryOk() (*string, bool)`

GetSubCategoryOk returns a tuple with the SubCategory field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSubCategory

`func (o *TemplateCreate) SetSubCategory(v string)`

SetSubCategory sets SubCategory field to given value.

### HasSubCategory

`func (o *TemplateCreate) HasSubCategory() bool`

HasSubCategory returns a boolean if a field has been set.

### SetSubCategoryNil

`func (o *TemplateCreate) SetSubCategoryNil(b bool)`

 SetSubCategoryNil sets the value for SubCategory to be an explicit nil

### UnsetSubCategory
`func (o *TemplateCreate) UnsetSubCategory()`

UnsetSubCategory ensures that no value is present for SubCategory, not even an explicit nil
### GetMessageSendTtlSeconds

`func (o *TemplateCreate) GetMessageSendTtlSeconds() int32`

GetMessageSendTtlSeconds returns the MessageSendTtlSeconds field if non-nil, zero value otherwise.

### GetMessageSendTtlSecondsOk

`func (o *TemplateCreate) GetMessageSendTtlSecondsOk() (*int32, bool)`

GetMessageSendTtlSecondsOk returns a tuple with the MessageSendTtlSeconds field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMessageSendTtlSeconds

`func (o *TemplateCreate) SetMessageSendTtlSeconds(v int32)`

SetMessageSendTtlSeconds sets MessageSendTtlSeconds field to given value.

### HasMessageSendTtlSeconds

`func (o *TemplateCreate) HasMessageSendTtlSeconds() bool`

HasMessageSendTtlSeconds returns a boolean if a field has been set.

### SetMessageSendTtlSecondsNil

`func (o *TemplateCreate) SetMessageSendTtlSecondsNil(b bool)`

 SetMessageSendTtlSecondsNil sets the value for MessageSendTtlSeconds to be an explicit nil

### UnsetMessageSendTtlSeconds
`func (o *TemplateCreate) UnsetMessageSendTtlSeconds()`

UnsetMessageSendTtlSeconds ensures that no value is present for MessageSendTtlSeconds, not even an explicit nil
### GetHeader

`func (o *TemplateCreate) GetHeader() HeaderComponent`

GetHeader returns the Header field if non-nil, zero value otherwise.

### GetHeaderOk

`func (o *TemplateCreate) GetHeaderOk() (*HeaderComponent, bool)`

GetHeaderOk returns a tuple with the Header field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHeader

`func (o *TemplateCreate) SetHeader(v HeaderComponent)`

SetHeader sets Header field to given value.

### HasHeader

`func (o *TemplateCreate) HasHeader() bool`

HasHeader returns a boolean if a field has been set.

### SetHeaderNil

`func (o *TemplateCreate) SetHeaderNil(b bool)`

 SetHeaderNil sets the value for Header to be an explicit nil

### UnsetHeader
`func (o *TemplateCreate) UnsetHeader()`

UnsetHeader ensures that no value is present for Header, not even an explicit nil
### GetBody

`func (o *TemplateCreate) GetBody() BodyComponent`

GetBody returns the Body field if non-nil, zero value otherwise.

### GetBodyOk

`func (o *TemplateCreate) GetBodyOk() (*BodyComponent, bool)`

GetBodyOk returns a tuple with the Body field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBody

`func (o *TemplateCreate) SetBody(v BodyComponent)`

SetBody sets Body field to given value.

### HasBody

`func (o *TemplateCreate) HasBody() bool`

HasBody returns a boolean if a field has been set.

### SetBodyNil

`func (o *TemplateCreate) SetBodyNil(b bool)`

 SetBodyNil sets the value for Body to be an explicit nil

### UnsetBody
`func (o *TemplateCreate) UnsetBody()`

UnsetBody ensures that no value is present for Body, not even an explicit nil
### GetFooter

`func (o *TemplateCreate) GetFooter() FooterComponent`

GetFooter returns the Footer field if non-nil, zero value otherwise.

### GetFooterOk

`func (o *TemplateCreate) GetFooterOk() (*FooterComponent, bool)`

GetFooterOk returns a tuple with the Footer field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFooter

`func (o *TemplateCreate) SetFooter(v FooterComponent)`

SetFooter sets Footer field to given value.

### HasFooter

`func (o *TemplateCreate) HasFooter() bool`

HasFooter returns a boolean if a field has been set.

### SetFooterNil

`func (o *TemplateCreate) SetFooterNil(b bool)`

 SetFooterNil sets the value for Footer to be an explicit nil

### UnsetFooter
`func (o *TemplateCreate) UnsetFooter()`

UnsetFooter ensures that no value is present for Footer, not even an explicit nil
### GetButtons

`func (o *TemplateCreate) GetButtons() []ButtonsInner`

GetButtons returns the Buttons field if non-nil, zero value otherwise.

### GetButtonsOk

`func (o *TemplateCreate) GetButtonsOk() (*[]ButtonsInner, bool)`

GetButtonsOk returns a tuple with the Buttons field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetButtons

`func (o *TemplateCreate) SetButtons(v []ButtonsInner)`

SetButtons sets Buttons field to given value.

### HasButtons

`func (o *TemplateCreate) HasButtons() bool`

HasButtons returns a boolean if a field has been set.

### GetAuthentication

`func (o *TemplateCreate) GetAuthentication() AuthenticationComponent`

GetAuthentication returns the Authentication field if non-nil, zero value otherwise.

### GetAuthenticationOk

`func (o *TemplateCreate) GetAuthenticationOk() (*AuthenticationComponent, bool)`

GetAuthenticationOk returns a tuple with the Authentication field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAuthentication

`func (o *TemplateCreate) SetAuthentication(v AuthenticationComponent)`

SetAuthentication sets Authentication field to given value.

### HasAuthentication

`func (o *TemplateCreate) HasAuthentication() bool`

HasAuthentication returns a boolean if a field has been set.

### SetAuthenticationNil

`func (o *TemplateCreate) SetAuthenticationNil(b bool)`

 SetAuthenticationNil sets the value for Authentication to be an explicit nil

### UnsetAuthentication
`func (o *TemplateCreate) UnsetAuthentication()`

UnsetAuthentication ensures that no value is present for Authentication, not even an explicit nil
### GetCarousel

`func (o *TemplateCreate) GetCarousel() []CarouselCard`

GetCarousel returns the Carousel field if non-nil, zero value otherwise.

### GetCarouselOk

`func (o *TemplateCreate) GetCarouselOk() (*[]CarouselCard, bool)`

GetCarouselOk returns a tuple with the Carousel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCarousel

`func (o *TemplateCreate) SetCarousel(v []CarouselCard)`

SetCarousel sets Carousel field to given value.

### HasCarousel

`func (o *TemplateCreate) HasCarousel() bool`

HasCarousel returns a boolean if a field has been set.

### GetLimitedTimeOffer

`func (o *TemplateCreate) GetLimitedTimeOffer() LimitedTimeOffer`

GetLimitedTimeOffer returns the LimitedTimeOffer field if non-nil, zero value otherwise.

### GetLimitedTimeOfferOk

`func (o *TemplateCreate) GetLimitedTimeOfferOk() (*LimitedTimeOffer, bool)`

GetLimitedTimeOfferOk returns a tuple with the LimitedTimeOffer field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLimitedTimeOffer

`func (o *TemplateCreate) SetLimitedTimeOffer(v LimitedTimeOffer)`

SetLimitedTimeOffer sets LimitedTimeOffer field to given value.

### HasLimitedTimeOffer

`func (o *TemplateCreate) HasLimitedTimeOffer() bool`

HasLimitedTimeOffer returns a boolean if a field has been set.

### SetLimitedTimeOfferNil

`func (o *TemplateCreate) SetLimitedTimeOfferNil(b bool)`

 SetLimitedTimeOfferNil sets the value for LimitedTimeOffer to be an explicit nil

### UnsetLimitedTimeOffer
`func (o *TemplateCreate) UnsetLimitedTimeOffer()`

UnsetLimitedTimeOffer ensures that no value is present for LimitedTimeOffer, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


