# BroadcastPreview

Render one recipient's message without sending anything.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variables** | **Dict[str, object]** |  | [optional] 
**template_id** | **str** |  | 
**contact_id** | **str** |  | [optional] 

## Example

```python
from openping.models.broadcast_preview import BroadcastPreview

# TODO update the JSON string below
json = "{}"
# create an instance of BroadcastPreview from a JSON string
broadcast_preview_instance = BroadcastPreview.from_json(json)
# print the JSON string representation of the object
print(BroadcastPreview.to_json())

# convert the object into a dict
broadcast_preview_dict = broadcast_preview_instance.to_dict()
# create an instance of BroadcastPreview from a dict
broadcast_preview_from_dict = BroadcastPreview.from_dict(broadcast_preview_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


