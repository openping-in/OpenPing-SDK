# BroadcastCreate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variables** | Option<**std::collections::HashMap<String, serde_json::Value>**> |  | [optional]
**name** | **String** |  | 
**template_id** | **String** |  | 
**upload_id** | Option<**String**> |  | [optional]
**upload_ids** | Option<**Vec<String>**> |  | [optional][default to []]
**contact_ids** | Option<**Vec<String>**> |  | [optional][default to []]
**scheduled_at** | Option<**chrono::DateTime<chrono::FixedOffset>**> |  | [optional]
**on_limit** | Option<**OnLimit**> |  (enum: wait, skip) | [optional][default to Wait]
**retry_held_back** | Option<**bool**> |  | [optional][default to false]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


