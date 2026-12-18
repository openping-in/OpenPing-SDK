# CarouselCard

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Header** | [**HeaderComponent**](HeaderComponent.md) |  | 
**Body** | Pointer to [**NullableBodyComponent**](BodyComponent.md) |  | [optional] 
**Buttons** | Pointer to [**[]ButtonsInner**](ButtonsInner.md) |  | [optional] [default to {}]

## Methods

### NewCarouselCard

`func NewCarouselCard(header HeaderComponent, ) *CarouselCard`

NewCarouselCard instantiates a new CarouselCard object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewCarouselCardWithDefaults

`func NewCarouselCardWithDefaults() *CarouselCard`

NewCarouselCardWithDefaults instantiates a new CarouselCard object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetHeader

`func (o *CarouselCard) GetHeader() HeaderComponent`

GetHeader returns the Header field if non-nil, zero value otherwise.

### GetHeaderOk

`func (o *CarouselCard) GetHeaderOk() (*HeaderComponent, bool)`

GetHeaderOk returns a tuple with the Header field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHeader

`func (o *CarouselCard) SetHeader(v HeaderComponent)`

SetHeader sets Header field to given value.


### GetBody

`func (o *CarouselCard) GetBody() BodyComponent`

GetBody returns the Body field if non-nil, zero value otherwise.

### GetBodyOk

`func (o *CarouselCard) GetBodyOk() (*BodyComponent, bool)`

GetBodyOk returns a tuple with the Body field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBody

`func (o *CarouselCard) SetBody(v BodyComponent)`

SetBody sets Body field to given value.

### HasBody

`func (o *CarouselCard) HasBody() bool`

HasBody returns a boolean if a field has been set.

### SetBodyNil

`func (o *CarouselCard) SetBodyNil(b bool)`

 SetBodyNil sets the value for Body to be an explicit nil

### UnsetBody
`func (o *CarouselCard) UnsetBody()`

UnsetBody ensures that no value is present for Body, not even an explicit nil
### GetButtons

`func (o *CarouselCard) GetButtons() []ButtonsInner`

GetButtons returns the Buttons field if non-nil, zero value otherwise.

### GetButtonsOk

`func (o *CarouselCard) GetButtonsOk() (*[]ButtonsInner, bool)`

GetButtonsOk returns a tuple with the Buttons field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetButtons

`func (o *CarouselCard) SetButtons(v []ButtonsInner)`

SetButtons sets Buttons field to given value.

### HasButtons

`func (o *CarouselCard) HasButtons() bool`

HasButtons returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


