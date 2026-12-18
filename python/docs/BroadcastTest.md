# BroadcastTest

Send a real test message to a saved contact (so contact.* variables resolve as they do in the broadcast) or to any typed phone number.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variables** | **Dict[str, object]** |  | [optional] 
**template_id** | **str** |  | 
**contact_id** | **str** |  | [optional] 
**phone** | **str** |  | [optional] 

## Example

```python
from openping.models.broadcast_test import BroadcastTest

# TODO update the JSON string below
json = "{}"
# create an instance of BroadcastTest from a JSON string
broadcast_test_instance = BroadcastTest.from_json(json)
# print the JSON string representation of the object
print(BroadcastTest.to_json())

# convert the object into a dict
broadcast_test_dict = broadcast_test_instance.to_dict()
# create an instance of BroadcastTest from a dict
broadcast_test_from_dict = BroadcastTest.from_dict(broadcast_test_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


