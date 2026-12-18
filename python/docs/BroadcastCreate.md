# BroadcastCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variables** | **Dict[str, object]** |  | [optional] 
**name** | **str** |  | 
**template_id** | **str** |  | 
**upload_id** | **str** |  | [optional] 
**upload_ids** | **List[Optional[str]]** |  | [optional] [default to []]
**contact_ids** | **List[Optional[str]]** |  | [optional] [default to []]
**scheduled_at** | **datetime** |  | [optional] 
**on_limit** | **str** |  | [optional] [default to 'wait']
**retry_held_back** | **bool** |  | [optional] [default to False]

## Example

```python
from openping.models.broadcast_create import BroadcastCreate

# TODO update the JSON string below
json = "{}"
# create an instance of BroadcastCreate from a JSON string
broadcast_create_instance = BroadcastCreate.from_json(json)
# print the JSON string representation of the object
print(BroadcastCreate.to_json())

# convert the object into a dict
broadcast_create_dict = broadcast_create_instance.to_dict()
# create an instance of BroadcastCreate from a dict
broadcast_create_from_dict = BroadcastCreate.from_dict(broadcast_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


