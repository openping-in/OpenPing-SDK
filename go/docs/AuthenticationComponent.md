# AuthenticationComponent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**OtpType** | Pointer to **string** |  | [optional] [default to "COPY_CODE"]
**ButtonText** | Pointer to **NullableString** |  | [optional] 
**AutofillText** | Pointer to **NullableString** |  | [optional] 
**AddSecurityRecommendation** | Pointer to **bool** |  | [optional] [default to false]
**CodeExpirationMinutes** | Pointer to **NullableInt32** |  | [optional] 
**SupportedApps** | Pointer to [**[]SupportedApp**](SupportedApp.md) |  | [optional] [default to {}]
**ZeroTapTermsAccepted** | Pointer to **bool** |  | [optional] [default to false]

## Methods

### NewAuthenticationComponent

`func NewAuthenticationComponent() *AuthenticationComponent`

NewAuthenticationComponent instantiates a new AuthenticationComponent object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewAuthenticationComponentWithDefaults

`func NewAuthenticationComponentWithDefaults() *AuthenticationComponent`

NewAuthenticationComponentWithDefaults instantiates a new AuthenticationComponent object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetOtpType

`func (o *AuthenticationComponent) GetOtpType() string`

GetOtpType returns the OtpType field if non-nil, zero value otherwise.

### GetOtpTypeOk

`func (o *AuthenticationComponent) GetOtpTypeOk() (*string, bool)`

GetOtpTypeOk returns a tuple with the OtpType field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOtpType

`func (o *AuthenticationComponent) SetOtpType(v string)`

SetOtpType sets OtpType field to given value.

### HasOtpType

`func (o *AuthenticationComponent) HasOtpType() bool`

HasOtpType returns a boolean if a field has been set.

### GetButtonText

`func (o *AuthenticationComponent) GetButtonText() string`

GetButtonText returns the ButtonText field if non-nil, zero value otherwise.

### GetButtonTextOk

`func (o *AuthenticationComponent) GetButtonTextOk() (*string, bool)`

GetButtonTextOk returns a tuple with the ButtonText field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetButtonText

`func (o *AuthenticationComponent) SetButtonText(v string)`

SetButtonText sets ButtonText field to given value.

### HasButtonText

`func (o *AuthenticationComponent) HasButtonText() bool`

HasButtonText returns a boolean if a field has been set.

### SetButtonTextNil

`func (o *AuthenticationComponent) SetButtonTextNil(b bool)`

 SetButtonTextNil sets the value for ButtonText to be an explicit nil

### UnsetButtonText
`func (o *AuthenticationComponent) UnsetButtonText()`

UnsetButtonText ensures that no value is present for ButtonText, not even an explicit nil
### GetAutofillText

`func (o *AuthenticationComponent) GetAutofillText() string`

GetAutofillText returns the AutofillText field if non-nil, zero value otherwise.

### GetAutofillTextOk

`func (o *AuthenticationComponent) GetAutofillTextOk() (*string, bool)`

GetAutofillTextOk returns a tuple with the AutofillText field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAutofillText

`func (o *AuthenticationComponent) SetAutofillText(v string)`

SetAutofillText sets AutofillText field to given value.

### HasAutofillText

`func (o *AuthenticationComponent) HasAutofillText() bool`

HasAutofillText returns a boolean if a field has been set.

### SetAutofillTextNil

`func (o *AuthenticationComponent) SetAutofillTextNil(b bool)`

 SetAutofillTextNil sets the value for AutofillText to be an explicit nil

### UnsetAutofillText
`func (o *AuthenticationComponent) UnsetAutofillText()`

UnsetAutofillText ensures that no value is present for AutofillText, not even an explicit nil
### GetAddSecurityRecommendation

`func (o *AuthenticationComponent) GetAddSecurityRecommendation() bool`

GetAddSecurityRecommendation returns the AddSecurityRecommendation field if non-nil, zero value otherwise.

### GetAddSecurityRecommendationOk

`func (o *AuthenticationComponent) GetAddSecurityRecommendationOk() (*bool, bool)`

GetAddSecurityRecommendationOk returns a tuple with the AddSecurityRecommendation field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAddSecurityRecommendation

`func (o *AuthenticationComponent) SetAddSecurityRecommendation(v bool)`

SetAddSecurityRecommendation sets AddSecurityRecommendation field to given value.

### HasAddSecurityRecommendation

`func (o *AuthenticationComponent) HasAddSecurityRecommendation() bool`

HasAddSecurityRecommendation returns a boolean if a field has been set.

### GetCodeExpirationMinutes

`func (o *AuthenticationComponent) GetCodeExpirationMinutes() int32`

GetCodeExpirationMinutes returns the CodeExpirationMinutes field if non-nil, zero value otherwise.

### GetCodeExpirationMinutesOk

`func (o *AuthenticationComponent) GetCodeExpirationMinutesOk() (*int32, bool)`

GetCodeExpirationMinutesOk returns a tuple with the CodeExpirationMinutes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCodeExpirationMinutes

`func (o *AuthenticationComponent) SetCodeExpirationMinutes(v int32)`

SetCodeExpirationMinutes sets CodeExpirationMinutes field to given value.

### HasCodeExpirationMinutes

`func (o *AuthenticationComponent) HasCodeExpirationMinutes() bool`

HasCodeExpirationMinutes returns a boolean if a field has been set.

### SetCodeExpirationMinutesNil

`func (o *AuthenticationComponent) SetCodeExpirationMinutesNil(b bool)`

 SetCodeExpirationMinutesNil sets the value for CodeExpirationMinutes to be an explicit nil

### UnsetCodeExpirationMinutes
`func (o *AuthenticationComponent) UnsetCodeExpirationMinutes()`

UnsetCodeExpirationMinutes ensures that no value is present for CodeExpirationMinutes, not even an explicit nil
### GetSupportedApps

`func (o *AuthenticationComponent) GetSupportedApps() []SupportedApp`

GetSupportedApps returns the SupportedApps field if non-nil, zero value otherwise.

### GetSupportedAppsOk

`func (o *AuthenticationComponent) GetSupportedAppsOk() (*[]SupportedApp, bool)`

GetSupportedAppsOk returns a tuple with the SupportedApps field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSupportedApps

`func (o *AuthenticationComponent) SetSupportedApps(v []SupportedApp)`

SetSupportedApps sets SupportedApps field to given value.

### HasSupportedApps

`func (o *AuthenticationComponent) HasSupportedApps() bool`

HasSupportedApps returns a boolean if a field has been set.

### GetZeroTapTermsAccepted

`func (o *AuthenticationComponent) GetZeroTapTermsAccepted() bool`

GetZeroTapTermsAccepted returns the ZeroTapTermsAccepted field if non-nil, zero value otherwise.

### GetZeroTapTermsAcceptedOk

`func (o *AuthenticationComponent) GetZeroTapTermsAcceptedOk() (*bool, bool)`

GetZeroTapTermsAcceptedOk returns a tuple with the ZeroTapTermsAccepted field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetZeroTapTermsAccepted

`func (o *AuthenticationComponent) SetZeroTapTermsAccepted(v bool)`

SetZeroTapTermsAccepted sets ZeroTapTermsAccepted field to given value.

### HasZeroTapTermsAccepted

`func (o *AuthenticationComponent) HasZeroTapTermsAccepted() bool`

HasZeroTapTermsAccepted returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


