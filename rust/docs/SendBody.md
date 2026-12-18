# SendBody

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | Option<**Type**> |  (enum: text, template, image, audio, video, document, sticker, reaction) | [optional][default to Text]
**text** | Option<**String**> |  | [optional][default to ]
**template_id** | Option<**String**> |  | [optional]
**variables** | Option<**std::collections::HashMap<String, serde_json::Value>**> |  | [optional]
**asset_id** | Option<**String**> |  | [optional]
**reply_to** | Option<**String**> |  | [optional]
**emoji** | Option<**String**> |  | [optional][default to ]
**resend_of** | Option<**String**> |  | [optional]
**confirm_duplicate_risk** | Option<**bool**> |  | [optional][default to false]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


