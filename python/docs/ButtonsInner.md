# ButtonsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'QUICK_REPLY']
**text** | **str** |  | 
**url** | **str** |  | 
**example** | **str** |  | 
**phone_number** | **str** |  | 
**flow_id** | **str** |  | 
**flow_action** | **str** |  | [optional] [default to 'NAVIGATE']
**navigate_screen** | **str** |  | [optional] 

## Example

```python
from openping.models.buttons_inner import ButtonsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ButtonsInner from a JSON string
buttons_inner_instance = ButtonsInner.from_json(json)
# print the JSON string representation of the object
print(ButtonsInner.to_json())

# convert the object into a dict
buttons_inner_dict = buttons_inner_instance.to_dict()
# create an instance of ButtonsInner from a dict
buttons_inner_from_dict = ButtonsInner.from_dict(buttons_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


