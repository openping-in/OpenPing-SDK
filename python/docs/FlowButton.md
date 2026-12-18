# FlowButton

Opens a published WhatsApp Flow from the template.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'FLOW']
**text** | **str** |  | 
**flow_id** | **str** |  | 
**flow_action** | **str** |  | [optional] [default to 'NAVIGATE']
**navigate_screen** | **str** |  | [optional] 

## Example

```python
from openping.models.flow_button import FlowButton

# TODO update the JSON string below
json = "{}"
# create an instance of FlowButton from a JSON string
flow_button_instance = FlowButton.from_json(json)
# print the JSON string representation of the object
print(FlowButton.to_json())

# convert the object into a dict
flow_button_dict = flow_button_instance.to_dict()
# create an instance of FlowButton from a dict
flow_button_from_dict = FlowButton.from_dict(flow_button_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


