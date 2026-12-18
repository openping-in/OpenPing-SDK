# SignupRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**FirstName** | **string** |  | 
**LastName** | **string** |  | 
**Phone** | [**PhoneNumber**](PhoneNumber.md) |  | 
**OrgName** | **string** |  | 
**Address** | [**Address**](Address.md) |  | 
**OrgWebsite** | Pointer to **NullableString** |  | [optional] 
**Email** | **string** |  | 
**Password** | **string** |  | 

## Methods

### NewSignupRequest

`func NewSignupRequest(firstName string, lastName string, phone PhoneNumber, orgName string, address Address, email string, password string, ) *SignupRequest`

NewSignupRequest instantiates a new SignupRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSignupRequestWithDefaults

`func NewSignupRequestWithDefaults() *SignupRequest`

NewSignupRequestWithDefaults instantiates a new SignupRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetFirstName

`func (o *SignupRequest) GetFirstName() string`

GetFirstName returns the FirstName field if non-nil, zero value otherwise.

### GetFirstNameOk

`func (o *SignupRequest) GetFirstNameOk() (*string, bool)`

GetFirstNameOk returns a tuple with the FirstName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFirstName

`func (o *SignupRequest) SetFirstName(v string)`

SetFirstName sets FirstName field to given value.


### GetLastName

`func (o *SignupRequest) GetLastName() string`

GetLastName returns the LastName field if non-nil, zero value otherwise.

### GetLastNameOk

`func (o *SignupRequest) GetLastNameOk() (*string, bool)`

GetLastNameOk returns a tuple with the LastName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLastName

`func (o *SignupRequest) SetLastName(v string)`

SetLastName sets LastName field to given value.


### GetPhone

`func (o *SignupRequest) GetPhone() PhoneNumber`

GetPhone returns the Phone field if non-nil, zero value otherwise.

### GetPhoneOk

`func (o *SignupRequest) GetPhoneOk() (*PhoneNumber, bool)`

GetPhoneOk returns a tuple with the Phone field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPhone

`func (o *SignupRequest) SetPhone(v PhoneNumber)`

SetPhone sets Phone field to given value.


### GetOrgName

`func (o *SignupRequest) GetOrgName() string`

GetOrgName returns the OrgName field if non-nil, zero value otherwise.

### GetOrgNameOk

`func (o *SignupRequest) GetOrgNameOk() (*string, bool)`

GetOrgNameOk returns a tuple with the OrgName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrgName

`func (o *SignupRequest) SetOrgName(v string)`

SetOrgName sets OrgName field to given value.


### GetAddress

`func (o *SignupRequest) GetAddress() Address`

GetAddress returns the Address field if non-nil, zero value otherwise.

### GetAddressOk

`func (o *SignupRequest) GetAddressOk() (*Address, bool)`

GetAddressOk returns a tuple with the Address field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAddress

`func (o *SignupRequest) SetAddress(v Address)`

SetAddress sets Address field to given value.


### GetOrgWebsite

`func (o *SignupRequest) GetOrgWebsite() string`

GetOrgWebsite returns the OrgWebsite field if non-nil, zero value otherwise.

### GetOrgWebsiteOk

`func (o *SignupRequest) GetOrgWebsiteOk() (*string, bool)`

GetOrgWebsiteOk returns a tuple with the OrgWebsite field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrgWebsite

`func (o *SignupRequest) SetOrgWebsite(v string)`

SetOrgWebsite sets OrgWebsite field to given value.

### HasOrgWebsite

`func (o *SignupRequest) HasOrgWebsite() bool`

HasOrgWebsite returns a boolean if a field has been set.

### SetOrgWebsiteNil

`func (o *SignupRequest) SetOrgWebsiteNil(b bool)`

 SetOrgWebsiteNil sets the value for OrgWebsite to be an explicit nil

### UnsetOrgWebsite
`func (o *SignupRequest) UnsetOrgWebsite()`

UnsetOrgWebsite ensures that no value is present for OrgWebsite, not even an explicit nil
### GetEmail

`func (o *SignupRequest) GetEmail() string`

GetEmail returns the Email field if non-nil, zero value otherwise.

### GetEmailOk

`func (o *SignupRequest) GetEmailOk() (*string, bool)`

GetEmailOk returns a tuple with the Email field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEmail

`func (o *SignupRequest) SetEmail(v string)`

SetEmail sets Email field to given value.


### GetPassword

`func (o *SignupRequest) GetPassword() string`

GetPassword returns the Password field if non-nil, zero value otherwise.

### GetPasswordOk

`func (o *SignupRequest) GetPasswordOk() (*string, bool)`

GetPasswordOk returns a tuple with the Password field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPassword

`func (o *SignupRequest) SetPassword(v string)`

SetPassword sets Password field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


