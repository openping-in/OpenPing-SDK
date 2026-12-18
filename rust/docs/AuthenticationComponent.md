# AuthenticationComponent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**otp_type** | Option<**OtpType**> |  (enum: COPY_CODE, ONE_TAP, ZERO_TAP) | [optional][default to CopyCode]
**button_text** | Option<**String**> |  | [optional]
**autofill_text** | Option<**String**> |  | [optional]
**add_security_recommendation** | Option<**bool**> |  | [optional][default to false]
**code_expiration_minutes** | Option<**i32**> |  | [optional]
**supported_apps** | Option<[**Vec<models::SupportedApp>**](SupportedApp.md)> |  | [optional][default to []]
**zero_tap_terms_accepted** | Option<**bool**> |  | [optional][default to false]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


