# SupportedApp

One Android build allowed to receive a one-tap / zero-tap code.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**package_name** | **str** |  | 
**signature_hash** | **str** |  | 

## Example

```python
from openping.models.supported_app import SupportedApp

# TODO update the JSON string below
json = "{}"
# create an instance of SupportedApp from a JSON string
supported_app_instance = SupportedApp.from_json(json)
# print the JSON string representation of the object
print(SupportedApp.to_json())

# convert the object into a dict
supported_app_dict = supported_app_instance.to_dict()
# create an instance of SupportedApp from a dict
supported_app_from_dict = SupportedApp.from_dict(supported_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


