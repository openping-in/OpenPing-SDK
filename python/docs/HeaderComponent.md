# HeaderComponent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**format** | **str** |  | 
**text** | **str** |  | [optional] 
**example** | **str** |  | [optional] 

## Example

```python
from openping.models.header_component import HeaderComponent

# TODO update the JSON string below
json = "{}"
# create an instance of HeaderComponent from a JSON string
header_component_instance = HeaderComponent.from_json(json)
# print the JSON string representation of the object
print(HeaderComponent.to_json())

# convert the object into a dict
header_component_dict = header_component_instance.to_dict()
# create an instance of HeaderComponent from a dict
header_component_from_dict = HeaderComponent.from_dict(header_component_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


