# SendBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'text']
**text** | **str** |  | [optional] [default to '']
**template_id** | **str** |  | [optional] 
**variables** | **Dict[str, object]** |  | [optional] 
**asset_id** | **str** |  | [optional] 
**reply_to** | **str** |  | [optional] 
**emoji** | **str** |  | [optional] [default to '']
**resend_of** | **str** |  | [optional] 
**confirm_duplicate_risk** | **bool** |  | [optional] [default to False]

## Example

```python
from openping.models.send_body import SendBody

# TODO update the JSON string below
json = "{}"
# create an instance of SendBody from a JSON string
send_body_instance = SendBody.from_json(json)
# print the JSON string representation of the object
print(SendBody.to_json())

# convert the object into a dict
send_body_dict = send_body_instance.to_dict()
# create an instance of SendBody from a dict
send_body_from_dict = SendBody.from_dict(send_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


