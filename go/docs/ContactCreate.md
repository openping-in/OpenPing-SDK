# ContactCreate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | **string** |  | 
**Phone** | [**PhoneNumber**](PhoneNumber.md) |  | 
**InstagramUsername** | Pointer to **NullableString** |  | [optional] 
**FacebookUserId** | Pointer to **NullableString** |  | [optional] 

## Methods

### NewContactCreate

`func NewContactCreate(name string, phone PhoneNumber, ) *ContactCreate`

NewContactCreate instantiates a new ContactCreate object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewContactCreateWithDefaults

`func NewContactCreateWithDefaults() *ContactCreate`

NewContactCreateWithDefaults instantiates a new ContactCreate object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetName

`func (o *ContactCreate) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *ContactCreate) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *ContactCreate) SetName(v string)`

SetName sets Name field to given value.


### GetPhone

`func (o *ContactCreate) GetPhone() PhoneNumber`

GetPhone returns the Phone field if non-nil, zero value otherwise.

### GetPhoneOk

`func (o *ContactCreate) GetPhoneOk() (*PhoneNumber, bool)`

GetPhoneOk returns a tuple with the Phone field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPhone

`func (o *ContactCreate) SetPhone(v PhoneNumber)`

SetPhone sets Phone field to given value.


### GetInstagramUsername

`func (o *ContactCreate) GetInstagramUsername() string`

GetInstagramUsername returns the InstagramUsername field if non-nil, zero value otherwise.

### GetInstagramUsernameOk

`func (o *ContactCreate) GetInstagramUsernameOk() (*string, bool)`

GetInstagramUsernameOk returns a tuple with the InstagramUsername field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetInstagramUsername

`func (o *ContactCreate) SetInstagramUsername(v string)`

SetInstagramUsername sets InstagramUsername field to given value.

### HasInstagramUsername

`func (o *ContactCreate) HasInstagramUsername() bool`

HasInstagramUsername returns a boolean if a field has been set.

### SetInstagramUsernameNil

`func (o *ContactCreate) SetInstagramUsernameNil(b bool)`

 SetInstagramUsernameNil sets the value for InstagramUsername to be an explicit nil

### UnsetInstagramUsername
`func (o *ContactCreate) UnsetInstagramUsername()`

UnsetInstagramUsername ensures that no value is present for InstagramUsername, not even an explicit nil
### GetFacebookUserId

`func (o *ContactCreate) GetFacebookUserId() string`

GetFacebookUserId returns the FacebookUserId field if non-nil, zero value otherwise.

### GetFacebookUserIdOk

`func (o *ContactCreate) GetFacebookUserIdOk() (*string, bool)`

GetFacebookUserIdOk returns a tuple with the FacebookUserId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFacebookUserId

`func (o *ContactCreate) SetFacebookUserId(v string)`

SetFacebookUserId sets FacebookUserId field to given value.

### HasFacebookUserId

`func (o *ContactCreate) HasFacebookUserId() bool`

HasFacebookUserId returns a boolean if a field has been set.

### SetFacebookUserIdNil

`func (o *ContactCreate) SetFacebookUserIdNil(b bool)`

 SetFacebookUserIdNil sets the value for FacebookUserId to be an explicit nil

### UnsetFacebookUserId
`func (o *ContactCreate) UnsetFacebookUserId()`

UnsetFacebookUserId ensures that no value is present for FacebookUserId, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


