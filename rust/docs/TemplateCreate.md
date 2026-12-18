# TemplateCreate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** |  | 
**category** | **Category** |  (enum: MARKETING, UTILITY, AUTHENTICATION) | 
**language** | Option<**String**> |  | [optional][default to en_US]
**template_type** | Option<**TemplateType**> |  (enum: STANDARD, AUTHENTICATION, CAROUSEL, LIMITED_TIME_OFFER, CATALOG, MPM, SPM, CALL_PERMISSION_REQUEST) | [optional][default to Standard]
**parameter_format** | Option<**ParameterFormat**> |  (enum: POSITIONAL, NAMED) | [optional][default to Positional]
**sub_category** | Option<**SubCategory**> |  (enum: ORDER_DETAILS, ORDER_STATUS) | [optional]
**message_send_ttl_seconds** | Option<**i32**> |  | [optional]
**header** | Option<[**models::HeaderComponent**](HeaderComponent.md)> |  | [optional]
**body** | Option<[**models::BodyComponent**](BodyComponent.md)> |  | [optional]
**footer** | Option<[**models::FooterComponent**](FooterComponent.md)> |  | [optional]
**buttons** | Option<[**Vec<models::ButtonsInner>**](ButtonsInner.md)> |  | [optional][default to []]
**authentication** | Option<[**models::AuthenticationComponent**](AuthenticationComponent.md)> |  | [optional]
**carousel** | Option<[**Vec<models::CarouselCard>**](CarouselCard.md)> |  | [optional][default to []]
**limited_time_offer** | Option<[**models::LimitedTimeOffer**](LimitedTimeOffer.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


