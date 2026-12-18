# BodyComponent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 
**examples** | **List[str]** |  | [optional] [default to []]

## Example

```python
from openping.models.body_component import BodyComponent

# TODO update the JSON string below
json = "{}"
# create an instance of BodyComponent from a JSON string
body_component_instance = BodyComponent.from_json(json)
# print the JSON string representation of the object
print(BodyComponent.to_json())

# convert the object into a dict
body_component_dict = body_component_instance.to_dict()
# create an instance of BodyComponent from a dict
body_component_from_dict = BodyComponent.from_dict(body_component_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


